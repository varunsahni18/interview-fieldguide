#!/usr/bin/env python3
"""Independently replay public examples for value-based C++ judge APIs.

Node/design APIs are covered by the dedicated C++ batch harnesses. This runner
extracts expectations from the original saved statements, not authored fixtures.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from cpp_test_support import HEADERS

spec = importlib.util.spec_from_file_location('official_python_adapters', ROOT / 'tests/test_official_examples.py')
adapters = importlib.util.module_from_spec(spec)
spec.loader.exec_module(adapters)

TYPES = {'integer[]': 'std::vector<int>', 'integer[][]': 'std::vector<std::vector<int>>', 'string': 'std::string', 'string[]': 'std::vector<std::string>', 'character[][]': 'std::vector<std::vector<char>>', 'list<list<string>>': 'std::vector<std::vector<std::string>>', 'double[]': 'std::vector<double>', 'list<string>': 'std::vector<std::string>', 'list<list<integer>>': 'std::vector<std::vector<int>>'}
SERIALIZER = r'''
void write_json(const std::string& value) {
    std::cout << '"';
    const char* digits = "0123456789abcdef";
    for (unsigned char character : value) {
        if (character == '"' || character == '\\') std::cout << '\\' << static_cast<char>(character);
        else if (character < 32) std::cout << "\\u00" << digits[character >> 4] << digits[character & 15];
        else std::cout << static_cast<char>(character);
    }
    std::cout << '"';
}
void write_json(char value) { write_json(std::string(1, value)); }
void write_json(bool value) { std::cout << (value ? "true" : "false"); }
template<class Number, typename std::enable_if<std::is_arithmetic<Number>::value, int>::type = 0>
void write_json(Number value) { std::cout << std::setprecision(17) << value; }
template<class Value> void write_json(const std::vector<Value>& values) {
    std::cout << '[';
    bool first = true;
    for (const auto& value : values) { if (!first) std::cout << ','; first = false; write_json(value); }
    std::cout << ']';
}
'''


def literal(value, character=False):
    if isinstance(value, list):
        return '{' + ','.join(literal(item, character) for item in value) + '}'
    if isinstance(value, str):
        return "'" + value.replace('\\', '\\\\').replace("'", "\\'") + "'" if character else json.dumps(value, ensure_ascii=True)
    if isinstance(value, bool):
        return 'true' if value else 'false'
    return str(value)


def equal(actual, expected):
    if isinstance(expected, float):
        return isinstance(actual, (int, float)) and math.isclose(actual, expected, rel_tol=1e-5, abs_tol=5e-6)
    if isinstance(expected, list):
        return isinstance(actual, list) and len(actual) == len(expected) and all(equal(a, b) for a, b in zip(actual, expected))
    return actual == expected


def verify(slug, values, actual, expected):
    if slug in {'remove-element', 'remove-duplicates-from-sorted-array', 'remove-duplicates-from-sorted-array-ii'}:
        length, prefix = actual
        assert length == expected
        source = values[0]
        wanted = [value for value in source if value != values[1]] if slug == 'remove-element' else list(dict.fromkeys(source)) if slug == 'remove-duplicates-from-sorted-array' else [value for index, value in enumerate(source) if index < 2 or value != source[index - 2]]
        assert sorted(prefix) == sorted(wanted) if slug == 'remove-element' else prefix == wanted
    elif slug == 'two-sum':
        assert len(actual) == 2 and actual[0] != actual[1] and all(0 <= index < len(values[0]) for index in actual)
        assert sum(values[0][index] for index in actual) == values[1]
    elif slug == 'find-peak-element':
        assert 0 <= actual < len(values[0])
        assert (actual == 0 or values[0][actual] > values[0][actual - 1]) and (actual + 1 == len(values[0]) or values[0][actual] > values[0][actual + 1])
    elif slug == 'longest-palindromic-substring':
        assert actual == actual[::-1] and actual in values[0] and len(actual) == len(expected)
    elif slug == 'course-schedule-ii' and expected:
        assert sorted(actual) == list(range(values[0]))
        position = {value: index for index, value in enumerate(actual)}
        assert all(position[prerequisite] < position[course] for course, prerequisite in values[1])
    elif slug == 'group-anagrams':
        assert sorted(sorted(group) for group in actual) == sorted(sorted(group) for group in expected)
    elif slug in adapters.UNORDERED_ROWS or slug in adapters.UNORDERED_STRINGS or slug == 'substring-with-concatenation-of-all-words':
        assert sorted(actual) == sorted(expected)
    else:
        assert equal(actual, expected), f'{actual!r} != {expected!r}'



def source_digest() -> str:
    digest = hashlib.sha256(Path(__file__).read_bytes())
    for problem in json.loads((ROOT / 'data/manifest.json').read_text()):
        slug = problem['slug']
        raw = json.loads((ROOT / f'data/raw/{slug}.json').read_text())
        meta = json.loads(raw['metaData'])
        if meta.get('systemdesign') or meta.get('manual') or any('Node' in parameter['type'] for parameter in meta.get('params', [])) or 'Node' in meta['return']['type']:
            continue
        digest.update((ROOT / f'solutions_cpp/{slug.replace("-", "_")}.cpp').read_bytes())
        digest.update(raw['content'].encode())
        digest.update(raw['exampleTestcases'].encode())
    return digest.hexdigest()


def run() -> dict:
    manifest = json.loads((ROOT / 'data/manifest.json').read_text())
    compiler = shutil.which('clang++') or shutil.which('g++')
    digest = hashlib.sha256(Path(__file__).read_bytes())
    problems = []
    expectations = []
    headers = {f'#include <{header}>' for header in HEADERS + ['iomanip', 'type_traits']}
    for problem in manifest:
        slug = problem['slug']
        raw = json.loads((ROOT / f'data/raw/{slug}.json').read_text())
        meta = json.loads(raw['metaData'])
        if meta.get('systemdesign') or meta.get('manual') or any('Node' in parameter['type'] for parameter in meta.get('params', [])) or 'Node' in meta['return']['type']:
            continue
        source = (ROOT / f'solutions_cpp/{slug.replace("-", "_")}.cpp').read_text()
        digest.update(source.encode())
        digest.update(raw['content'].encode())
        for line in source.splitlines():
            if re.match(r'\s*#\s*include\s', line):
                headers.add(line.strip())
        source = '\n'.join(line for line in source.splitlines() if not re.match(r'\s*#\s*include\s', line))
        inputs = raw['exampleTestcases'].splitlines()
        stride = len(meta['params'])
        cases = [inputs[index:index + stride] for index in range(0, len(inputs), stride)]
        outputs = adapters.extract_outputs(raw['content'])
        if len(cases) != len(outputs):
            raise ValueError(f'{slug}: public input/output count mismatch')
        body = []
        for lines, expected in zip(cases, outputs):
            values = [json.loads(line) for line in lines]
            declarations = []
            for index, (value, parameter) in enumerate(zip(values, meta['params'])):
                typename = TYPES.get(parameter['type'], 'auto')
                declarations.append(f'{typename} argument_{index} = {literal(value, parameter["type"] == "character[][]")};')
            call = 'Solution().' + meta['name'] + '(' + ','.join(f'argument_{index}' for index in range(len(values))) + ')'
            if meta['return']['type'] == 'void':
                operation = call + '; write_json(argument_' + str(meta.get('output', {}).get('paramindex', 0)) + ');'
            elif slug in {'remove-element', 'remove-duplicates-from-sorted-array', 'remove-duplicates-from-sorted-array-ii'}:
                operation = f'auto length = {call}; std::cout << "["; write_json(length); std::cout << ","; write_json(std::vector<int>(argument_0.begin(),argument_0.begin()+length)); std::cout << "]";'
            else:
                operation = 'write_json(' + call + ');'
            body.append('{\n' + '\n'.join(declarations) + '\n' + operation + '\nstd::cout << "\\n";\n}')
            expectations.append((slug, values, expected))
        name = 'official_problem_' + str(problem['order'])
        problems.append((name, f'namespace {name} {{\n{source}\nvoid run_examples() {{\n' + '\n'.join(body) + '\n}\n}\n'))
    checked = 0
    warnings = []
    with tempfile.TemporaryDirectory(prefix='fieldguide-cpp-official-') as directory:
        work = Path(directory)
        for start in range(0, len(problems), 10):
            group = problems[start:start + 10]
            program = '\n'.join(sorted(headers)) + '\n' + SERIALIZER + '\n' + '\n'.join(body for _, body in group) + '\nint main() {\n' + '\n'.join(name + '::run_examples();' for name, _ in group) + '\n}\n'
            path, binary = work / 'examples.cpp', work / 'examples'
            path.write_text(program)
            compiled = subprocess.run([compiler, '-std=c++17', '-O1', '-Wall', '-Wextra', '-pedantic', str(path), '-o', str(binary)], capture_output=True, text=True, timeout=180)
            if compiled.returncode:
                saved = Path(tempfile.mkdtemp(prefix='cpp-official-failure-')) / 'examples.cpp'
                shutil.copyfile(path, saved)
                raise RuntimeError(f'Official C++ compilation failed: {saved}\n{compiled.stderr}')
            if compiled.stderr.strip():
                warnings.append(compiled.stderr.strip())
            result = subprocess.run([str(binary)], capture_output=True, text=True, timeout=120)
            if result.returncode:
                raise RuntimeError(result.stderr)
            for line in result.stdout.splitlines():
                slug, values, expected = expectations[checked]
                try:
                    verify(slug, values, json.loads(line), expected)
                except Exception as error:
                    raise AssertionError(f'Official C++ example failed for {slug}: {error}') from error
                checked += 1
            print(f'Official C++ examples checked: {checked}', flush=True)
    if checked != len(expectations):
        raise ValueError('Not all generated official examples produced output')
    report = {'passed': True, 'problemCount': len(problems), 'exampleCount': checked, 'sourceDigest': source_digest(), 'compiler': compiler, 'warnings': warnings, 'scope': 'Public value-based API examples. Node/design APIs are checked by the dedicated batch harnesses.'}
    (ROOT / 'tests/cpp_official_report.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({key: value for key, value in report.items() if key != 'warnings'}, indent=2))
    return report


if __name__ == '__main__':
    run()
