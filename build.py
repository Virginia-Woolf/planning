#!/usr/bin/env python3
"""Assemble the modular source into one self-contained classic-script HTML app."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT / 'src' / 'index.template.html'
OUTPUT = ROOT / 'dist' / 'index.html'
INCLUDE = re.compile(r'<!--\s*@include\s+([^\s]+)\s*-->')

def build():
    html = TEMPLATE.read_text(encoding='utf-8')
    def replace(match):
        rel = Path(match.group(1))
        path = (ROOT / 'src' / rel).resolve()
        if ROOT / 'src' not in path.parents:
            raise ValueError(f'Include escapes src/: {rel}')
        if not path.is_file():
            raise FileNotFoundError(f'Include missing: {rel}')
        return path.read_text(encoding='utf-8')
    html = INCLUDE.sub(replace, html)
    if '@include ' in html:
        raise ValueError('Unresolved include directive remains in output')
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(html, encoding='utf-8')
    print(f'Built {OUTPUT.relative_to(ROOT)} ({OUTPUT.stat().st_size:,} bytes)')

if __name__ == '__main__':
    build()
