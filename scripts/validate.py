#!/usr/bin/env python3
"""Check all content contracts, compile the code, and run the complete unittest suite."""
from __future__ import annotations

import ast
import datetime as dt
import io
import importlib.util
import json
from pathlib import Path
import re
import sys
import subprocess
from cpp_test_support import batch_digest, run_batch
from content_fingerprint import content_fingerprint
import unittest

ROOT = Path(__file__).resolve().parents[1]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def check_guide(slug: str, guide: dict, source_code: str, raw: dict) -> None:
    require(guide['slug'] == slug, f'{slug}: slug mismatch')
    def check_explanation(item: dict, label: str) -> None:
        require(isinstance(item.get('codeExplanation'), list) and len(item['codeExplanation']) >= 3 and all(isinstance(step, str) and len(step.strip()) >= 20 for step in item['codeExplanation']), f'{label}: code explanation incomplete')
        trace = item.get('trace')
        require(isinstance(trace, dict) and isinstance(trace.get('input'), str) and bool(trace['input'].strip()) and isinstance(trace.get('output'), str) and bool(trace['output'].strip()), f'{label}: trace input/output missing')
        require(isinstance(trace.get('columns'), list) and 2 <= len(trace['columns']) <= 5, f'{label}: invalid trace columns')
        require(isinstance(trace.get('rows'), list) and len(trace['rows']) >= 3, f'{label}: trace must show at least three useful steps')
        require(all(isinstance(row, list) and len(row) == len(trace['columns']) and all(isinstance(cell, str) and bool(cell.strip()) for cell in row) for row in trace['rows']), f'{label}: invalid trace row')
    check_explanation(guide, slug)

    for field in ('summary', 'pattern', 'correctness', 'testNotes'):
        require(isinstance(guide[field], str) and len(guide[field].strip()) > (0 if field == 'pattern' else 10), f'{slug}: empty {field}')
    for field in ('intuition', 'walkthrough', 'pitfalls'):
        require(isinstance(guide[field], list) and len(guide[field]) >= 2 and all(isinstance(item, str) and len(item) > 15 for item in guide[field]), f'{slug}: incomplete {field}')
    require(len(guide['approaches']) >= 2, f'{slug}: missing alternative approach')
    for approach in guide['approaches']:
        require(all(isinstance(approach[field], str) and approach[field].strip() for field in ('name', 'description', 'time', 'space')), f'{slug}: invalid approach')
    require(all(isinstance(guide['complexity'][field], str) and guide['complexity'][field].strip() for field in ('time', 'space', 'notes')), f'{slug}: incomplete complexity')
    require(len(guide['variations']) == 2, f'{slug}: expected two solved variations')
    for index, variation in enumerate(guide['variations']):
        check_explanation(variation, f'{slug} variation {index + 1}')
        require(isinstance(variation.get('walkthrough'), list) and len(variation['walkthrough']) >= 3, f'{slug}: variation walkthrough incomplete')
        require(all(isinstance(variation[field], str) and variation[field].strip() for field in ('name', 'description', 'intuition', 'time', 'space', 'code', 'example')), f'{slug}: variation {index+1} incomplete')
        tree = ast.parse(variation['code'], filename=f'{slug}:variation{index + 1}')
        require(any(isinstance(node, (ast.FunctionDef, ast.ClassDef)) for node in ast.walk(tree)), f'{slug}: variation lacks implementation')
        require(not any(isinstance(node, ast.Pass) for node in ast.walk(tree)), f'{slug}: pass stub in variation')
    tree = ast.parse(source_code, filename=slug)
    require(not any(isinstance(node, ast.Pass) for node in ast.walk(tree)), f'{slug}: pass stub')
    metadata = json.loads(raw['metaData'])
    classes = {node.name: node for node in tree.body if isinstance(node, ast.ClassDef)}
    if metadata.get('systemdesign'):
        cls = classes.get(metadata['classname'])
        require(cls is not None, f'{slug}: missing judge design class {metadata["classname"]}')
        methods = {node.name for node in cls.body if isinstance(node, ast.FunctionDef)}
        for method in metadata['methods']:
            require(method['name'] in methods, f'{slug}: missing judge method {method["name"]}')
    else:
        cls = classes.get('Solution')
        require(cls is not None, f'{slug}: missing Solution class')
        methods = {node.name: node for node in cls.body if isinstance(node, ast.FunctionDef)}
        require(metadata['name'] in methods, f'{slug}: judge method name mismatch ({metadata["name"]})')
    require(not re.search(r'\b(?:TODO|FIXME|TBD|NotImplementedError)\b', source_code), f'{slug}: unfinished implementation')


