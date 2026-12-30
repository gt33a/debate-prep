# -*- coding: utf-8 -*-
"""Stage nav sources into site_src/ (mkdocs requires a child docs_dir)."""
import shutil
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'site_src'
FILES = ['README.md', 'README.en.md', 'templates/通用辩论废话模板.md', 'templates/universal-template.en.md',
         'docs/方法论-驳论与质询设计.md', 'docs/配时与字数校准.md', 'docs/赛制与通用纪律.md',
         'docs/陪练评分表.md', 'motions/knowing-the-future/README.md', 'motions/retreat-is-cowardice/README.md']
if OUT.exists():
    shutil.rmtree(OUT)
for rel in FILES:
    d = OUT / rel
    d.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / rel, d)
print('staged', len(FILES), 'files into site_src')
