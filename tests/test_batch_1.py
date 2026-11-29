"""Executable examples and boundary checks for problems 001–050 and variants."""
from __future__ import annotations
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CASES = json.loads((ROOT / 'tests/batch_1_checks.json').read_text())

class BatchOneTests(unittest.TestCase):
    """Each problem and extension is independently exercised."""


def make_test(slug: str, variation_index: int | None):
    def test(self: unittest.TestCase) -> None:
        path = ROOT / 'solutions' / f"{slug.replace('-', '_')}.py"
        namespace = {'__name__': f"fieldguide_{slug.replace('-', '_')}"}
        exec(compile(path.read_text(), str(path), 'exec'), namespace)
        if variation_index is None:
            checks = CASES[slug]['original']
        else:
            guide = json.loads((ROOT / 'data/guides' / f'{slug}.json').read_text())
            snippet = guide['variations'][variation_index]['code']
            exec(compile(snippet, f'{slug}:variation{variation_index+1}', 'exec'), namespace)
            checks = CASES[slug]['variations'][variation_index]
        exec(compile(checks, f'{slug}:checks', 'exec'), namespace)
    return test

for problem_slug in CASES:
    for extension in (None, 0, 1):
        suffix = 'original' if extension is None else f'variation_{extension + 1}'
        setattr(BatchOneTests, f"test_{problem_slug.replace('-', '_')}_{suffix}",
                make_test(problem_slug, extension))

if __name__ == '__main__':
    unittest.main()
