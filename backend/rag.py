"""The CyberRAG pipeline: load the saved files, retrieve, build the prompt, ask the LLM, check citations.

The retrieval, fusion, re-ranking, prompt, citation and LLM logic is moved here from
notebooks/02_evaluation.ipynb (Cells 9, 11, 12, 14 and 15), where it was tested. Nothing is
embedded, trained or downloaded at startup: the files built by the notebooks are only loaded.
"""
from . import config as cfg          # first: it sets the Hugging Face cache folder

import hashlib
import http.client
import importlib.util
import json
import logging
import math
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import urllib.request
from contextlib import contextmanager
from pathlib import Path

import numpy as np
import pandas as pd
import torch                         # before faiss (plan §6.2)
import faiss
import bm25s
from bm25s.tokenization import Tokenizer
from huggingface_hub import snapshot_download
from langchain_community.cross_encoders import HuggingFaceCrossEncoder
from sentence_transformers import SentenceTransformer

from .prompts import PASSAGE_TEMPLATE, REFUSAL, SYSTEM_PROMPT, USER_TEMPLATE

log = logging.getLogger("cyberrag")
logging.getLogger("sentence_transformers").setLevel(logging.WARNING)      # no progress bar per question

if sys.platform == "darwin":
    faiss.omp_set_num_threads(1)     # PyTorch + FAISS OpenMP clash on macOS (plan §6.2); see also search_children


class ArtifactError(RuntimeError):
    """A built file is missing or does not belong to the configured embedding set."""


class BadRequest(ValueError):
    """The question's settings cannot be used (unknown filter value, nothing matches, …)."""


class LLMUnavailable(RuntimeError):
    """The LLM cannot be used. `code` is a short machine-readable reason."""
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


# ═══ 1. BM25 tokenizer: keeps security identifiers whole (notebook 02, Cell 11) ═══
HYPHENS  = str.maketrans({c: "-" for c in "\u2010\u2011\u2012\u2212\u00ad"})     # not en/em dashes: those mark ranges
FAMILIES = "ac|at|au|ca|cm|cp|ia|ir|ma|mp|pe|pl|pm|ps|pt|ra|sa|sc|si|sr"
REV      = r"(?:\s?(?:r|rev\.?|revision)\s?(?P<{0}>\d{{1,2}})\b|-(?P<{0}d>\d)\b)?"
ID_RE = re.compile(
    r"(?P<attack>\bt\d{4}(?:\.\d{3})?\b)"
    rf"|(?P<ctl>\b(?:{FAMILIES})-\d{{1,2}}(?:\s?\(\d{{1,2}}\))?(?!\w))"
    r"|(?P<sp>\b(?:(?:nist\s?)?sp\s?(?P<sps>800|1800|500)|(?<![\d-])(?P<spb>800|1800))"
    r"-(?P<spn>\d{1,3}[a-z]?)(?!\d)" + REV.format("spr") + ")"
    r"|(?P<fips>\bfips\s?(?:pub\s?)?(?P<fn>\d{2,3})(?:-(?P<fr>\d))?\b)"
    r"|(?P<ir>\b(?:nist\s?)?ir\s?(?P<irn>\d{4}[a-z]?)(?!\d)" + REV.format("irr") + ")"
)
WORD_RE = re.compile(r"[^\W_]+")


def id_tokens(m):
    kind = m.lastgroup
    if kind == "attack":
        full = m.group()
        return [full, full.split(".")[0]] if "." in full else [full]
    if kind == "ctl":
        family, rest = m.group().split("-", 1)
        number, _, enhancement = rest.replace(" ", "").partition("(")
        base = f"{family}-{int(number)}"
        return [f"{base}({int(enhancement.rstrip(')'))})", base] if enhancement else [base]
    if kind == "sp":
        base = f"sp{m.group('sps') or m.group('spb')}-{m.group('spn')}"
        rev = m.group("spr") or m.group("sprd")
        return [f"{base}r{int(rev)}", base] if rev else [base]
    if kind == "fips":
        base = f"fips{m.group('fn')}"
        return [f"{base}-{m.group('fr')}", base] if m.group("fr") else [base]
    number = m.group("irn")
    base = f"ir{number}"
    rev = m.group("irr") or m.group("irrd")
    out = [f"{base}r{int(rev)}", base] if rev else [base]
    return out + [f"ir{number[:-1]}"] if number[-1].isalpha() else out


def security_split(text):
    text = text.lower().translate(HYPHENS)
    tokens, pos = [], 0
    for m in ID_RE.finditer(text):
        tokens += WORD_RE.findall(text[pos:m.start()])
        tokens += id_tokens(m)
        pos = m.end()
    return tokens + WORD_RE.findall(text[pos:])


# ═══ 2. Load the saved files and check that they belong together ═══
def pick_device(wanted="auto"):
    """CUDA, then Apple MPS, then the CPU."""
    if wanted != "auto":
        return wanted
    if torch.cuda.is_available():
        return "cuda"
    if getattr(torch.backends, "mps", None) and torch.backends.mps.is_available():
        return "mps"
    return "cpu"


