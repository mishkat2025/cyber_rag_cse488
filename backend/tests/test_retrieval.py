"""Retrieval on the real files: index types, switches, filters, file checks, and the notebook's saved results."""
import dataclasses
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import numpy as np
import pandas as pd

from backend import config as cfg
from backend.rag import ArtifactError, BadRequest, SYSTEM_PROMPT, Store, faiss, pick_device
from backend.tests.common import EVAL, pipeline, read_jsonl

QUESTION = "How should passwords be stored so that a stolen database is hard to crack?"


class ParityTests(unittest.TestCase):
    """The backend must return what notebook 02 saved."""

    def test_same_parents_as_saved_answers(self):
        r = pipeline().retriever
        records = [a for a in read_jsonl(EVAL / "answers.jsonl") if a["scope"] == "in"]
        self.assertEqual(len(records), 20)
        for a in records:
            with self.subTest(a["id"]):
                top, _ = r.retrieve(a["question"], r.embed(a["question"]), k=5, kind="flat")
                self.assertEqual(top.parent_id.tolist(), a["parents"])

    def test_same_top5_as_saved_runs_for_every_index(self):
        r = pipeline().retriever
        questions = read_jsonl(EVAL / "queries.jsonl")
        for kind, name in (("flat", "hybrid_bge_B_flat_rerank"), ("ivf", "e5_full_bge_B_ivf"),
                           ("ivfpq", "e5_full_bge_B_ivfpq"), ("hnsw", "e5_full_bge_B_hnsw")):
            saved = json.loads((EVAL / "runs" / f"{name}.json").read_text(encoding="utf-8"))
            run = next(v for v in saved.values() if isinstance(v, dict) and questions[0]["id"] in v)
            for q in questions:
                with self.subTest(index=kind, question=q["id"]):
                    top, _ = r.retrieve(q["question"], r.embed(q["question"]), k=5, kind=kind)
                    self.assertEqual(top.parent_id.tolist(), run[q["id"]][:5])


class OptionTests(unittest.TestCase):
    def setUp(self):
        self.rag = pipeline()
        self.r, self.store = self.rag.retriever, self.rag.store
        self.qvec = self.r.embed(QUESTION)

    def test_switches_fill_the_right_scores(self):
        for hybrid in (True, False):
            for rerank in (True, False):
                with self.subTest(hybrid=hybrid, rerank=rerank):
                    timings = {}
                    top, _ = self.r.retrieve(QUESTION, self.qvec, use_hybrid=hybrid, use_rerank=rerank, timings=timings)
                    self.assertEqual(len(top), 5)
                    self.assertEqual("bm25" in top, hybrid)
                    self.assertEqual("rerank" in top, rerank)
                    self.assertEqual("rerank" in timings, rerank)
                    self.assertEqual("bm25" in timings, hybrid)
                    order = "rerank" if rerank else "fused" if hybrid else "cosine"
                    self.assertTrue(top[order].is_monotonic_decreasing)

    def test_cosine_is_exact_for_every_passage(self):
        vectors = np.load(cfg.Files.for_set(self.store.tag).embeddings, mmap_mode="r")
        for kind in cfg.INDEX_TYPES:
            top, _ = self.r.retrieve(QUESTION, self.qvec, k=10, kind=kind)
            for row in top.itertuples():
                self.assertAlmostEqual(row.cosine, float(vectors[row.best_child] @ self.qvec), places=3)
                self.assertEqual(self.store.child_parent[row.best_child], row.parent_id)

    def test_search_setting_changes_the_result(self):
        exact = set(self.r.search_children(self.qvec, 40))
        shared = [len(exact & set(self.r.search_children(self.qvec, 40, "ivf", n))) for n in (1, 256)]
        self.assertLess(shared[0], shared[1])
        self.assertEqual(shared[1], 40)                          # all clusters searched = exact
        shared = [len(exact & set(self.r.search_children(self.qvec, 40, "hnsw", n))) for n in (1, 512)]
        self.assertLess(shared[0], shared[1])

    def test_ivfpq_is_used_without_rescoring(self):
        asked = []
        index = self.store.indexes["ivfpq"]

        class Spy:
            def search(self, q, k, params=None):
                asked.append(k)
                return index.search(q, k, params=params)
        self.store.indexes["ivfpq"] = Spy()
        try:
            ids = self.r.search_children(self.qvec, 40, "ivfpq")
        finally:
            self.store.indexes["ivfpq"] = index
        self.assertEqual((asked, len(ids)), ([40], 40))          # exactly k asked: no extra candidates
        choice = self.store.index_choice["ivfpq"]
        _, raw = index.search(self.qvec[None, :], 40, params=self.store.search_params(choice.param, choice.default))
        self.assertEqual(ids.tolist(), raw[0][raw[0] >= 0].tolist())   # PQ's own order: nothing re-ordered

    def test_question_without_known_words(self):
        top, _ = self.r.retrieve("zzqqxx", self.r.embed("zzqqxx"))
        self.assertEqual(len(top), 5)
        self.assertTrue(top.bm25.isna().all())

    def test_exact_identifier_is_found_by_bm25(self):
        self.assertEqual(self.r.bm25_parents("T1059.001").parent_id[0].split(":p")[0], "mitre:T1059.001")


