"""CyberRAG web service (FastAPI). Start it from the project folder with:

    python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
"""
import datetime
import logging
import mimetypes
import threading
from contextlib import asynccontextmanager
from typing import Annotated, Literal

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field, StringConstraints

from . import config as cfg
from .rag import BadRequest, LLMUnavailable, RagPipeline

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
for noisy in ("httpx", "httpx2"):
    logging.getLogger(noisy).setLevel(logging.WARNING)
log = logging.getLogger("cyberrag")
mimetypes.add_type("text/javascript", ".js")     # some Windows PCs say text/plain, and browsers then refuse the script


class AskRequest(BaseModel):
    """The question and its settings. Only `question` is required. A filter left out means "no filter"."""
    model_config = ConfigDict(extra="forbid")                    # a misspelled setting is an error, not ignored

    question: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1,
                                               max_length=cfg.QUESTION_MAX_CHARS)]
    k: int = Field(cfg.K_DEFAULT, ge=1, le=cfg.K_LIMIT, description="Passages given to the LLM")
    index_type: Literal[cfg.INDEX_TYPES] = cfg.DEFAULT_INDEX
    nprobe: int | None = Field(None, ge=1, description="Clusters searched (ivf and ivfpq)")
    efSearch: int | None = Field(None, ge=1, le=cfg.EF_SEARCH_LIMIT, description="Search width (hnsw)")
    sources: list[str] | None = Field(None, description="NIST, OWASP, MITRE")
    doc_id: str | None = None
    attack_types: list[str] | None = Field(None, description="ATT&CK object types; MITRE passages only")
    tactics: list[str] | None = Field(None, description="ATT&CK tactics; MITRE passages only")
    use_hybrid: bool = True
    use_rerank: bool = True
    llm: str | None = Field(None, description="Model id from GET /config; left out = the default model")
    index_check: bool = Field(False, description="Also compare the chosen index with exact search")


class WebPage(StaticFiles):
    """The browser asks again for index.html each time, so a new build shows at once."""
    def file_response(self, *args, **kwargs):
        reply = super().file_response(*args, **kwargs)
        if reply.headers.get("content-type", "").startswith("text/html"):
            reply.headers["Cache-Control"] = "no-cache"
        return reply


class DailyLimit:
    """Counts questions per day for everyone together (config.DAILY_LIMIT)."""
    def __init__(self, limit):
        self.limit, self.day, self.count, self.lock = limit, None, 0, threading.Lock()

    def take(self):
        """True if one more question is allowed today (and counts it)."""
        if self.limit is None:
            return True
        with self.lock:
            today = datetime.date.today()
            if today != self.day:
                self.day, self.count = today, 0
            if self.count >= self.limit:
                return False
            self.count += 1
            return True

    def give_back(self):
        """A question that failed does not count."""
        if self.limit is not None:
            with self.lock:
                self.count = max(0, self.count - 1)


def error(status, code, message):
    return JSONResponse({"error": {"code": code, "message": message}}, status_code=status)


def create_app(pipeline=None):
    """The web app. Tests pass their own pipeline; otherwise it is loaded once at startup."""

    @asynccontextmanager
    async def lifespan(app):
        app.state.rag = rag = pipeline or RagPipeline()
        log.info("Ready: set %s, %s passages, device %s, LLM %s", rag.store.tag, len(rag.store.parents),
                 rag.retriever.device, rag.llm.id)
        try:
            if not rag.llm.check():
                log.info("LM Studio will load the model with the first question, which takes longer")
        except LLMUnavailable as e:                              # the app starts anyway; /ask explains it too
            log.warning("The LLM is not available yet: %s", e)
        yield

    app = FastAPI(title="CyberRAG", lifespan=lifespan)
    daily = DailyLimit(cfg.DAILY_LIMIT)

    @app.exception_handler(BadRequest)
    async def bad_request(_: Request, e: BadRequest):
        return error(422, "bad_request", str(e))

    @app.exception_handler(RequestValidationError)
    async def invalid(_: Request, e: RequestValidationError):
        problems = [f"{'.'.join(str(p) for p in x['loc'] if p != 'body') or 'request'}: {x['msg']}" for x in e.errors()]
        return error(422, "bad_request", "; ".join(problems))

    @app.exception_handler(LLMUnavailable)
    async def llm_unavailable(_: Request, e: LLMUnavailable):
        return error(503, e.code, str(e))

    @app.exception_handler(Exception)
    async def unexpected(_: Request, e: Exception):              # details go to the log only
        return error(500, "internal_error", "Something went wrong in the backend. See its log for details.")

    # Plain `def`: FastAPI runs these in worker threads, so a slow answer does not block /health
    @app.post("/ask")
    def ask(body: AskRequest, request: Request):
        if not daily.take():
            return error(429, "daily_limit", f"This online demo answers at most {cfg.DAILY_LIMIT} questions a day, "
                                             "and today's are used up. Please try again tomorrow.")
        try:
            return request.app.state.rag.ask(**body.model_dump())
        except Exception:
            daily.give_back()
            raise

    @app.get("/config")
    def get_config(request: Request):
        rag, store = request.app.state.rag, request.app.state.rag.store
        indexes = [{"type": "flat", "param": None, "default": None, "max": None}]
        for kind, choice in store.index_choice.items():
            indexes.append({"type": kind, "param": choice.param, "default": choice.default,
                            "max": store.indexes[kind].nlist if choice.param == "nprobe" else cfg.EF_SEARCH_LIMIT})
        return {"embedding_set": store.tag, "embedding_model": store.model_name, "reranker": cfg.RERANK_MODEL,
                "indexes": indexes,
                "llms": [{"id": i, "provider": c.provider, "model": c.model, "local": c.local,
                          "default": c is rag.llm} for i, c in rag.models().items()],
                "filters": {"sources": store.sources, "documents": store.documents,
                            "attack_types": store.attack_types, "tactics": store.tactics},
                "limits": {"k_max": cfg.K_LIMIT, "question_max_chars": cfg.QUESTION_MAX_CHARS},
                "defaults": {name: f.default for name, f in AskRequest.model_fields.items() if name != "question"},
                "cache_available": rag.cache.enabled}

    @app.get("/parent/{parent_id}")
    def get_parent(parent_id: str, request: Request):
        parent = request.app.state.rag.store.parent(parent_id)
        return parent or error(404, "not_found", f"There is no passage with the id '{parent_id}'.")

    @app.get("/health")
    def health(request: Request):
        rag = request.app.state.rag
        llms = []
        for llm_id, client in rag.models().items():              # ready but not loaded: the first question loads it
            try:
                state = {"ready": True, "loaded": client.check(), "problem": None}
            except LLMUnavailable as e:
                state = {"ready": False, "loaded": False, "problem": str(e)}
            llms.append({"id": llm_id, **state})
        return {"status": "ok" if llms[0]["ready"] else "llm_unavailable", "device": rag.retriever.device,
                "embedding_set": rag.store.tag, "children": rag.store.n_children, "parents": len(rag.store.parents),
                "indexes": list(rag.store.indexes), "bm25": True, "llms": llms}

    # The built React app. It comes last, so the endpoints above win.
    if (cfg.WEB_DIR / "index.html").exists():
        app.mount("/", WebPage(directory=cfg.WEB_DIR, html=True), name="web")
    else:
        @app.get("/", include_in_schema=False)
        def no_page():
            return error(404, "no_web_page", "The web page is not built yet. "
                         "See 'Change the web page' in README.md.")

    return app


app = create_app()