def file_hash(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while block := f.read(chunk):
            h.update(block)
    return h.hexdigest()


def require(ok, message):
    if not ok:
        raise ArtifactError(message)


def read_json(path):
    require(path.exists(), f"Missing file: {path}. Copy the whole project folder, or run the notebooks first.")
    return json.loads(path.read_text(encoding="utf-8"))


def local_model(name):
    """(folder, commit) of a model already cached in models/. Never downloads."""
    try:
        path = snapshot_download(name, local_files_only=True,
                                 allow_patterns=["*.json", "*.txt", "model.safetensors", "1_Pooling/*", "2_Normalize/*"])
        require((Path(path) / "model.safetensors").exists(), "no weights")
    except Exception as e:
        raise ArtifactError(f"The model {name} is not in {cfg.MODELS_DIR}. "
                            "Copy the models/ folder from the build PC.") from e
    return path, Path(path).name


def clean(value):
    """A Parquet cell as a JSON value: NaN and empty text become None, arrays become lists."""
    if isinstance(value, np.ndarray):
        return [clean(v) for v in value]
    if value is None or (isinstance(value, float) and np.isnan(value)) or value == "":
        return None
    return value.item() if isinstance(value, np.generic) else value


class Store:
    """Parents, children, FAISS indexes and the BM25 index of ONE embedding set, checked before use."""

    def __init__(self, files):
        self.tag = files.tag
        for path in (files.parents, files.children, files.embeddings, files.flat, files.bm25):
            require(path.exists(), f"Missing for set {files.tag}: {path}. "
                                   "Copy the whole project folder, or run the notebooks first.")
        self._load_children(files)
        self._load_faiss(files)
        self._load_bm25(files)
        self._load_parents(files)

    # ── children: must be the exact file that was embedded ──
    def _load_children(self, files):
        info = read_json(files.manifest).get(self.tag)
        require(info, f"{files.manifest.name} has no entry for the set {self.tag}")
        self.children_sha = file_hash(files.children)
        require(info["children_sha256"] == self.children_sha,
                f"{files.children.name} is not the file that was embedded for {self.tag}")
        ch = pd.read_parquet(files.children, columns=["child_id", "parent_id", "text", "source", "doc_id",
                                                      "category", "tactics"])
        require(len(ch) == info["rows"], f"{files.children.name}: {len(ch)} rows, expected {info['rows']}")
        self.model_name, self.model_revision = info["model"], info["model_revision"]
        self.model_max_seq, self.dim = info["max_seq_length"], info["dim"]
        self.n_children = len(ch)
        self.child_id       = ch.child_id.to_numpy()
        self.child_parent   = ch.parent_id.to_numpy()
        self.child_text     = ch.text.to_numpy()
        self.child_source   = ch.source.to_numpy()
        self.child_doc      = ch.doc_id.to_numpy()
        self.child_category = ch.category.to_numpy()
        self.child_tactics  = [frozenset(t) if isinstance(t, np.ndarray) else frozenset() for t in ch.tactics]
        # Child rows of every parent, for the exact cosine of parents found only by BM25
        self.parent_rows = pd.Series(np.arange(len(ch))).groupby(self.child_parent).apply(np.array).to_dict()
        # Filter values offered by the app
        mitre = self.child_source == "MITRE"
        self.sources      = list(dict.fromkeys(self.child_source))
        self.attack_types = sorted(set(self.child_category[mitre]))
        self.tactics      = sorted(set().union(*self.child_tactics))

    # ── FAISS: every index must hold this set's vectors ──
    def _load_faiss(self, files):
        vectors = np.load(files.embeddings)
        require(vectors.shape == (self.n_children, self.dim),
                f"{files.embeddings.name}: shape {vectors.shape} does not match the {self.n_children} children")
        vec_sha = file_hash(files.embeddings)

        flat = faiss.read_index(str(files.flat))
        require(flat.ntotal == self.n_children and flat.d == self.dim
                and flat.metric_type == faiss.METRIC_INNER_PRODUCT
                and np.array_equal(flat.reconstruct_n(0, flat.ntotal), vectors),
                f"{files.flat.name} does not hold the vectors of {files.embeddings.name}")
        self.indexes, self.index_choice = {"flat": flat}, {}

        require(self.tag in cfg.INDEX_CHOICES, f"config.INDEX_CHOICES has no index files for the set {self.tag}")
        sample = np.linspace(0, self.n_children - 1, 50).astype(int)
        for kind, choice in cfg.INDEX_CHOICES[self.tag].items():
            path = files.faiss_dir / choice.folder / f"{choice.name}_{self.tag}.faiss"
            require(path.exists(), f"Missing for set {self.tag}: {path}")
            if choice.folder == "study":                 # one build_info.json for the whole folder
                info = read_json(path.parent / "build_info.json")
                spec = info["indexes"].get(choice.name, {}).get("spec", "")
            else:                                        # one .json next to each index
                info = read_json(path.with_suffix(".json"))
                spec = info["spec"]
            require(info["embeddings_sha256"] == vec_sha, f"{path.name} was built from other vectors than {self.tag}")
            index = faiss.read_index(str(path))
            require(index.ntotal == self.n_children and index.d == self.dim
                    and index.metric_type == faiss.METRIC_INNER_PRODUCT and spec.startswith(self.index_spec(index)),
                    f"{path.name} does not match its settings file ({spec}) or the children")
            # A stored vector must find itself: catches an index file saved under the wrong name
            _, ids = index.search(vectors[sample], 10, params=self.search_params(choice.param, choice.default))
            found = np.mean([row in hits for row, hits in zip(sample, ids)])
            require(found >= 0.9, f"{path.name} does not hold the vectors of {self.tag} ({found:.0%} found)")
            self.indexes[kind], self.index_choice[kind] = index, choice

    @staticmethod
    def index_spec(index):
        """What an index file really is, written as in its settings file, e.g. "IVF256,PQ48"."""
        if isinstance(index, faiss.IndexHNSWFlat):
            return f"HNSW{index.hnsw.nb_neighbors(1)},Flat"
        if isinstance(index, faiss.IndexIVFPQ):
            return f"IVF{index.nlist},PQ{index.pq.M}"
        if isinstance(index, faiss.IndexIVFFlat):
            return f"IVF{index.nlist},Flat"
        return type(index).__name__

    @staticmethod
    def search_params(param, value):
        """The setting is passed with each search, so two users cannot change each other's."""
        if param == "nprobe":
            return faiss.SearchParametersIVF(nprobe=int(value))
        return faiss.SearchParametersHNSW(efSearch=int(value))

    # ── BM25: one row per child, same order ──
    def _load_bm25(self, files):
        info = read_json(files.bm25 / "build_info.json")
        require(info["embedding_set"] == self.tag and info["children_sha256"] == self.children_sha,
                f"The BM25 index in {files.bm25} was built for {info['embedding_set']}, not for this {self.tag} file")
        require(info["tokenizer"] == "security-v1", f"Unexpected BM25 tokenizer version {info['tokenizer']}")
        self.bm25 = bm25s.BM25.load(str(files.bm25), show_progress=False)
        require(self.bm25.scores["num_docs"] == self.n_children, "The BM25 rows do not line up with the children")
        self.bm25_tok = Tokenizer(splitter=security_split, lower=False, stopwords="en")
        self.bm25_tok.load_vocab(str(files.bm25))
        self.bm25_tok.load_stopwords(str(files.bm25))
        vocab = self.bm25_tok.get_vocab_dict()
        self.bm25_empty_id = vocab.get("")
        require(vocab == self.bm25.vocab_dict and len(vocab) == info["vocab_size"],
                f"The vocabulary files in {files.bm25} do not belong to this BM25 index")
        # A child must be found by its own words: catches index files copied from another set
        sample = np.linspace(0, self.n_children - 1, 20).astype(int)
        queries = self.bm25_tok.tokenize([self.child_text[i] for i in sample], update_vocab=False, return_as="ids",
                                         show_progress=False)
        ids, _ = self.bm25.retrieve([[t for t in q if t != self.bm25_empty_id] for q in queries], k=10,
                                    show_progress=False)
        found = np.mean([row in hits for row, hits in zip(sample, ids)])
        require(found >= 0.9, f"The BM25 index in {files.bm25} does not hold the texts of {self.tag} ({found:.0%} found)")

    # ── parents: every child must have its parent ──
    def _load_parents(self, files):
        parents = pd.read_parquet(files.parents).set_index("parent_id", drop=False)
        require(parents.index.is_unique and set(self.child_parent) <= set(parents.index),
                f"{files.parents.name} does not contain the parents of {files.children.name}")
        self.parents = parents
        self.parent_text = dict(zip(parents.parent_id, parents.text))
        inside = np.mean([child_body(text)[:40] in self.parent_text[pid]
                          for pid, text in zip(self.child_parent, self.child_text)])
        require(inside >= 0.95, f"The texts in {files.parents.name} are not the ones {files.children.name} was cut "
                                f"from ({inside:.0%} match)")
        docs = parents[parents.source != "MITRE"].drop_duplicates("doc_id").sort_values(["source", "title"])
        self.documents = [{"doc_id": d, "source": s, "title": t}
                          for d, s, t in docs[["doc_id", "source", "title"]].itertuples(index=False, name=None)]
        self.doc_ids = set(self.child_doc)

    def parent(self, parent_id):
        """Full text and metadata of one parent (GET /parent/{id}), or None."""
        if parent_id not in self.parent_text:
            return None
        return {k: clean(v) for k, v in self.parents.loc[parent_id].items()}


# ═══ 3. Retrieval (notebook 02, Cells 9, 11 and 12) ═══
@contextmanager
def timed(timings, step):
    """Writes the milliseconds of a step into `timings`."""
    t0 = time.perf_counter()
    try:
        yield
    finally:
        timings[step] = round((time.perf_counter() - t0) * 1000, 2)


def child_body(text):
    """Child text without its '[doc > section]' context header line."""
    return text.split("\n", 1)[1] if text.startswith("[") and "\n" in text else text


class Retriever:
    def __init__(self, store, device="auto"):
        self.store = store
        self.device = pick_device(device)
        path, revision = local_model(store.model_name)
        require(revision == store.model_revision,
                f"{store.model_name}: the model in models/ is not the version that embedded the corpus")
        require(store.model_name in cfg.QUERY_PREFIX, f"config.QUERY_PREFIX has no entry for {store.model_name}")
        self.query_prefix = cfg.QUERY_PREFIX[store.model_name]
        self.embedder = SentenceTransformer(path, device=self.device)
        self.embedder.max_seq_length = store.model_max_seq
        self.reranker = HuggingFaceCrossEncoder(model_name=local_model(cfg.RERANK_MODEL)[0],
                                                model_kwargs={"device": self.device})
        self.ce_tok = self.reranker.client.tokenizer
        self.rerank_max = min(cfg.RERANK_MAX, int(self.ce_tok.model_max_length))

    def embed(self, question):
        return self.embedder.encode([self.query_prefix + question], normalize_embeddings=True,
                                    convert_to_numpy=True, show_progress_bar=False)[0].astype("float32")

    def filter_rows(self, sources=None, doc_id=None, attack_types=None, tactics=None):
        """Child rows allowed by the filters, or None when nothing is filtered out (plan §13.1 step 4).
           The ATT&CK filters apply to MITRE rows only; other ticked sources pass unchanged."""
        s = self.store
        for name, chosen, known in (("source", sources, s.sources), ("ATT&CK object type", attack_types, s.attack_types),
                                    ("tactic", tactics, s.tactics)):
            unknown = sorted(set(chosen or []) - set(known))
            if unknown:
                raise BadRequest(f"Unknown {name}: {', '.join(unknown)}. Choose from: {', '.join(known)}.")
        if sources is not None and not sources:
            raise BadRequest("No source is selected. Select at least one.")
        if doc_id is not None and doc_id not in s.doc_ids:
            raise BadRequest(f"Unknown document: {doc_id}.")
        mask = np.ones(s.n_children, dtype=bool)
        if sources:
            mask &= np.isin(s.child_source, sources)
        if doc_id is not None:
            mask &= s.child_doc == doc_id
        if attack_types or tactics:
            allowed = s.child_source == "MITRE"
            if attack_types:
                allowed &= np.isin(s.child_category, attack_types)
            if tactics:
                wanted = set(tactics)
                allowed &= np.fromiter((bool(t & wanted) for t in s.child_tactics), bool, s.n_children)
            mask &= allowed | (s.child_source != "MITRE")
        if not mask.any():
            raise BadRequest("No passage matches this combination of filters. Change or clear a filter.")
        return None if mask.all() else np.flatnonzero(mask).astype("int64")

    def exact(self, rows, qvec):
        """Exact cosine of the question with stored child vectors."""
        flat = self.store.indexes["flat"]
        return np.vstack([flat.reconstruct(int(r)) for r in rows]) @ qvec

    def search_children(self, qvec, k, kind="flat", value=None, rows=None):
        """The k best child rows. A filter always searches the exact Flat index. The results of an
           approximate index are re-ordered by exact cosine; IVF+PQ first fetches 4 times more."""
        if sys.platform == "darwin":
            faiss.omp_set_num_threads(1)                         # counts per thread, so set it in the one that searches
        if rows is not None or kind == "flat":
            params = faiss.SearchParameters(sel=faiss.IDSelectorBatch(rows)) if rows is not None else None
            _, ids = self.store.indexes["flat"].search(qvec[None, :], k, params=params)
            return ids[0][ids[0] >= 0]                           # -1 is padding
        choice = self.store.index_choice[kind]
        params = self.store.search_params(choice.param, value or choice.default)
        _, ids = self.store.indexes[kind].search(qvec[None, :], k * choice.k_factor, params=params)
        ids = ids[0][ids[0] >= 0]
        if len(ids):
            ids = ids[np.argsort(-self.exact(ids, qvec), kind="stable")][:k]
        return ids

    def dense_parents(self, qvec, kind="flat", value=None, rows=None, n_parents=cfg.N_CANDIDATES):
        """(ranked distinct parents, children fetched). Children are fetched 40, 80, 160, 200 at a time
           until 20 parents are found. A parent's score is the exact cosine of its best child."""
        k = cfg.K_FIRST
        while True:
            ids = self.search_children(qvec, k, kind, value, rows)
            best = {}                                            # parent → best child row
            for r in ids:
                best.setdefault(self.store.child_parent[r], r)
            if len(best) >= n_parents or k >= cfg.K_MAX or len(ids) < k:
                break
            k = min(2 * k, cfg.K_MAX)
        pids = list(best)[:n_parents]
        rows_best = np.array([best[p] for p in pids], dtype="int64")
        cos = self.exact(rows_best, qvec) if pids else np.array([])
        return pd.DataFrame({"parent_id": pids, "dense_rank": np.arange(1, len(pids) + 1),
                             "cosine": np.round(cos.astype(float), 4), "best_child": rows_best}), len(ids)

    def bm25_parents(self, question, rows=None, k=cfg.BM25_K):
        """Top-k BM25 children (zero scores dropped) collapsed to parents; a parent ranks by its best child."""
        s = self.store
        ids = [i for i in s.bm25_tok.tokenize([question], update_vocab=False, return_as="ids",
                                              show_progress=False)[0] if i != s.bm25_empty_id]
        if not ids:
            return pd.DataFrame({"parent_id": pd.Series(dtype=object), "bm25_rank": pd.Series(dtype="int64"),
                                 "bm25": pd.Series(dtype=float)})
        mask = None
        if rows is not None:
            mask = np.zeros(s.n_children, dtype="float32")
            mask[rows] = 1.0
        res, scores = s.bm25.retrieve([ids], k=k, weight_mask=mask, show_progress=False)
        best = {}
        for r, score in zip(res[0], scores[0]):
            if score > 0:
                best.setdefault(s.child_parent[r], float(score))
        return pd.DataFrame({"parent_id": list(best), "bm25_rank": np.arange(1, len(best) + 1),
                             "bm25": np.round(list(best.values()), 3)})

    def fuse(self, dense, kw, qvec, n_parents=cfg.N_CANDIDATES):
        """Weighted reciprocal rank fusion of the two parent lists; the top 20 go on. A parent found only
           by BM25 gets the exact cosine of the best of its own children."""
        fused = dense.merge(kw, on="parent_id", how="outer")
        w_d, w_b = cfg.RRF_WEIGHTS
        fused["fused"] = ((w_d / (cfg.RRF_C + fused.dense_rank)).fillna(0)
                          + (w_b / (cfg.RRF_C + fused.bm25_rank)).fillna(0))
        fused = fused.sort_values(["fused", "dense_rank"], ascending=[False, True], na_position="last").head(n_parents)
        for i in fused.index[fused.best_child.isna()]:
            prow = self.store.parent_rows[fused.at[i, "parent_id"]]
            sims = self.exact(prow, qvec)
            fused.at[i, "best_child"], fused.at[i, "cosine"] = int(prow[sims.argmax()]), round(float(sims.max()), 4)
        fused["best_child"] = fused.best_child.astype("int64")
        return fused.reset_index(drop=True)

    def n_tokens(self, text):
        return len(self.ce_tok(text, add_special_tokens=False)["input_ids"])

    def window(self, text, best_child, budget, enc=None):
        """The part of a parent around its best child, `budget` tokens long. Starts at the top of the
           parent when the child cannot be located, and never in the middle of a word."""
        enc = enc or self.ce_tok(text, add_special_tokens=False, return_offsets_mapping=True)
        offs = enc["offset_mapping"]
        body = child_body(self.store.child_text[best_child])
        pos = next((text.find(body[:n]) for n in (80, 40, 20) if text.find(body[:n]) >= 0), -1)
        t0 = next((i for i, (a, _) in enumerate(offs) if a >= max(pos, 0)), 0)      # first token of the child
        start = max(0, min(t0 - max(budget - self.n_tokens(body), 0) // 2, len(offs) - budget))
        toks = enc.tokens()
        while start > 0 and toks[start].startswith("##"):
            start -= 1
        end = min(start + budget, len(offs)) - 1
        return text[offs[start][0]: offs[end][1]]

    def passage_for(self, question, parent_id, best_child):
        """What the re-ranker reads: the whole parent if the pair fits in 512 tokens, else a window."""
        text = self.store.parent_text[parent_id]
        q_len = self.n_tokens(question)
        enc = self.ce_tok(text, add_special_tokens=False, return_offsets_mapping=True)
        if q_len + len(enc["offset_mapping"]) + 3 <= self.rerank_max:               # [CLS] q [SEP] p [SEP]
            return text
        budget = max(self.rerank_max - 3 - q_len - cfg.WINDOW_MARGIN, cfg.MIN_WINDOW)
        return self.window(text, best_child, budget, enc)

    def rerank(self, question, cands):
        """Candidates sorted by the cross-encoder score (ties: the earlier candidate first)."""
        pairs = [(question, self.passage_for(question, pid, int(bc)))
                 for pid, bc in zip(cands.parent_id, cands.best_child)]
        scores = np.asarray(list(self.reranker.score(pairs)), dtype=float) if pairs else np.array([])
        out = cands.assign(rerank=scores, pre_rank=np.arange(1, len(cands) + 1))
        out = out.sort_values(["rerank", "pre_rank"], ascending=[False, True]).reset_index(drop=True)
        out["rerank"] = out["rerank"].round(4)                   # rounded for display only
        return out

    def retrieve(self, question, qvec, k=cfg.K_DEFAULT, kind="flat", value=None, rows=None,
                 use_hybrid=True, use_rerank=True, timings=None):
        """(top k parents with all their scores, counts for the diagnostics panel)."""
        timings = {} if timings is None else timings
        with timed(timings, "dense_search"):
            cands, fetched = self.dense_parents(qvec, kind, value, rows)
        if use_hybrid:
            with timed(timings, "bm25"):
                kw = self.bm25_parents(question, rows)
            with timed(timings, "fusion"):
                cands = self.fuse(cands, kw, qvec)
        n_cands = len(cands)
        if use_rerank:
            with timed(timings, "rerank"):
                cands = self.rerank(question, cands)
        top = cands.head(k).reset_index(drop=True)
        return top, {"children_fetched": fetched, "candidate_parents": n_cands,
                     "parents_reranked": n_cands if use_rerank else 0}

    def index_check(self, qvec, kind, value, k=cfg.K_FIRST):
        """How close the chosen index is to exact search: shared results in the top 40, and both times."""
        timings = {}
        with timed(timings, "index_ms"):
            got = self.search_children(qvec, k, kind, value)
        with timed(timings, "flat_ms"):
            exact = self.search_children(qvec, k)
        return {"overlap": len(set(got) & set(exact)), "of": k, **timings}


# ═══ 4. Citation check (notebook 02, Cell 15) ═══
CITE_RE = re.compile(r"\[(\d+(?:\s*[,\u2013-]\s*\d+)*)\]")          # [2] [2][4] [2, 4] [2-4]
REFUSAL_LOOSE = re.compile(r"do(?:es)? not contain (?:enough|sufficient) information", re.I)


def _words(t):
    return re.sub(r"\W+", " ", t.lower()).strip()


def cited_numbers(answer):
    out = []
    for group in CITE_RE.findall(answer):
        for part in re.split(r"\s*,\s*", group):
            rng = re.fullmatch(r"(\d+)\s*[\u2013-]\s*(\d+)", part)          # a range such as 2-4
            if rng and int(rng[2]) - int(rng[1]) < 100:
                out += range(int(rng[1]), int(rng[2]) + 1)
            else:                                        # one number, or not a real range such as [1-99999999]
                out += [int(n) for n in re.findall(r"\d+", part)]
    return out


def check_citations(answer, k):
    """Format only: cited numbers must exist; no valid citation and no refusal → "unsupported".
       refused = the exact rule-3 sentence (ignoring case and punctuation); refused_loose = also reworded."""
    cited = cited_numbers(answer)
    valid = sorted({c for c in cited if 1 <= c <= k})
    invalid = sorted({c for c in cited if not 1 <= c <= k})
    refused = _words(REFUSAL) in _words(answer)
    loose = refused or bool(REFUSAL_LOOSE.search(answer))
    return {"citations": valid, "invalid_citations": invalid, "refused": refused, "refused_loose": loose,
            "unsupported": (not valid) and not loose}


# ═══ 5. The LLM (notebook 02, Cell 15) ═══
THINK_BLOCK = re.compile(r"<think>.*?</think>\s*", flags=re.DOTALL)
CJK_CITATION = re.compile(r"\u3010(\d+(?:\s*[,\u2013-]\s*\d+)*)\u3011")     # gpt-oss sometimes writes 【1】 instead of [1]


def hide_keys(text):
    """Never let an API key reach a log line or an error message."""
    for opt in cfg.LLM_OPTIONS.values():
        value = os.environ.get(opt["key"]) if opt["key"] else None
        if value:
            text = text.replace(value, "***")
    return text


class LLMClient:
    """One chat model at temperature 0. `check()`, `ready()` and `generate()` raise LLMUnavailable with a clear message."""
    # Shared by all local models: only one is in memory, so switching must wait until the running answer is done
    _local_turn = threading.Lock()

    def __init__(self, provider=cfg.LLM_PROVIDER, model=cfg.LLM_MODEL, base_url=None):
        if provider not in cfg.LLM_OPTIONS:
            raise ValueError(f"LLM_PROVIDER must be one of {', '.join(cfg.LLM_OPTIONS)}, not '{provider}'")
        self.provider = provider
        self.opt = cfg.LLM_OPTIONS[provider]
        self.model = model or self.opt["model"]
        self.base_url = base_url or self.opt.get("base_url")
        if provider == "lmstudio":                               # with or without /v1 at the end: both work
            self.base_url = self.base_url.rstrip("/").removesuffix("/v1") + "/v1"
        self.context = self.opt["context"]
        self.id = f"{provider}:{self.model}"
        self.local = provider == "lmstudio"
        self.served = self.model                                 # the name LM Studio lists it under
        self._chat = None

    def check(self):
        """Can the LLM be used? Online providers: only the key is checked, nothing is sent.
           Returns False when LM Studio still has to load the model, else True."""
        if self.opt["key"] and not os.environ.get(self.opt["key"]):
            raise LLMUnavailable("llm_no_key", f"{self.opt['key']} was not found. Add the line "
                                 f"{self.opt['key']}=your-key to the .env file and restart the backend. "
                                 "On a Hugging Face Space, add it under Settings, Variables and secrets.")
        if importlib.util.find_spec(self.opt["pkg"].replace("-", "_")) is None:
            raise LLMUnavailable("llm_no_package", f"The Python package {self.opt['pkg']} is not installed. "
                                 "Run: pip install -r backend/requirements.txt")
        return not self.local or self._lmstudio_loaded()[0]

    @contextmanager
    def ready(self, timings):
        """`with llm.ready(timings): llm.generate(…)`. A local model gets its turn and is loaded first if needed;
           the wait is reported as the step "llm_load"."""
        if not self.local:
            yield
            return
        t0 = time.perf_counter()
        with self._local_turn:
            if not self.check():
                self._load_lmstudio(self._lmstudio_loaded()[1])
            timings["llm_load"] = round((time.perf_counter() - t0) * 1000, 2)
            yield

    def _lmstudio_loaded(self):
        """(is our model loaded with enough context?, chat models now in memory)"""
        root = self.base_url.removesuffix("/v1")
        try:
            with urllib.request.urlopen(f"{root}/api/v0/models", timeout=5) as r:
                models = {m["id"]: m for m in json.load(r)["data"]}
        except (OSError, http.client.HTTPException, ValueError, KeyError, TypeError, AttributeError) as e:
            raise LLMUnavailable("llm_unreachable", f"LM Studio's server does not answer at {root}. "
                                 "Open LM Studio and start it (Developer tab, Start Server).") from e
        chat = [i for i, m in models.items() if m.get("type") != "embeddings" and "embed" not in i]
        served = self.find_model(chat)
        if served is None:
            raise LLMUnavailable("llm_model_missing", f"The model '{self.model}' is not downloaded in LM Studio. "
                                 f"Downloaded: {', '.join(chat) or 'none'}.")
        if served != self.served:
            self.served, self._chat = served, None
        info = models[served]
        in_memory = [i for i in chat if models[i].get("state") == "loaded"]
        return served in in_memory and (info.get("loaded_context_length") or 0) >= cfg.LLM_CONTEXT, in_memory

    def find_model(self, chat):
        """The name LM Studio lists our model under, or None. LM Studio's names differ between computers and
           downloads: "qwen3.5-4b" can be "qwen/qwen3.5-4b", "google/gemma-4-e4b" can be "gemma-4-e4b@q4_0"
           or "google/gemma-4-e4b-qat". An exact match wins; otherwise the shortest name that starts with ours."""
        if self.model in chat:
            return self.model
        want = self.model.split("/")[-1].lower()
        base = {i: i.split("/")[-1].split("@")[0].lower() for i in chat}
        same = [i for i in chat if base[i] == want]
        longer = sorted((i for i in chat if base[i].startswith(want + "-")), key=len)
        return (same or longer or [None])[0]

    def _load_lmstudio(self, in_memory):
        """`lms load` with the context length we need; one chat model in memory at a time."""
        lms = shutil.which("lms") or next((str(p) for p in (Path.home() / ".lmstudio" / "bin" / n
                                                            for n in ("lms.exe", "lms")) if p.exists()), None)
        if lms is None:
            raise LLMUnavailable("llm_not_loaded", f"Load '{self.model}' in LM Studio with Context Length "
                                 f"{cfg.LLM_CONTEXT}, then ask again.")
        log.info("Loading %s in LM Studio (context %s) ...", self.model, cfg.LLM_CONTEXT)
        try:
            for other in in_memory:
                subprocess.run([lms, "unload", other], capture_output=True, timeout=60)
            res = subprocess.run([lms, "load", self.served, "--context-length", str(cfg.LLM_CONTEXT), "-y"],
                                 capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
        except (OSError, subprocess.TimeoutExpired) as e:
            raise LLMUnavailable("llm_not_loaded", f"LM Studio could not load '{self.model}' ({type(e).__name__}).") from e
        if res.returncode != 0:
            raise LLMUnavailable("llm_not_loaded", f"LM Studio could not load '{self.model}': "
                                 f"{(res.stderr or res.stdout).strip()[-300:]}")

    def _client(self):
        if self._chat is None:
            from langchain.chat_models import init_chat_model
            extra = {"max_tokens": cfg.LLM_MAX_TOKENS, "timeout": cfg.LLM_TIMEOUT_S,
                     "max_retries": 1 if self.provider == "gemini" else 0}     # Gemini counts the first try
            if self.provider == "lmstudio":
                extra |= {"base_url": self.base_url, "api_key": "lm-studio", "extra_body": {"reasoning_effort": "none"}}
            elif self.base_url:
                extra |= {"base_url": self.base_url, "api_key": os.environ[self.opt["key"]]}
            # Thinking tokens count toward max_tokens: keep them (almost) off
            if self.provider == "gemini" and self.model.startswith("gemini-2"):
                extra["thinking_budget"] = 0
            elif self.provider == "groq":
                extra["reasoning_effort"] = "low"
            self._chat = init_chat_model(f"{self.opt['lc']}:{self.served}", temperature=0, **extra)
        return self._chat

    def generate(self, prompt, system):
        """(answer, cut_off). cut_off = the answer hit the token limit."""
        try:
            reply = self._client().invoke([("system", system), ("human", prompt)])
        except Exception as e:
            raise self._explain(e) from e
        answer = reply.content if isinstance(reply.content, str) else "".join(
            part.get("text", "") for part in reply.content if isinstance(part, dict))
        answer = CJK_CITATION.sub(r"[\1]", THINK_BLOCK.sub("", answer)).strip()
        if not answer or answer.startswith("<think>"):
            raise LLMUnavailable("llm_empty_answer", "The LLM returned an empty answer. Ask again.")
        finish = (getattr(reply, "response_metadata", None) or {}).get("finish_reason", "")
        return answer, str(finish).lower() in ("length", "max_tokens")

    def _explain(self, e):
        """A provider error as one clear sentence."""
        name, where = type(e).__name__, f"{self.provider} ({self.model})"
        status = next((s for s in (getattr(e, "status_code", None), getattr(e, "code", None),
                                   getattr(e.__cause__, "code", None)) if isinstance(s, int)), None)
        log.warning("LLM call failed: %s: %s", name, hide_keys(str(e))[:500])
        text = str(e).lower()
        if status in (401, 403) or "api key not valid" in text or "api_key_invalid" in text:     # Google sends 400
            return LLMUnavailable("llm_bad_key", f"{where} refused the API key. Check {self.opt['key']} in .env.")
        if status == 429:
            return LLMUnavailable("llm_rate_limit", f"{where}: the rate limit is reached. Wait a minute and ask again.")
        if status == 404:
            return LLMUnavailable("llm_model_missing", f"{where}: this model was not found.")
        if "timeout" in name.lower():
            return LLMUnavailable("llm_timeout", f"{where} did not answer within {cfg.LLM_TIMEOUT_S} seconds.")
        if status == 413 or (status == 400 and (self.provider == "lmstudio" or "context" in text or "token" in text)):
            return LLMUnavailable("llm_bad_request", f"{where} refused the request. If this happens again, "
                                                     f"use a smaller k. Details: {hide_keys(str(e))[:200]}")
        if "connect" in name.lower():
            return LLMUnavailable("llm_unreachable", f"{where} cannot be reached. Check that it is running or that "
                                                     "you are online.")
        return LLMUnavailable("llm_error", f"{where} failed: {name}: {hide_keys(str(e))[:300]}")


# ═══ 6. The whole pipeline ═══
class NoCache:
    """The place of the semantic cache (plan §13.3), not built yet. A real cache implements these two
       methods and is passed to RagPipeline(cache=…). `settings_key` covers every setting that can change
       an answer, as the plan's hit rule needs."""
    enabled = False

    def lookup(self, question, qvec, settings_key):
        return None                                              # or a stored response

    def store(self, question, qvec, settings_key, response):
        pass


class RagPipeline:
    def __init__(self, files=None, device=cfg.DEVICE, llm=None, cache=None):
        self.store = Store(files or cfg.Files.for_set(cfg.EMBED_SET))
        self.retriever = Retriever(self.store, device)
        self.llm = llm or LLMClient()                            # the default model
        self.llms = {f"{p}:{m}": LLMClient(p, m) for p, m in cfg.LLM_CHOICES}
        self.cache = cache or NoCache()
        self._lock = threading.Lock()                            # models and tokenizers are not thread-safe

    def models(self):
        """All models the app offers, the default first."""
        return {self.llm.id: self.llm, **{i: c for i, c in self.llms.items() if i != self.llm.id}}

    def pick_llm(self, llm_id=None):
        models = self.models()
        if llm_id is not None and llm_id not in models:
            raise BadRequest(f"Unknown model: {llm_id}. Choose from: {', '.join(models)}.")
        return models[llm_id or self.llm.id]

    def index_setting(self, index_type, nprobe=None, efSearch=None):
        """(name of the setting, value) for an index type; Flat has none."""
        if index_type == "flat":
            return None, None
        choice = self.store.index_choice[index_type]
        value = (nprobe if choice.param == "nprobe" else efSearch) or choice.default
        if choice.param == "nprobe" and value > self.store.indexes[index_type].nlist:
            raise BadRequest(f"nprobe can be at most {self.store.indexes[index_type].nlist} "
                             "(the number of clusters of this index).")
        return choice.param, value

    def llm_tokens(self, text):
        """A careful estimate of the tokens a text costs the LLM: LLMs split numbers into single digits, so a
           table of numbers costs up to 2.4 times more than the embedding model's count suggests."""
        digits = sum(ch.isdigit() for ch in text)
        return math.ceil(cfg.LLM_TOKEN_MARGIN * (self.retriever.n_tokens(re.sub(r"\d", " ", text)) + digits))

    def fit_texts(self, top, question, llm):
        """(passage texts for the prompt, trimmed?). Whole parents, unless the LLM's window is too small for
           them (plan §13.1 step 8): then the lowest-ranked are cut to the window around their best child."""
        texts = [self.store.parent_text[p] for p in top.parent_id]
        trimmed = [False] * len(texts)
        if llm.context is None:
            return texts, trimmed
        costs = [self.llm_tokens(t) for t in texts]
        frame = self.llm_tokens(SYSTEM_PROMPT + self.user_prompt(top, [""] * len(top), question))
        over = frame + sum(costs) - (llm.context - cfg.LLM_MAX_TOKENS)
        for i in reversed(range(len(texts))):
            size = self.retriever.n_tokens(texts[i])
            keep = max(int(size * (costs[i] - over) / costs[i]), cfg.MIN_WINDOW)
            if over > 0 and keep < size:
                texts[i] = self.retriever.window(texts[i], int(top.best_child[i]), keep)
                over -= costs[i] - self.llm_tokens(texts[i])
                trimmed[i] = True
        return texts, trimmed

    def user_prompt(self, top, texts, question):
        """Numbered passages [1] … [k] in the §14 format, then the question."""
        blocks = []
        for n, (pid, text) in enumerate(zip(top.parent_id, texts), 1):
            m = self.store.parents.loc[pid]
            blocks.append(PASSAGE_TEMPLATE.format(
                n=n, source=m.source, title=m.title,
                section_or_id=m.attack_id if m.source == "MITRE" else m.section_path,
                date=m.date if isinstance(m.date, str) and m.date else "n.d.", url=m.url, parent_text=text))
        return USER_TEMPLATE.format(context="\n\n".join(blocks), question=question)

    def passages(self, top, texts, trimmed, citations):
        """The sources shown next to the answer: the exact text the LLM read, its metadata and every score.
           A score is None when that step was off, or (BM25) when the parent was not among its top 40 children."""
        out = []
        for i, row in enumerate(top.to_dict("records")):
            m = self.store.parent(row["parent_id"])
            row = {name: clean(v) for name, v in row.items()}
            rank = {r: None if row.get(r) is None else int(row[r]) for r in ("dense_rank", "bm25_rank")}
            out.append({
                "n": i + 1, "cited": i + 1 in citations, "parent_id": row["parent_id"], "source": m["source"],
                "title": m["title"], "section": m["section_path"], "attack_id": m["attack_id"],
                "date": m["date"], "url": m["url"], "text": texts[i], "trimmed": trimmed[i],
                "cosine": row["cosine"], "bm25": row.get("bm25"), "rerank": row.get("rerank"),
                "fused": row.get("fused"), **rank,
                "metadata": {"doc_id": m["doc_id"], "category": m["category"], "part": m["part"],
                             "pub_number": m["pub_number"], "n_tokens": m["n_tokens"], "domains": m["domains"] or [],
                             "tactics": m["tactics"] or [], "platforms": m["platforms"] or [],
                             "best_child": self.store.child_id[row["best_child"]]}})
        return out

    def ask(self, question, k=cfg.K_DEFAULT, index_type=cfg.DEFAULT_INDEX, nprobe=None, efSearch=None, sources=None,
            doc_id=None, attack_types=None, tactics=None, use_hybrid=True, use_rerank=True, index_check=False,
            llm=None):
        """One question → the response of POST /ask (plan §13.1)."""
        rows = self.retriever.filter_rows(sources, doc_id, attack_types, tactics)
        param, value = self.index_setting(index_type, nprobe, efSearch)
        llm = self.pick_llm(llm)
        llm.check()                                              # fail early, before any work
        settings = {"k": k, "index_type": index_type, "index_param": param, "index_value": value,
                    "index_used": "flat" if rows is not None else index_type,
                    "sources": sources, "doc_id": doc_id, "attack_types": attack_types, "tactics": tactics,
                    "use_hybrid": use_hybrid, "use_rerank": use_rerank, "embedding_set": self.store.tag,
                    "llm": llm.id}
        settings_key = json.dumps(settings, sort_keys=True)

        timings, t0 = {}, time.perf_counter()
        with self._lock:
            with timed(timings, "embed"):
                qvec = self.retriever.embed(question)
            hit = self.cache.lookup(question, qvec, settings_key)
            if hit is not None:
                return {**hit, "cache_hit": True}
            top, counts = self.retriever.retrieve(question, qvec, k, index_type, value, rows,
                                                  use_hybrid, use_rerank, timings)
            texts, trimmed = self.fit_texts(top, question, llm)
        with llm.ready(timings), timed(timings, "llm"):
            answer, cut_off = llm.generate(self.user_prompt(top, texts, question), SYSTEM_PROMPT)
        checks = check_citations(answer, len(top))
        timings["total"] = round((time.perf_counter() - t0) * 1000, 2)

        closeness = None
        if index_check and rows is None:                         # not in the total: it is only a diagnostic
            with self._lock:
                closeness = self.retriever.index_check(qvec, index_type, value)
        response = {"question": question, "answer": answer, **checks, "cut_off": cut_off,
                    "passages": self.passages(top, texts, trimmed, checks["citations"]),
                    "timings_ms": timings, "diagnostics": {**counts, "device": self.retriever.device},
                    "index_check": closeness, "exact_fallback": rows is not None, "cache_hit": False,
                    "settings": settings}
        self.cache.store(question, qvec, settings_key, response)
        return response