class FilterTests(unittest.TestCase):
    def setUp(self):
        self.rag = pipeline()
        self.r, self.store = self.rag.retriever, self.rag.store

    def found(self, question=QUESTION, **filters):
        rows = self.r.filter_rows(**filters)
        top, _ = self.r.retrieve(question, self.r.embed(question), k=10, kind="ivf", rows=rows)
        return self.store.parents.loc[top.parent_id]

    def test_each_source(self):
        for source in ("NIST", "OWASP", "MITRE"):
            self.assertEqual(set(self.found(sources=[source]).source), {source})

    def test_filtered_search_equals_brute_force(self):
        """The filter must use exact search, whatever index was chosen."""
        vectors = np.load(cfg.Files.for_set(self.store.tag).embeddings)
        qvec = self.r.embed(QUESTION)
        rows = self.r.filter_rows(sources=["OWASP"])
        expected = rows[np.argsort(-(vectors[rows] @ qvec), kind="stable")][:40]
        self.assertEqual(set(self.r.search_children(qvec, 40, "ivf", 1, rows)), set(expected))

    def test_document(self):
        self.assertEqual(set(self.found(doc_id="owasp:password-storage").doc_id), {"owasp:password-storage"})

    def test_object_type_and_tactic(self):
        hits = self.found("stealing passwords", sources=["MITRE"], attack_types=["technique"],
                          tactics=["Credential Access"])
        self.assertEqual(set(hits.category), {"technique"})
        self.assertTrue(all("Credential Access" in t for t in hits.tactics))

    def test_attack_filters_leave_other_sources_alone(self):
        rows = self.r.filter_rows(sources=["OWASP", "MITRE"], attack_types=["group"])
        kept = set(zip(self.store.child_source[rows], self.store.child_category[rows]))
        self.assertEqual(kept, {("OWASP", "cheat sheet"), ("MITRE", "group")})

    def test_all_sources_means_no_filter(self):
        self.assertIsNone(self.r.filter_rows(sources=["NIST", "OWASP", "MITRE"]))
        self.assertIsNone(self.r.filter_rows())

    def test_bad_filters_are_explained(self):
        for filters, words in (({"sources": ["NVD"]}, "Unknown source: NVD"), ({"sources": []}, "Select at least one"),
                               ({"doc_id": "nist:none"}, "Unknown document"), ({"tactics": ["Dancing"]}, "Unknown tactic"),
                               ({"sources": ["NIST"], "doc_id": "owasp:password-storage"}, "No passage matches")):
            with self.subTest(filters), self.assertRaisesRegex(BadRequest, words):
                self.r.filter_rows(**filters)


class PromptFitTests(unittest.TestCase):
    def top(self, parent_ids):
        rows = pipeline().store.parent_rows
        return pd.DataFrame({"parent_id": parent_ids, "best_child": [int(rows[p][0]) for p in parent_ids]})

    def test_normal_passages_are_never_cut(self):
        rag = pipeline()
        for a in read_jsonl(EVAL / "answers.jsonl"):
            top = self.top(a["parents"])
            texts, trimmed = rag.fit_texts(top, a["question"], rag.llm)
            self.assertFalse(any(trimmed), a["id"])
            self.assertEqual(texts, [rag.store.parent_text[p] for p in a["parents"]])

    def test_oversized_prompt_is_cut_to_the_window(self):
        rag = pipeline()
        top = self.top([f"nist:ir8227:s00{i}" for i in range(36, 46)])          # tables of numbers
        texts, trimmed = rag.fit_texts(top, "What are the values?", rag.llm)
        self.assertTrue(any(trimmed) and not trimmed[0])                         # the best passage is kept whole
        prompt = SYSTEM_PROMPT + rag.user_prompt(top, texts, "What are the values?")
        self.assertLessEqual(rag.llm_tokens(prompt), cfg.LLM_CONTEXT - cfg.LLM_MAX_TOKENS + 50)
        for pid, text in zip(top.parent_id, texts):
            self.assertIn(text, rag.store.parent_text[pid])


