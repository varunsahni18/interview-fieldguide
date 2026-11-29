"""Identify the exact local content and interfaces covered by a validation report."""
from __future__ import annotations

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def content_fingerprint() -> str:
    digest = hashlib.sha256()
    paths = []
    for directory in ('solutions', 'solutions_cpp', 'tests', 'web', 'assets', 'scripts'):
        paths.extend(path for path in (ROOT / directory).rglob('*') if path.is_file() and '__pycache__' not in path.parts and path.suffix != '.pyc')
    for directory in ('data/raw', 'data/guides'):
        paths.extend((ROOT / directory).glob('*.json'))
    paths.extend(ROOT / path for path in ('data/manifest.json', 'data/source.json', 'data/image-map.json'))
    for path in sorted(paths):
        digest.update(str(path.relative_to(ROOT)).encode())
        digest.update(b'\0')
        digest.update(path.read_bytes())
        digest.update(b'\0')
    return digest.hexdigest()
