# -*- coding: utf-8 -*-
"""Single-source sync: copy canonical templates/docs into the skill references.
Canonical sources: templates/通用辩论废话模板.md, docs/方法论-驳论与质询设计.md, docs/配时与字数校准.md.
Run after editing any canonical source; CI `ci_checks.py drift` fails if copies drift.
"""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAIRS = [
    ('templates/通用辩论废话模板.md', 'skill/skills/debate-prep/references/universal-template.md'),
    ('docs/方法论-驳论与质询设计.md', 'skill/skills/debate-prep/references/methodology.md'),
    ('docs/配时与字数校准.md', 'skill/skills/debate-prep/references/timing.md'),
]
for src, dst in PAIRS:
    s, d = ROOT / src, ROOT / dst
    d.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(s, d)
    print('synced', src, '->', dst)
