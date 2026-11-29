#!/usr/bin/env python3
"""Build a fully self-contained HTML study library from the source snapshots and guides."""
from __future__ import annotations

import argparse
import base64
import hashlib
from html import escape, unescape
from html.parser import HTMLParser
import json
import mimetypes
from pathlib import Path
import re
import zipfile
from content_fingerprint import content_fingerprint
from clean_cpp_display import clean_cpp_display

ROOT = Path(__file__).resolve().parents[1]
SAFE_TAGS = {'p', 'br', 'strong', 'b', 'em', 'i', 'u', 's', 'code', 'pre', 'ul', 'ol', 'li', 'sup', 'sub', 'img', 'a', 'table', 'thead', 'tbody', 'tr', 'th', 'td', 'div', 'span', 'blockquote', 'h2', 'h3', 'h4', 'hr'}
VOID_TAGS = {'br', 'img', 'hr'}


class StatementSanitizer(HTMLParser):
    """Keep semantic statement markup while rejecting active content and unsafe URLs."""
    def __init__(self, image_map: dict[str, str]) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.image_map = image_map
        self.suppress = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in {'script', 'style', 'iframe', 'object', 'svg', 'form'}:
            self.suppress += 1
            return
        if self.suppress or tag not in SAFE_TAGS:
            return
        attributes = dict(attrs)
        safe_attrs = ''
        if tag == 'img':
            src = attributes.get('src', '')
            local = self.image_map.get(src)
            if local:
                path = ROOT / local
                media = mimetypes.guess_type(path.name)[0] or 'image/png'
                src = 'data:' + media + ';base64,' + base64.b64encode(path.read_bytes()).decode()
            elif src.startswith('https://assets.leetcode.com/') or src.startswith('https://s3-lc-upload.s3.amazonaws.com/'):
                src = src
            else:
                return
            safe_attrs = f' src="{escape(src, quote=True)}" alt="{escape(attributes.get("alt") or "Problem illustration", quote=True)}" loading="lazy"'
        elif tag == 'a':
            href = attributes.get('href') or ''
            if href.startswith('https://'):
                safe_attrs = f' href="{escape(href, quote=True)}" target="_blank" rel="noopener noreferrer"'
        elif tag in {'td', 'th'}:
            for key in ('colspan', 'rowspan'):
                value = attributes.get(key) or ''
                if value.isdigit() and int(value) <= 50:
                    safe_attrs += f' {key}="{value}"'
        self.parts.append('<' + tag + safe_attrs + '>')

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        if tag not in VOID_TAGS:
            self.handle_endtag(tag)

    def handle_endtag(self, tag: str) -> None:
        if tag in {'script', 'style', 'iframe', 'object', 'svg', 'form'}:
            self.suppress = max(0, self.suppress - 1)
        elif not self.suppress and tag in SAFE_TAGS and tag not in VOID_TAGS:
            self.parts.append('</' + tag + '>')

    def handle_data(self, data: str) -> None:
        if not self.suppress:
            self.parts.append(escape(data))


def sanitize(html: str, image_map: dict[str, str]) -> str:
    parser = StatementSanitizer(image_map)
    parser.feed(html)
    parser.close()
    return ''.join(parser.parts)


def public_example_cases(raw: dict) -> list[str]:
    lines = raw['exampleTestcases'].splitlines()
    metadata = json.loads(raw.get('metaData') or '{}')
    if metadata.get('systemdesign') or metadata.get('classname'):
        stride = 2
    else:
        stride = len(metadata.get('params', []))
    if not stride or len(lines) % stride:
        return [raw['exampleTestcases']]
    return ['\n'.join(lines[index:index + stride]) for index in range(0, len(lines), stride)]


