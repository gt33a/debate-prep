# -*- coding: utf-8 -*-
"""Roundtrip test: md -> docx -> md preserves H1, tables, and has no mojibake."""
import re, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import md2docx, docx2md

ROOT = Path(__file__).resolve().parent.parent
src = ROOT / 'templates/通用辩论废话模板.md'
with tempfile.TemporaryDirectory() as td:
    d = Path(td) / 'r.docx'; m = Path(td) / 'r.md'
    md2docx.convert(src, d)
    docx2md.convert(d, m)
    out = m.read_text(encoding='utf-8')
    assert re.search(r'^# ', out, re.M), 'H1 lost'
    n_src = len([l for l in src.read_text(encoding='utf-8').splitlines() if l.strip().startswith('|')])
    n_out = len([l for l in out.splitlines() if l.strip().startswith('|')])
    assert n_out >= n_src - 2, 'table rows lost'
    assert not re.search(r'\?{3,}', out) and chr(0xFFFD) not in out, 'mojibake'
print('roundtrip: OK')
