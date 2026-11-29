#!/usr/bin/env python3
"""Save public statement illustrations locally. Existing successful downloads are reused."""
from __future__ import annotations

import concurrent.futures
import hashlib
import json
import re
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def fetch(url: str) -> tuple[str, str]:
    suffix = Path(url.split('?')[0]).suffix or '.png'
    relative = Path('assets/diagrams') / (hashlib.sha256(url.encode()).hexdigest()[:16] + suffix)
    target = ROOT / relative
    if not target.exists() or not target.stat().st_size:
        subprocess.run(['curl', '-fsSL', '--retry', '4', '--retry-all-errors', '--connect-timeout', '20', '--max-time', '90', url, '-o', str(target)], check=True)
    return url, str(relative)


def main() -> None:
    urls = sorted({url for path in (ROOT / 'data/raw').glob('*.json') if path.name != 'study-plan.json' for url in re.findall(r'''<img[^>]+src=["']([^"']+)''', json.loads(path.read_text())['content'])})
    (ROOT / 'data/image-urls.json').write_text(json.dumps(urls, indent=2) + '\n')
    (ROOT / 'assets/diagrams').mkdir(parents=True, exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
        image_map = dict(executor.map(fetch, urls))
    (ROOT / 'data/image-map.json').write_text(json.dumps(image_map, indent=2) + '\n')
    print(f'Saved {len(image_map)} statement diagrams.')


if __name__ == '__main__':
    main()
