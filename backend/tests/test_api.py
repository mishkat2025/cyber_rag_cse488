"""The web service: the four endpoints, refusals, and what happens when the LLM cannot be used."""
import json
import os
import re
import socketserver
import threading
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from unittest import mock

from fastapi.testclient import TestClient

from backend import config as cfg
from backend.main import create_app
from backend.prompts import REFUSAL, SYSTEM_PROMPT
from backend.rag import LLMClient, LLMUnavailable
from backend.tests.common import EVAL, FakeLLM, pipeline, read_jsonl

QUESTION = "What is a pepper in password storage?"


class ApiCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(create_app(pipeline()))
        cls.client.__enter__()
        cls.addClassCleanup(cls.client.__exit__, None, None, None)

    def ask(self, fake=None, status=200, **body):
        """POST /ask with a stand-in LLM."""
        rag = pipeline()
        with mock.patch.object(rag, "llm", fake or FakeLLM()):
            reply = self.client.post("/ask", json={"question": QUESTION, **body})
        self.assertEqual(reply.status_code, status, reply.text)
        return reply.json()


class AskTests(ApiCase):
    def test_full_response(self):
        llm = FakeLLM("A pepper is a secret [1][3]. See also [9].")
        out = self.ask(llm, index_type="flat")
        self.assertEqual((out["citations"], out["invalid_citations"]), ([1, 3], [9]))
        self.assertFalse(out["unsupported"] or out["refused"] or out["exact_fallback"] or out["cache_hit"])
        self.assertEqual([p["n"] for p in out["passages"]], [1, 2, 3, 4, 5])
        self.assertEqual([p["cited"] for p in out["passages"]], [True, False, True, False, False])
        for p in out["passages"]:
            for field in ("source", "title", "section", "url", "text", "cosine", "rerank"):
                self.assertIsNotNone(p[field], field)
            self.assertTrue({"date", "bm25", "attack_id"} <= set(p))
        self.assertEqual(set(out["timings_ms"]), {"embed", "dense_search", "bm25", "fusion", "rerank", "llm_load", "llm", "total"})
        system, prompt = llm.calls[0]
        self.assertEqual(system, SYSTEM_PROMPT)
        for p in out["passages"]:                                # the LLM read exactly the text that is shown
            self.assertIn(f"[{p['n']}] Source: {p['source']} | {p['title']} | ", prompt)
            self.assertIn(p["text"], prompt)
        self.assertTrue(prompt.endswith(f"Question: {QUESTION}\n\nAnswer (with citations):"))

    def test_same_parents_as_saved_answers(self):
        for a in read_jsonl(EVAL / "answers.jsonl"):
            out = self.ask(question=a["question"], index_type="flat", k=5)
            self.assertEqual([p["parent_id"] for p in out["passages"]], a["parents"], a["id"])

    def test_every_index_and_k(self):
        for kind, setting in (("flat", {}), ("ivf", {"nprobe": 8}), ("ivfpq", {"nprobe": 8}), ("hnsw", {"efSearch": 64})):
            for k in (1, 10):
                out = self.ask(index_type=kind, k=k, **setting)
                self.assertEqual(len(out["passages"]), k)
                self.assertEqual(out["settings"]["index_value"], next(iter(setting.values()), None))

    def test_switched_off_steps_have_no_score(self):
        out = self.ask(use_hybrid=False, use_rerank=False)
        self.assertTrue(all(p["bm25"] is None and p["rerank"] is None and p["cosine"] for p in out["passages"]))
        self.assertEqual(set(out["timings_ms"]), {"embed", "dense_search", "llm_load", "llm", "total"})

    def test_filter_uses_exact_search(self):
        out = self.ask(index_type="hnsw", sources=["MITRE"], attack_types=["group"], index_check=True)
        self.assertTrue(out["exact_fallback"])
        self.assertEqual(out["settings"]["index_used"], "flat")
        self.assertIsNone(out["index_check"])
        self.assertEqual({p["metadata"]["category"] for p in out["passages"]}, {"group"})
        self.assertTrue(all(p["attack_id"].startswith("G") for p in out["passages"]))

    def test_index_check(self):
        check = self.ask(index_type="ivf", nprobe=1, index_check=True)["index_check"]
        self.assertEqual(check["of"], 40)
        self.assertLess(check["overlap"], 40)
        self.assertEqual(self.ask(index_type="ivf", nprobe=64, index_check=True)["index_check"]["overlap"], 40)

    def test_refusal(self):
        out = self.ask(FakeLLM(REFUSAL))
        self.assertTrue(out["refused"] and not out["unsupported"])
        self.assertEqual(out["citations"], [])
        self.assertEqual(len(out["passages"]), 5)                # the sources are still shown

    def test_unsupported_and_cut_off(self):
        out = self.ask(FakeLLM("A pepper is a secret.", cut_off=True))
        self.assertTrue(out["unsupported"] and out["cut_off"])

    def test_bad_input_is_explained(self):
        for body, words in (({"question": "   "}, "question"), ({"k": 0}, "k:"), ({"k": 11}, "k:"),
                            ({"index_type": "lsh"}, "index_type"), ({"nprob": 4}, "nprob"),
                            ({"index_type": "ivf", "nprobe": 999}, "at most 64"), ({"sources": ["NVD"]}, "Unknown source"),
                            ({"question": "x" * 2001}, "question")):
            with self.subTest(body):
                error = self.ask(status=422, **body)["error"]
                self.assertEqual(error["code"], "bad_request")
                self.assertIn(words, error["message"])

    def test_longest_question_works(self):
        self.assertEqual(len(self.ask(question=("AC-2(1) " * 250).strip(), k=10)["passages"]), 10)