def scenario_counts(manifest: list[dict]) -> tuple[int, int]:
    first = json.loads((ROOT / 'tests/batch_1_checks.json').read_text())
    second = json.loads((ROOT / 'tests/batch_2_cases.json').read_text())
    third_tree = ast.parse((ROOT / 'tests/test_batch_3.py').read_text())
    assignment = next(node for node in third_tree.body if isinstance(node, ast.Assign) and any(isinstance(target, ast.Name) and target.id == 'CASES' for target in node.targets))
    third = ast.literal_eval(assignment.value)
    require(set(first) == {item['slug'] for item in manifest[:50]}, 'Batch 1 test coverage incomplete')
    require(set(second) == {item['slug'] for item in manifest[50:100]}, 'Batch 2 test coverage incomplete')
    require(set(third) == {item['slug'] for item in manifest[100:]}, 'Batch 3 test coverage incomplete')
    def assertions(code: str) -> int:
        return sum(isinstance(node, ast.Assert) for node in ast.walk(ast.parse(code)))
    original = variations = 0
    for slug, checks in first.items():
        count = assertions(checks['original'])
        require(count >= 3, f'{slug}: expected >=3 original assertions')
        require(len(checks['variations']) == 2, f'{slug}: variation tests missing')
        original += count
        for check in checks['variations']:
            require(assertions(check) >= 1, f'{slug}: untested variation')
            variations += assertions(check)
    for slug, checks in second.items():
        require(len(checks) >= 5, f'{slug}: expected >=3 original + 2 variation scenarios')
        original += len(checks) - 2
        variations += 2
    for slug, checks in third.items():
        require(len(checks['main']) >= 3 and len(checks['variations']) == 2, f'{slug}: missing scenarios')
        original += len(checks['main'])
        variations += len(checks['variations'])
    return original, variations


class CountingResult(unittest.TextTestResult):
    """Count parameterized subtests as well as ordinary unittest methods."""
    subtests = 0
    public_examples = 0
    def stopTest(self, test):
        self.public_examples += getattr(test, "examples_run", 0)
        super().stopTest(test)

    def addSubTest(self, test, subtest, err):
        self.subtests += 1
        super().addSubTest(test, subtest, err)