class FileCheckTests(unittest.TestCase):
    """Files of another set must be refused, not silently used."""
    def setUp(self):
        self.files = cfg.Files.for_set("bge_B")
        self.other = cfg.Files.for_set("bge_A")

    def refuse(self, words, **changes):
        with self.assertRaisesRegex(ArtifactError, words):
            Store(dataclasses.replace(self.files, **changes))

    def test_children_of_another_set(self):
        self.refuse("not the file that was embedded", children=self.other.children)

    def test_embeddings_of_another_set(self):
        self.refuse("does not match the 38836 children", embeddings=self.other.embeddings)

    def test_flat_index_of_another_set(self):
        self.refuse("does not hold the vectors", flat=self.other.flat)

    def test_bm25_of_another_set(self):
        self.refuse("was built for bge_A", bm25=self.other.bm25)

    def test_missing_file(self):
        self.refuse("Missing for set bge_B", flat=Path("nowhere.faiss"))

    def copy_final(self, tmp):
        shutil.copytree(cfg.FAISS_DIR / "final", Path(tmp) / "final")
        return Path(tmp) / "final"

    def test_index_from_other_vectors(self):
        with tempfile.TemporaryDirectory() as tmp:
            info = self.copy_final(tmp) / "ivf64_flat_bge_B.json"
            info.write_text(info.read_text().replace("79e29f45", "00000000"))
            self.refuse("built from other vectors", faiss_dir=Path(tmp))

    def test_two_indexes_swapped(self):
        with tempfile.TemporaryDirectory() as tmp:
            final = self.copy_final(tmp)
            shutil.copy(cfg.FAISS_DIR / "final" / "ivf256_pq192_bge_B.faiss", final / "ivf64_flat_bge_B.faiss")
            self.refuse("does not match its settings file", faiss_dir=Path(tmp))

    def test_right_size_but_wrong_vectors(self):
        """Same number of rows, correct .json, but the vectors are in another order."""
        wrong = np.load(self.files.embeddings)[::-1].copy()
        with tempfile.TemporaryDirectory() as tmp:
            flat = faiss.IndexFlatIP(384)
            flat.add(wrong)
            faiss.write_index(flat, str(Path(tmp) / "flat.faiss"))
            self.refuse("does not hold the vectors", flat=Path(tmp) / "flat.faiss")
            hnsw = faiss.IndexHNSWFlat(384, 48, faiss.METRIC_INNER_PRODUCT)
            hnsw.add(wrong)
            faiss.write_index(hnsw, str(self.copy_final(tmp) / "hnsw48_bge_B.faiss"))
            self.refuse("hnsw48_bge_B.faiss does not hold the vectors", faiss_dir=Path(tmp))

    def test_bm25_files_of_another_set_under_the_right_name(self):
        for swapped, words in ((("vocab.tokenizer.json",), "vocabulary files"),
                               (("vocab.tokenizer.json", "vocab.index.json"), "vocabulary files")):
            with self.subTest(swapped), tempfile.TemporaryDirectory() as tmp:
                folder = Path(tmp) / "bm25"
                shutil.copytree(self.files.bm25, folder)
                for name in swapped:
                    shutil.copy(self.other.bm25 / name, folder / name)
                self.refuse(words, bm25=folder)

    def test_parents_with_other_texts(self):
        with tempfile.TemporaryDirectory() as tmp:
            parents = pd.read_parquet(self.files.parents)
            parents["text"] = parents.text.to_numpy()[::-1]
            parents.to_parquet(Path(tmp) / "parents.parquet")
            self.refuse("are not the ones", parents=Path(tmp) / "parents.parquet")


class DeviceTests(unittest.TestCase):
    def test_cuda_then_mps_then_cpu(self):
        for cuda, mps, expected in ((True, True, "cuda"), (False, True, "mps"), (False, False, "cpu")):
            with mock.patch("torch.cuda.is_available", return_value=cuda), \
                 mock.patch("torch.backends.mps.is_available", return_value=mps):
                self.assertEqual(pick_device(), expected)


if __name__ == "__main__":
    unittest.main()