class ModelSwitchTests(ApiCase):
    GEMMA, QWEN = "lmstudio:google/gemma-4-e4b", "lmstudio:qwen3.5-4b"

    def test_the_chosen_model_answers(self):
        other = FakeLLM("From qwen [2].")
        with mock.patch.dict(pipeline().llms, {self.QWEN: other}):
            out = self.ask(FakeLLM("From gemma [1]."), llm=self.QWEN)
            self.assertEqual((out["answer"], out["settings"]["llm"]), ("From qwen [2].", other.id))
            self.assertEqual(self.ask(FakeLLM("From gemma [1]."))["answer"], "From gemma [1].")
            self.assertEqual(self.ask(FakeLLM("From gemma [1]."), llm=self.GEMMA)["answer"], "From gemma [1].")

    def test_unknown_model(self):
        self.assertIn(self.QWEN, self.ask(status=422, llm="lmstudio:other")["error"]["message"])

    def test_models_are_listed(self):
        llms = self.client.get("/config").json()["llms"]
        self.assertEqual([m["id"] for m in llms][:2], [self.GEMMA, self.QWEN])
        self.assertEqual([m["default"] for m in llms], [True, False, False, False])
        self.assertEqual([m["local"] for m in llms], [True, True, False, False])

    def test_switching_waits_for_the_running_answer(self):
        """Loading one local model unloads the other, so it must not happen during an answer."""
        events, in_memory = [], ["google/gemma-4-e4b"]

        def client(model):
            llm = LLMClient("lmstudio", model)
            llm._lmstudio_loaded = lambda: (model in in_memory, list(in_memory))

            def load(_):
                events.append(f"load {model}")
                in_memory[:] = [model]
            llm._load_lmstudio = load

            def generate(prompt, system):
                events.append(f"start {model}")
                time.sleep(0.2)
                self.assertEqual(in_memory, [model])             # nobody unloaded it meanwhile
                events.append(f"end {model}")
                return "ok [1]", False
            llm.generate = generate
            return llm
        rag, gemma, qwen = pipeline(), client("google/gemma-4-e4b"), client("qwen3.5-4b")
        with mock.patch.object(rag, "llm", gemma), mock.patch.dict(rag.llms, {self.QWEN: qwen}), \
             ThreadPoolExecutor(6) as pool:
            replies = list(pool.map(lambda i: self.client.post("/ask", json={
                "question": QUESTION, "llm": (self.GEMMA, self.QWEN)[i % 2]}).status_code, range(6)))
        self.assertEqual(replies, [200] * 6)
        answers = [e for e in events if not e.startswith("load")]
        for start, end in zip(answers[::2], answers[1::2]):
            self.assertEqual(start.split()[1], end.split()[1])


