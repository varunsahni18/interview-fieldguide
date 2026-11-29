#!/usr/bin/env python3
"""Format original and variation C++ code consistently without changing algorithms."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def format_batch(batch: int) -> None:
    formatter = shutil.which('clang-format') or '/Library/Developer/CommandLineTools/usr/bin/clang-format'
    if not Path(formatter).is_file():
        raise RuntimeError('clang-format is not installed; format code manually or install LLVM tooling')
    manifest = json.loads((ROOT / f'data/batch_{batch}.json').read_text())
    for problem in manifest:
        slug = problem['slug']
        path = ROOT / f'solutions_cpp/{slug.replace("-", "_")}.cpp'
        if path.exists():
            subprocess.run([formatter, '-i', f'--style=file:{ROOT / ".clang-format"}', str(path)], check=True)
        guide_path = ROOT / f'data/guides/{slug}.json'
        guide = json.loads(guide_path.read_text())
        changed = False
        for variation in guide['variations']:
            if variation.get('codeCpp'):
                formatted = subprocess.run([formatter, f'--style=file:{ROOT / ".clang-format"}', '--assume-filename=variation.cpp'], input=variation['codeCpp'], capture_output=True, text=True, check=True).stdout
                if formatted != variation['codeCpp']:
                    variation['codeCpp'] = formatted
                    changed = True
        if changed:
            guide_path.write_text(json.dumps(guide, ensure_ascii=False, indent=2) + '\n')
    print(f'Formatted C++ originals and variation snippets in batch {batch}.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('batch', type=int, choices=(1, 2, 3))
    format_batch(parser.parse_args().batch)