def main() -> None:
    syntax_check = subprocess.run(['node', '--check', str(ROOT / 'web/app.js')], capture_output=True, text=True)
    require(syntax_check.returncode == 0, syntax_check.stderr or 'JavaScript syntax check failed')
    manifest = json.loads((ROOT / 'data/manifest.json').read_text())
    require(len(manifest) == len({item['slug'] for item in manifest}) == 150, 'Expected exactly 150 unique problems')
    require([item['order'] for item in manifest] == list(range(1, 151)), 'Study order is not contiguous')
    for item in manifest:
        slug = item['slug']
        raw = json.loads((ROOT / f'data/raw/{slug}.json').read_text())
        require(bool(raw['content']) and bool(raw['exampleTestcases']), f'{slug}: missing official content')
        require(raw['titleSlug'] == slug and int(raw['questionFrontendId']) == item['id'], f'{slug}: source identity mismatch')
        code = (ROOT / f'solutions/{slug.replace("-", "_")}.py').read_text()
        guide = json.loads((ROOT / f'data/guides/{slug}.json').read_text())
        check_guide(slug, guide, code, raw)
    original_scenarios, variant_scenarios = scenario_counts(manifest)
    cpp_reports = []
    for batch in (1, 2, 3):
        for item in manifest[(batch - 1) * 50:batch * 50]:
            slug = item['slug']
            cpp_path = ROOT / f'solutions_cpp/{slug.replace("-", "_")}.cpp'
            require(cpp_path.is_file() and cpp_path.stat().st_size > 60, f'{slug}: C++ implementation missing')
            cpp_code = cpp_path.read_text()
            require(not re.search(r'\b(?:TODO|FIXME|TBD|bits/stdc)\b', cpp_code), f'{slug}: invalid C++ implementation')
            guide = json.loads((ROOT / f'data/guides/{slug}.json').read_text())
            require(all(guide.get('complexityCpp', {}).get(key) for key in ('time', 'space', 'notes')), f'{slug}: C++ complexity missing')
            for variation in guide['variations']:
                require(bool(variation.get('codeCpp', '').strip()), f'{slug}: C++ variation missing')
                require(all(variation.get('complexityCpp', {}).get(key) for key in ('time', 'space', 'notes')), f'{slug}: C++ variation complexity missing')
        report_path = ROOT / f'tests/cpp_batch_{batch}_report.json'
        cpp_report = json.loads(report_path.read_text()) if report_path.exists() else {}
        if not cpp_report.get('passed') or cpp_report.get('sourceDigest') != batch_digest(batch):
            cpp_report = run_batch(batch)
        require(cpp_report['problemCount'] == 50 and cpp_report['originalScenarios'] >= 150 and cpp_report['variationScenarios'] >= 100 and cpp_report.get('standaloneUnits', 0) >= 150, f'C++ batch {batch}: coverage incomplete')
        cpp_reports.append(cpp_report)
    official_spec = importlib.util.spec_from_file_location('cpp_official_validation', ROOT / 'tests/cpp_official_examples.py')
    official_runner = importlib.util.module_from_spec(official_spec)
    official_spec.loader.exec_module(official_runner)
    official_path = ROOT / 'tests/cpp_official_report.json'
    official_cpp = json.loads(official_path.read_text()) if official_path.exists() else {}
    if not official_cpp.get('passed') or official_cpp.get('sourceDigest') != official_runner.source_digest():
        official_cpp = official_runner.run()
    require(official_cpp['exampleCount'] >= 250, 'Independent C++ public-example coverage incomplete')
    image_map = json.loads((ROOT / 'data/image-map.json').read_text())
    require(len(image_map) == 90 and all((ROOT / path).is_file() and (ROOT / path).stat().st_size for path in image_map.values()), 'Statement diagrams missing')
    suite = unittest.defaultTestLoader.discover(str(ROOT / 'tests'), pattern='test_*.py')
    runner = unittest.TextTestRunner(stream=sys.stdout, verbosity=1, resultclass=CountingResult)
    result = runner.run(suite)
    passed = result.wasSuccessful()
    report = {
        'sourceDigest': content_fingerprint(),
        'passed': passed, 'checkedAt': dt.datetime.now(dt.timezone.utc).isoformat(),
        'problems': 150, 'solvedVariations': 300, 'languages': ['C++17', 'Python 3.10+'],
        'cppOriginalScenarios': sum(report['originalScenarios'] for report in cpp_reports),
        'cppVariationScenarios': sum(report['variationScenarios'] for report in cpp_reports),
        'cppCompiledProblems': sum(report['problemCount'] for report in cpp_reports),
        'cppOfficialExampleScenarios': official_cpp['exampleCount'], 'cppOfficialProblemCount': official_cpp['problemCount'],
        'originalCodeExplanations': 150, 'variationCodeExplanations': 300, 'executionTraces': 450, 'statementDiagrams': len(image_map),
        'originalScenarios': original_scenarios, 'variationScenarios': variant_scenarios,
        'unittestMethods': result.testsRun, 'subtests': result.subtests, 'publicExampleScenarios': result.public_examples,
        'failures': len(result.failures), 'errors': len(result.errors), 'skipped': len(result.skipped),
        'label': f'All 150 original implementations and 300 solved variations passed local checks in C++17 and Python. C++: {sum(report["originalScenarios"] for report in cpp_reports)} original scenarios and {sum(report["variationScenarios"] for report in cpp_reports)} variation checks. Python: {original_scenarios} original scenarios, {variant_scenarios} variation checks, and {result.public_examples} official examples, plus differential checks.',
        'scope': 'Local tests only; no LeetCode hidden judge submissions were performed.',
    }
    if not passed:
        report['label'] = 'Local validation failed. See test output.'
    (ROOT / 'data/validation.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if passed else 1)


if __name__ == '__main__':
    main()
