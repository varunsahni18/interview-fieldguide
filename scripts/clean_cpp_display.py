"""Remove judge-provided C++ boilerplate from website code without changing tested source."""
from __future__ import annotations

import re


def clean_cpp_display(source: str) -> str:
    source = re.sub(r'^[ \t]*#[ \t]*include[^\r\n]*(?:\r?\n|$)', '', source, flags=re.MULTILINE)
    source = re.sub(r'\bstd::', '', source)
    return source.lstrip('\r\n')