def build(draft: bool = False) -> None:
    manifest = json.loads((ROOT / 'data/manifest.json').read_text())
    source = json.loads((ROOT / 'data/source.json').read_text())
    image_path = ROOT / 'data/image-map.json'
    image_map = json.loads(image_path.read_text()) if image_path.exists() else {}
    problems = []
    for item in manifest:
        slug = item['slug']
        raw = json.loads((ROOT / f'data/raw/{slug}.json').read_text())
        guide_path = ROOT / f'data/guides/{slug}.json'
        code_path = ROOT / f'solutions/{slug.replace("-", "_")}.py'
        if not draft and (not guide_path.exists() or not code_path.exists()):
            raise ValueError(f'Guide or implementation missing: {slug}')
        guide = json.loads(guide_path.read_text()) if guide_path.exists() else None
        if guide:
            for variation in guide['variations']:
                if variation.get('codeCpp'):
                    variation['codeCppDisplay'] = clean_cpp_display(variation['codeCpp'])
        code = code_path.read_text() if code_path.exists() else ''
        cpp_path = ROOT / f'solutions_cpp/{slug.replace("-", "_")}.cpp'
        cpp_source = cpp_path.read_text() if cpp_path.exists() else ''
        problems.append({
            **item, 'tags': [tag['name'] for tag in raw['topicTags']],
            'statementHtml': sanitize(raw['content'], image_map),
            'exampleCases': public_example_cases(raw),
            'hints': [sanitize(hint, image_map) for hint in raw['hints']],
            'guide': guide, 'code': code, 'codeCppDisplay': clean_cpp_display(cpp_source),
            'codeCpp': cpp_source,
            'searchText': re.sub(r'<[^>]+>', ' ', unescape(raw['content'])) + ' ' + json.dumps(guide, ensure_ascii=False),
        })
    report_path = ROOT / 'data/validation.json'
    validation = json.loads(report_path.read_text()) if report_path.exists() else None
    if not draft and (not validation or not validation.get('passed')):
        raise ValueError('Run scripts/validate.py successfully before building the final library.')
    if not draft and validation.get('sourceDigest') != content_fingerprint():
        raise ValueError('Source changed since validation. Run scripts/validate.py again before the final build.')
    if not draft and validation.get('cppCompiledProblems') != 150:
        raise ValueError('All 150 C++ implementations must compile and pass their variation checks before the final build.')
    library = {'problems': problems, 'source': source, 'validation': validation, 'draft': draft}
    payload = json.dumps(library, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')
    css = (ROOT / 'web/style.css').read_text()
    fonts_css = ''
    for family in ('IBM Plex Sans', 'IBM Plex Mono'):
        for weight in (400, 500, 600) if family.endswith('Sans') else (400, 500):
            path = ROOT / 'assets/fonts' / f'{family.lower().replace(" ", "-")}-{weight}.ttf'
            if path.exists():
                data = base64.b64encode(path.read_bytes()).decode()
                fonts_css += f"@font-face{{font-family:'{family}';font-weight:{weight};font-style:normal;font-display:swap;src:url(data:font/ttf;base64,{data}) format('truetype')}}\n"
    script = (ROOT / 'web/app.js').read_text().replace('</script', '<\\/script')
    html = (ROOT / 'web/index.html').read_text().replace('<!-- STYLES -->', '<style>' + fonts_css + css + '</style>').replace('<!-- DATA -->', '<script>window.FIELDGUIDE=' + payload + ';</script>').replace('<!-- SCRIPT -->', '<script>' + script + '</script>')
    output = ROOT / 'dist'
    output.mkdir(exist_ok=True)
    (output / 'index.html').write_text(html)
    (output / 'library.json').write_text(json.dumps(library, ensure_ascii=False, indent=2) + '\n')
    with zipfile.ZipFile(output / 'fieldguide-source.zip', 'w', compression=zipfile.ZIP_DEFLATED) as archive:
        for directory in ('solutions', 'solutions_cpp', 'tests', 'data', 'scripts', 'web', 'assets'):
            for path in sorted((ROOT / directory).rglob('*')):
                if path.is_file() and '__pycache__' not in path.parts and path.suffix != '.pyc':
                    archive.write(path, str(path.relative_to(ROOT)))
        for filename in ('README.md', '.gitignore', '.clang-format'):
            archive.write(ROOT / filename, filename)
    print(f"Built {len(problems)} problems / {sum(bool(p['guide']) for p in problems)} guides. HTML: {len(html.encode()):,} bytes. {'DRAFT' if draft else 'COMPLETE'}")
    print(f'SHA256: {hashlib.sha256(html.encode()).hexdigest()}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--draft', action='store_true', help='Allow missing guides for internal preview only')
    build(parser.parse_args().draft)
