"""All settings of the CyberRAG backend in one place.

Paths are worked out from the location of this file, so the project folder can be copied to
any machine. Any value marked "env" can also be changed with an environment variable or a
line in .env, without editing code.

This module must be imported before any Hugging Face library: it points their cache at models/.
"""
import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

# ── Project folder ───────────────────────────────────────────────────────────
PROJECT_DIR = Path(os.environ.get("CYBER_RAG_ROOT") or Path(__file__).resolve().parents[1])
load_dotenv(PROJECT_DIR / ".env")                        # API keys; never printed or logged

PROCESSED_DIR  = PROJECT_DIR / "data" / "processed"
MODELS_DIR     = PROJECT_DIR / "models"                  # Hugging Face cache, filled by the notebooks
EMBEDDINGS_DIR = PROJECT_DIR / "index" / "embeddings"
FAISS_DIR      = PROJECT_DIR / "index" / "faiss"
BM25_DIR       = PROJECT_DIR / "index" / "bm25"
WEB_DIR        = PROJECT_DIR / "frontend" / "dist"       # the built React app

os.environ["HF_HOME"] = str(MODELS_DIR)
os.environ["HF_HUB_CACHE"] = str(MODELS_DIR / "hub")     # would win over HF_HOME if already set on the machine
os.environ["HF_HUB_OFFLINE"] = "1"                       # the backend never downloads a model
os.environ["TOKENIZERS_PARALLELISM"] = "false"

# ══ THE ONE SWITCH: the embedding set the app uses (same as FINAL_SET in notebook 02, Cell 9) ══
EMBED_SET = os.environ.get("CYBER_RAG_SET") or "bge_B"     # env

DEVICE = os.environ.get("CYBER_RAG_DEVICE") or "auto"      # env: "auto" = CUDA, then Apple MPS, then CPU


# ── Index files and their settings, per embedding set (notebook 02, Cells 13–14) ─────────────
@dataclass(frozen=True)
class IndexChoice:
    folder: str          # sub-folder of index/faiss/
    name: str            # the file is <name>_<set>.faiss
    param: str           # the search setting: "nprobe" or "efSearch"
    default: int         # its value chosen in the index study
    k_factor: int = 1    # fetch this many times more children, then re-score exactly


# Only bge_B: setting A was dropped in step 1 (notebook 02, Cell 10). Names and values must match
# outputs/faiss_choice.json and the E5 runs (eval/runs/e5_*_bge_B_*.json) after the index study on bge_B.
INDEX_CHOICES = {
    "bge_B": {"ivf":   IndexChoice("final", "ivf64_flat", "nprobe", 16),
              "ivfpq": IndexChoice("final", "ivf256_pq48", "nprobe", 64, k_factor=4),
              "hnsw":  IndexChoice("final", "hnsw48", "efSearch", 64)},
}
INDEX_TYPES = ("flat", "ivf", "ivfpq", "hnsw")
DEFAULT_INDEX = "hnsw"   # the app default chosen in notebook 02, Cell 13: the fastest of the three chosen
                         # settings (outputs/faiss_choice.json → app_default)


@dataclass(frozen=True)
class Files:
    """The files of one embedding set."""
    tag: str
    parents: Path
    children: Path
    embeddings: Path
    manifest: Path
    faiss_dir: Path
    flat: Path
    bm25: Path

    @classmethod
    def for_set(cls, tag):
        model, _, setting = tag.partition("_")
        children = f"children_{setting}_minilm.parquet" if model == "minilm" else f"children_{setting}.parquet"
        return cls(tag=tag,
                   parents=PROCESSED_DIR / "parents.parquet",
                   children=PROCESSED_DIR / children,
                   embeddings=EMBEDDINGS_DIR / f"embeddings_{tag}.npy",
                   manifest=EMBEDDINGS_DIR / "manifest.json",
                   faiss_dir=FAISS_DIR,
                   flat=FAISS_DIR / f"flat_{tag}.faiss",
                   bm25=BM25_DIR / tag)


