"""Shared by the tests: one loaded pipeline and a stand-in for the LLM."""
import functools
import json

from backend import config as cfg
from backend.rag import LLMClient, RagPipeline

EVAL = cfg.PROJECT_DIR / "eval"


class FakeLLM(LLMClient):
    """Returns a fixed answer and remembers what it was asked. Nothing is sent anywhere."""
    def __init__(self, answer="Use a pepper [1].", cut_off=False):
        super().__init__("lmstudio")
        self.answer, self.cut_off, self.calls = answer, cut_off, []

    def check(self):
        return True

    def generate(self, prompt, system):
        self.calls.append((system, prompt))
        return self.answer, self.cut_off


@functools.lru_cache(maxsize=1)
def pipeline():
    """The real files and models, loaded once for all tests."""
    return RagPipeline(llm=FakeLLM())


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