class LLMProblemTests(ApiCase):
    def problem(self, llm, code, words):
        error = self.ask(llm, status=503)["error"]
        self.assertEqual(error["code"], code)
        self.assertIn(words, error["message"])
        return error["message"]

    def test_server_not_running(self):
        llm = LLMClient("lmstudio", base_url="http://127.0.0.1:9/v1")            # nothing listens there
        self.problem(llm, "llm_unreachable", "Open LM Studio and start it")
        with mock.patch.object(pipeline(), "llm", llm):
            health = self.client.get("/health")
        self.assertEqual((health.status_code, health.json()["status"]), (200, "llm_unavailable"))
        self.assertIn("LM Studio", health.json()["llms"][0]["problem"])

    def test_server_stops_after_the_check(self):
        llm = LLMClient("lmstudio", base_url="http://127.0.0.1:9/v1")
        with mock.patch.object(llm, "check"):
            self.problem(llm, "llm_unreachable", "cannot be reached")

    def test_missing_key(self):
        for provider, key in (("gemini", "GOOGLE_API_KEY"), ("groq", "GROQ_API_KEY"), ("openrouter", "OPENROUTER_API_KEY")):
            with mock.patch.dict(os.environ):
                os.environ.pop(key, None)
                self.problem(LLMClient(provider), "llm_no_key", key)

    def test_provider_errors_are_explained_without_the_key(self):
        with mock.patch.dict(os.environ, {"GROQ_API_KEY": "test-key-123"}):
            for status, code in ((401, "llm_bad_key"), (429, "llm_rate_limit"), (404, "llm_model_missing"),
                                 (413, "llm_bad_request"), (500, "llm_error")):
                failure = RuntimeError("the key test-key-123 failed")
                failure.status_code = status
                llm = LLMClient("groq")
                llm._chat = mock.Mock(invoke=mock.Mock(side_effect=failure))
                self.assertNotIn("test-key-123", self.problem(llm, code, "groq"))

    def test_online_clients_can_be_created(self):
        """Only builds the client objects; nothing is sent."""
        for provider, key in (("gemini", "GOOGLE_API_KEY"), ("groq", "GROQ_API_KEY"), ("openrouter", "OPENROUTER_API_KEY")):
            with mock.patch.dict(os.environ, {key: "test-key-123"}):
                llm = LLMClient(provider)
                llm.check()
                self.assertTrue(hasattr(llm._client(), "invoke"))

    def test_wrong_gemini_key(self):
        """Google answers a wrong key with status 400, not 401."""
        failure = RuntimeError("400 INVALID_ARGUMENT. API key not valid. Please pass a valid API key.")
        failure.code = 400
        with mock.patch.dict(os.environ, {"GOOGLE_API_KEY": "test-key-123"}):
            llm = LLMClient("gemini")
            llm._chat = mock.Mock(invoke=mock.Mock(side_effect=failure))
            self.problem(llm, "llm_bad_key", "GOOGLE_API_KEY")

    def local_server(self, reply, delay=0):
        """A tiny server that gives every caller the same raw reply. Returns (its address, list of requests)."""
        seen = []

        class Handler(socketserver.BaseRequestHandler):
            def handle(self):
                seen.append(self.request.recv(65536))
                time.sleep(delay)
                try:
                    self.request.sendall(reply)
                except OSError:
                    pass
        server = socketserver.ThreadingTCPServer(("127.0.0.1", 0), Handler)
        server.daemon_threads = True
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        return f"http://127.0.0.1:{server.server_address[1]}", seen

    def test_another_program_on_the_port(self):
        url, _ = self.local_server(b"SSH-2.0-x\r\n")
        self.problem(LLMClient("lmstudio", base_url=url), "llm_unreachable", "LM Studio")

    def test_model_not_loaded_is_shown(self):
        data = json.dumps({"data": [{"id": "google/gemma-4-e4b", "type": "vlm", "state": "not-loaded"}]}).encode()
        url, _ = self.local_server(b"HTTP/1.1 200 OK\r\nContent-Length: %d\r\n\r\n" % len(data) + data)
        with mock.patch.object(pipeline(), "llm", LLMClient("lmstudio", base_url=url)):
            llm = self.client.get("/health").json()["llms"][0]
        self.assertEqual((llm["ready"], llm["loaded"]), (True, False))

    def test_slow_llm_is_asked_once(self):
        url, seen = self.local_server(b"", delay=3)
        with mock.patch.object(cfg, "LLM_TIMEOUT_S", 1), self.assertRaises(LLMUnavailable) as e:
            LLMClient("lmstudio", base_url=url).generate("p", "s")
        self.assertEqual((e.exception.code, len(seen)), ("llm_timeout", 1))

    def test_address_with_or_without_v1(self):
        for url in ("http://x:1", "http://x:1/", "http://x:1/v1", "http://x:1/v1/"):
            self.assertEqual(LLMClient("lmstudio", base_url=url).base_url, "http://x:1/v1")

    def test_other_citation_brackets(self):
        llm = LLMClient("groq")
        llm._chat = mock.Mock(invoke=mock.Mock(return_value=mock.Mock(content="Uses it \u30101\u3011\u30102, 3\u3011.",
                                                                      response_metadata={})))
        self.assertEqual(llm.generate("p", "s")[0], "Uses it [1][2, 3].")

    def test_model_listed_with_its_publisher(self):
        data = json.dumps({"data": [{"id": "qwen/qwen3.5-4b", "type": "vlm", "state": "loaded",
                                     "loaded_context_length": 8192}]}).encode()
        url, _ = self.local_server(b"HTTP/1.1 200 OK\r\nContent-Length: %d\r\n\r\n" % len(data) + data)
        llm = LLMClient("lmstudio", "qwen3.5-4b", base_url=url)
        self.assertTrue(llm.check())
        self.assertEqual((llm.served, llm._client().model_name, llm.id),
                         ("qwen/qwen3.5-4b", "qwen/qwen3.5-4b", "lmstudio:qwen3.5-4b"))

    def test_model_names_that_differ_between_computers(self):
        gemma, qwen = LLMClient("lmstudio", "google/gemma-4-e4b"), LLMClient("lmstudio", "qwen3.5-4b")
        for listed, model, expected in (
                (["google/gemma-4-e4b", "google/gemma-4-e4b-qat"], gemma, "google/gemma-4-e4b"),   # exact wins
                (["gemma-4-e4b@q4_0"], gemma, "gemma-4-e4b@q4_0"),
                (["google/gemma-4-e4b-qat", "qwen3.5-4b"], gemma, "google/gemma-4-e4b-qat"),
                (["qwen/qwen3.5-4b"], qwen, "qwen/qwen3.5-4b"),
                (["qwen3.5-4b-3d-coder", "qwen3.5-4b-mlx"], qwen, "qwen3.5-4b-mlx"),             # shortest
                (["qwen3.5-9b", "qwen3.5-4bx"], qwen, None)):                                    # not the same model
            with self.subTest(listed):
                self.assertEqual(model.find_model(listed), expected)

    def test_empty_answer(self):
        llm = LLMClient("lmstudio")
        llm._chat = mock.Mock(invoke=mock.Mock(return_value=mock.Mock(content="<think>hm</think>")))
        with self.assertRaises(LLMUnavailable) as e:
            llm.generate("p", "s")
        self.assertEqual(e.exception.code, "llm_empty_answer")