# ── Retrieval (notebook 02, Cells 9, 11 and 12; plan §13.1) ──────────────────
# The question prefix of each embedding model (outputs/run_config.json)
QUERY_PREFIX = {"BAAI/bge-small-en-v1.5": "Represent this sentence for searching relevant passages: ",
                "sentence-transformers/all-MiniLM-L12-v2": ""}
N_CANDIDATES  = 20            # distinct parents passed on to fusion and re-ranking
K_FIRST       = 40            # children fetched first …
K_MAX         = 200           # … doubled until 20 distinct parents are found, at most this many
BM25_K        = 40            # children from BM25
RRF_C         = 60            # reciprocal rank fusion constant
RRF_WEIGHTS   = (0.5, 0.5)    # dense : BM25
RERANK_MODEL  = "cross-encoder/ms-marco-MiniLM-L-6-v2"
RERANK_MAX    = 512           # input limit of the re-ranker (tokens)
WINDOW_MARGIN = 2             # spare tokens: re-tokenizing a cut-out window can add 1–2

K_DEFAULT          = 5         # parents passed to the LLM
K_LIMIT            = 10
MIN_WINDOW         = 128      # a trimmed passage is never shorter than this many tokens
QUESTION_MAX_CHARS = 2000
EF_SEARCH_LIMIT    = 1024

# ── LLM (notebook 02, Cell 15) ───────────────────────────────────────────────
LLM_PROVIDER = os.environ.get("LLM_PROVIDER") or "lmstudio"   # env: lmstudio | gemini | groq | openrouter
LLM_MODEL    = os.environ.get("LLM_MODEL") or None          # env: None = the provider's default model
# context: tokens the prompt + answer may use. None = so large that it never matters here.
# LM Studio: 127.0.0.1, because "localhost" costs 2 extra seconds per connection on Windows.
# Groq: the free tier refuses requests above 8,000 tokens per minute.
LLM_OPTIONS = {
    "lmstudio":   dict(lc="openai", model="google/gemma-4-e4b", pkg="langchain-openai", key=None, context=8192,
                       base_url=os.environ.get("LMSTUDIO_BASE_URL") or "http://127.0.0.1:1234/v1"),   # env
    "gemini":     dict(lc="google_genai", model="gemini-3.5-flash-lite", pkg="langchain-google-genai",
                       key="GOOGLE_API_KEY", context=None),
    "groq":       dict(lc="groq", model="openai/gpt-oss-20b", pkg="langchain-groq", key="GROQ_API_KEY", context=8000),
    "openrouter": dict(lc="openai", model="openai/gpt-oss-20b:free", pkg="langchain-openai",
                       key="OPENROUTER_API_KEY", context=None, base_url="https://openrouter.ai/api/v1"),
}
# The models offered in the app, as (provider, model): the four compared in notebook 02, Cell 15.
# The default above is always offered too. The choice is sent with each question ("llm" in POST /ask).
LLM_CHOICES = [("lmstudio", "google/gemma-4-e4b"), ("lmstudio", "qwen3.5-4b"),
               ("gemini", "gemini-3.5-flash-lite"), ("groq", "openai/gpt-oss-20b")]
# env CYBER_RAG_LLMS: offer only these, e.g. "groq:openai/gpt-oss-20b,gemini:gemini-3.5-flash-lite" (online hosting)
if os.environ.get("CYBER_RAG_LLMS"):
    LLM_CHOICES = [tuple(c.strip().split(":", 1)) for c in os.environ["CYBER_RAG_LLMS"].split(",") if c.strip()]
# env CYBER_RAG_DAILY_LIMIT: most questions per day for everyone together, so strangers cannot use up an API key.
# Left out = no limit (on your own PC).
DAILY_LIMIT = int(os.environ["CYBER_RAG_DAILY_LIMIT"]) if os.environ.get("CYBER_RAG_DAILY_LIMIT") else None
LLM_CONTEXT    = 8192         # context window LM Studio loads the model with
LLM_MAX_TOKENS = 1024         # longest answer
LLM_TOKEN_MARGIN = 1.2    # safety margin on the estimated prompt length (measured on this corpus)
LLM_TIMEOUT_S  = 180          # give up on an answer after this long
