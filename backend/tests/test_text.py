"""Prompts, the BM25 tokenizer and the citation check. No models needed."""
import ast
import json
import re
import unittest

from backend import config as cfg, prompts
from backend.rag import HYPHENS, REFUSAL, check_citations, cited_numbers, security_split


def notebook_constants(names):
    """Constants of notebook 02, read from its source text. The notebook is never run."""
    nb = json.loads((cfg.PROJECT_DIR / "notebooks" / "02_evaluation.ipynb").read_text(encoding="utf-8"))
    found = {}
    for cell in nb["cells"]:
        source = "".join(cell["source"])
        if cell["cell_type"] == "code" and any(n in source for n in names):
            for node in ast.parse(source).body:
                name = getattr(node.targets[0], "id", None) if isinstance(node, ast.Assign) else None
                if name in names:
                    found[name] = ast.literal_eval(node.value)
    return found


class PromptTests(unittest.TestCase):
    def test_identical_to_notebook(self):
        names = ["SYSTEM_PROMPT", "USER_TEMPLATE", "PASSAGE_TEMPLATE", "BASELINE_PROMPT", "REFUSAL"]
        reference = notebook_constants(names)
        self.assertEqual(sorted(reference), sorted(names))
        for name in names:
            self.assertEqual(getattr(prompts, name), reference[name], name)


class TokenizerTests(unittest.TestCase):
    def test_the_28_notebook_cases(self):
        cases = notebook_constants(["TOKENIZER_TESTS"])["TOKENIZER_TESTS"]
        self.assertEqual(len(cases), 28)
        for text, expected in cases.items():
            self.assertEqual(security_split(text), expected, text)


    def test_same_hyphens_as_notebook(self):
        """An en dash marks a range and must not join two identifiers."""
        self.assertEqual(security_split("SP 800-53\u2013800-171"), ["sp800-53", "sp800-171"])
        source = (cfg.PROJECT_DIR / "notebooks" / "02_evaluation.ipynb").read_text(encoding="utf-8")
        cell = next("".join(c["source"]) for c in json.loads(source)["cells"] if "HYPHENS  =" in "".join(c["source"]))
        characters = re.search(r'for c in "(.+?)"', cell).group(1)
        self.assertEqual(set(HYPHENS), {ord(c) for c in characters})


class CitationTests(unittest.TestCase):
    def test_reads_every_citation_style(self):
        self.assertEqual(cited_numbers("a [1] b [2][4] c [2, 5] d [1-3] e [4\u20135]"), [1, 2, 4, 2, 5, 1, 2, 3, 4, 5])

    def test_valid_and_invalid_numbers(self):
        c = check_citations("Salt it [2]. Hash it [7] [0].", 5)
        self.assertEqual((c["citations"], c["invalid_citations"], c["unsupported"]), ([2], [0, 7], False))

    def test_no_valid_citation_is_unsupported(self):
        self.assertTrue(check_citations("Use bcrypt.", 5)["unsupported"])
        self.assertTrue(check_citations("Use bcrypt [9].", 5)["unsupported"])

    def test_exact_refusal(self):
        c = check_citations(REFUSAL.upper().replace(" ENOUGH", "\nENOUGH") + " They cover X [1].", 5)
        self.assertTrue(c["refused"] and c["refused_loose"] and not c["unsupported"])

    def test_reworded_refusal(self):
        c = check_citations("The passages do not contain sufficient information about this.", 5)
        self.assertTrue(c["refused_loose"] and not c["refused"] and not c["unsupported"])

    def test_huge_range_is_harmless(self):
        self.assertEqual(check_citations("[1-99999999999]", 5)["invalid_citations"], [99999999999])


if __name__ == "__main__":
    unittest.main()
