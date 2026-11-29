"""Compile and exercise every C++ original and solved extension in a study-plan batch."""
from __future__ import annotations

import hashlib
import concurrent.futures
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
HEADERS = ['algorithm', 'array', 'cassert', 'cctype', 'climits', 'cmath', 'cstdint', 'cstdlib', 'deque', 'functional', 'iostream', 'iterator', 'limits', 'list', 'map', 'memory', 'numeric', 'optional', 'queue', 'random', 'set', 'sstream', 'stack', 'stdexcept', 'string', 'string_view', 'tuple', 'unordered_map', 'unordered_set', 'utility', 'vector']


def batch_digest(batch: int) -> str:
    manifest = json.loads((ROOT / f'data/batch_{batch}.json').read_text())
    digest = hashlib.sha256()
    digest.update(Path(__file__).read_bytes())
    for problem in manifest:
        slug = problem['slug']
        digest.update(slug.encode())
        digest.update((ROOT / f'solutions_cpp/{slug.replace("-", "_")}.cpp').read_bytes())
        guide = json.loads((ROOT / f'data/guides/{slug}.json').read_text())
        for variation in guide['variations']:
            digest.update(variation['codeCpp'].encode())
    digest.update((ROOT / f'tests/cpp_batch_{batch}_cases.json').read_bytes())
    return digest.hexdigest()


def run_batch(batch: int, *, sanitizers: bool = False) -> dict:
    if batch not in (1, 2, 3):
        raise ValueError('Expected batch number 1, 2, or 3')
    manifest = json.loads((ROOT / f'data/batch_{batch}.json').read_text())
    cases = json.loads((ROOT / f'tests/cpp_batch_{batch}_cases.json').read_text())
    if set(cases) != {problem['slug'] for problem in manifest}:
        raise ValueError(f'Batch {batch}: tests do not cover all 50 problems')
    compiler = shutil.which('clang++') or shutil.which('g++')
    if not compiler:
        raise RuntimeError('C++17 compiler not available (clang++ or g++ required)')
    original_scenarios = variation_scenarios = standalone_units = 0
    start = time.monotonic()
    warnings = []
    with tempfile.TemporaryDirectory(prefix=f'fieldguide-cpp-{batch}-') as directory:
        work = Path(directory)
        for group_index in range(0, len(manifest), 10):
            headers = {f'#include <{header}>' for header in HEADERS}
            bodies = []
            names = []
            standalone_sources = []
            def hoist(source: str) -> str:
                for line in source.splitlines():
                    if re.match(r'\s*#\s*include\s', line):
                        headers.add(line.strip())
                return '\n'.join(line for line in source.splitlines() if not re.match(r'\s*#\s*include\s', line))
            for problem in manifest[group_index:group_index + 10]:
                slug = problem['slug']
                name = 'problem_' + str(problem['order'])
                names.append(name)
                checks = cases[slug]
                if len(checks['original']) < 3 or len(checks['variations']) != 2:
                    raise ValueError(f'{slug}: expected at least three originals and exactly two variation checks')
                if not all(isinstance(check, str) and 'assert' in check for check in checks['original'] + checks['variations']):
                    raise ValueError(f'{slug}: a scenario has no assertion')
                original_scenarios += len(checks['original'])
                variation_scenarios += len(checks['variations'])
                guide = json.loads((ROOT / f'data/guides/{slug}.json').read_text())
                original = (ROOT / f'solutions_cpp/{slug.replace("-", "_")}.cpp').read_text()
                snippets = [variation['codeCpp'] for variation in guide['variations']]
                prefix = original
                standalone_sources.append((name + '_original', prefix))
                for snippet_index, snippet in enumerate(snippets):
                    prefix += '\n\n' + snippet
                    standalone_sources.append((name + '_variation_' + str(snippet_index + 1), prefix))
                source = '\n\n'.join(hoist(part) for part in [original, *snippets, checks.get('helpers', '')])
                assertions = '\n'.join('{\n' + check + '\n}' for check in checks['original'] + checks['variations'])
                bodies.append(f'namespace {name} {{\n{source}\nvoid run_tests() {{\n{assertions}\n}}\n}}\n')
            def check_standalone(unit: tuple[str, str]) -> str:
                unit_name, source = unit
                unit_path = work / (unit_name + '.cpp')
                unit_path.write_text(source)
                result = subprocess.run([compiler, '-std=c++17', '-Wall', '-Wextra', '-pedantic', '-fsyntax-only', str(unit_path)], capture_output=True, text=True, timeout=120)
                if result.returncode:
                    preserved = Path(tempfile.mkdtemp(prefix='fieldguide-cpp-standalone-failure-')) / unit_path.name
                    shutil.copyfile(unit_path, preserved)
                    raise RuntimeError(f'Standalone copy does not compile: {preserved}\n{result.stderr}')
                return result.stderr.strip()
            with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
                for diagnostic in executor.map(check_standalone, standalone_sources):
                    if diagnostic:
                        warnings.append(diagnostic)
            standalone_units += len(standalone_sources)
            translation = '\n'.join(sorted(headers)) + '\n\n' + '\n'.join(bodies) + '\nint main() {\n' + '\n'.join(f'  {name}::run_tests();' for name in names) + '\n}\n'
            source_path = work / f'group_{group_index // 10}.cpp'
            binary_path = work / f'group_{group_index // 10}'
            source_path.write_text(translation)
            flags = ['-std=c++17', '-O1', '-Wall', '-Wextra', '-pedantic']
            if sanitizers:
                flags += ['-g', '-fsanitize=address,undefined', '-fno-omit-frame-pointer']
            compile_result = subprocess.run([compiler, *flags, str(source_path), '-o', str(binary_path)], capture_output=True, text=True, timeout=180)
            if compile_result.returncode:
                preserved = Path(tempfile.mkdtemp(prefix='fieldguide-cpp-failure-')) / source_path.name
                shutil.copyfile(source_path, preserved)
                raise RuntimeError(f'Batch {batch} group {group_index // 10} compilation failed; source retained at {preserved}\n{compile_result.stderr}')
            if compile_result.stderr.strip():
                warnings.append(compile_result.stderr.strip())
            run_result = subprocess.run([str(binary_path)], capture_output=True, text=True, timeout=120)
            if run_result.returncode:
                preserved = Path(tempfile.mkdtemp(prefix='fieldguide-cpp-failure-')) / source_path.name
                shutil.copyfile(source_path, preserved)
                raise RuntimeError(f'Batch {batch} group {group_index // 10} failed; source retained at {preserved}\n{run_result.stderr}')
            print(f'C++ batch {batch}: {min(group_index + 10, 50)}/50 originals and their variations compiled and passed', flush=True)
    report = {'passed': True, 'problemCount': len(manifest), 'originalScenarios': original_scenarios, 'variationScenarios': variation_scenarios, 'standaloneUnits': standalone_units, 'compiler': compiler, 'standard': 'C++17', 'sanitizers': sanitizers, 'warnings': warnings, 'elapsedSeconds': round(time.monotonic() - start, 2), 'sourceDigest': batch_digest(batch)}
    (ROOT / f'tests/cpp_batch_{batch}_report.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({key: value for key, value in report.items() if key != 'warnings'}, indent=2), flush=True)
    return report