class OtherEndpointTests(ApiCase):
    def test_config(self):
        c = self.client.get("/config").json()
        self.assertEqual(c["embedding_set"], cfg.EMBED_SET)
        self.assertEqual([i["type"] for i in c["indexes"]], ["flat", "ivf", "ivfpq", "hnsw"])
        self.assertEqual(c["filters"]["sources"], ["NIST", "OWASP", "MITRE"])
        self.assertEqual(len(c["filters"]["documents"]), 391)
        self.assertIn("group", c["filters"]["attack_types"])
        self.assertEqual((c["defaults"]["k"], c["defaults"]["index_type"]), (5, cfg.DEFAULT_INDEX))

    def test_parent(self):
        p = self.client.get("/parent/mitre:T1059.001:p1").json()
        self.assertEqual((p["attack_id"], p["source"]), ("T1059.001", "MITRE"))
        self.assertIn("PowerShell", p["text"])
        missing = self.client.get("/parent/mitre:T9999")
        self.assertEqual((missing.status_code, missing.json()["error"]["code"]), (404, "not_found"))

    def test_every_parent_can_be_returned(self):
        store = pipeline().store
        for pid in store.parents.groupby(["source", "category"]).head(2).parent_id:
            self.assertEqual(self.client.get(f"/parent/{pid}").status_code, 200, pid)

    def test_web_page(self):
        page = self.client.get("/")
        self.assertIn('<div id="root">', page.text)
        self.assertEqual(page.headers["cache-control"], "no-cache")
        script = re.search(r'src="(/assets/[^"]+\.js)"', page.text).group(1)
        self.assertTrue(self.client.get(script).headers["content-type"].startswith("text/javascript"))
        self.assertEqual(self.client.get("/../.env").status_code, 404)
        self.assertEqual(self.client.get("/%2e%2e/%2e%2e/.env").status_code, 404)

    def test_health(self):
        h = self.client.get("/health").json()
        self.assertEqual((h["status"], h["children"], h["parents"]), ("ok", 38836, 25620))
        self.assertIn(h["device"], ("cuda", "mps", "cpu"))
        self.assertEqual(h["indexes"], ["flat", "ivf", "ivfpq", "hnsw"])


if __name__ == "__main__":
    unittest.main()
