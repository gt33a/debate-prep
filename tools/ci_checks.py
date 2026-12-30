# -*- coding: utf-8 -*-
"""CI checks: mojibake / windows-reserved-names / skill-refs drift / md relative links.
Usage: python tools/ci_checks.py {mojibake|reserved|drift|links}
Exit non-zero on failure.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXT_EXT = {'.md', '.py', '.ps1', '.yml', '.yaml', '.json', '.txt', '.cff', '.html', '.js', '.ts', '.csv', '.gitignore'}
BINARY_EXT = {'.apk', '.png', '.jpg', '.jpeg', '.gif', '.zip', '.jar', '.so', '.dex', '.pdf', '.docx', '.ico', '.webp'}
RESERVED = {'con', 'prn', 'aux', 'nul', 'com1', 'com2', 'com3', 'com4', 'com5', 'com6', 'com7', 'com8', 'com9',
            'lpt1', 'lpt2', 'lpt3', 'lpt4', 'lpt5', 'lpt6', 'lpt7', 'lpt8', 'lpt9'}
PAIRS = [
    ('templates/通用辩论废话模板.md', 'skill/skills/debate-prep/references/universal-template.md'),
    ('docs/方法论-驳论与质询设计.md', 'skill/skills/debate-prep/references/methodology.md'),
    ('docs/配时与字数校准.md', 'skill/skills/debate-prep/references/timing.md'),
]


def files():
    for p in sorted(ROOT.rglob('*')):
        if p.is_file() and '.git' not in p.parts and 'site_src' not in p.parts and 'site' not in p.parts:
            yield p


def mojibake():
    bad = []
    for p in files():
        if p.suffix.lower() in BINARY_EXT:
            continue
        if p.suffix.lower() not in TEXT_EXT and p.name not in {'LICENSE', 'AUTHORS', 'CITATION'}:
            continue
        t = p.read_text(encoding='utf-8', errors='replace')
        if re.search(r'\?{3,}', t) or chr(0xFFFD) in t:
            bad.append(str(p.relative_to(ROOT)))
    if bad:
        print('MOJIBAKE:', bad)
        return 1
    print('mojibake: clean')
    return 0


def reserved():
    bad = []
    for p in files():
        for seg in p.relative_to(ROOT).parts:
            if seg.lower().split('.')[0] in RESERVED:
                bad.append(str(p.relative_to(ROOT)))
    if bad:
        print('RESERVED NAMES:', bad)
        return 1
    print('reserved: clean')
    return 0


def drift():
    bad = []
    for src, dst in PAIRS:
        a, b = ROOT / src, ROOT / dst
        if not a.exists() or not b.exists() or a.read_bytes() != b.read_bytes():
            bad.append(f'{src} != {dst}')
    if bad:
        print('DRIFT (run tools/sync_skill_refs.py):', bad)
        return 1
    print('drift: clean')
    return 0


def links():
    bad = []
    for p in files():
        if p.suffix != '.md':
            continue
        for m in re.finditer(r'\]\(([^)]+)\)', p.read_text(encoding='utf-8')):
            href = m.group(1).split('#')[0].strip()
            if not href or re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', href):
                continue
            target = (p.parent / href).resolve()
            if not target.exists():
                bad.append(f'{p.relative_to(ROOT)} -> {href}')
    if bad:
        print('BROKEN LINKS:', bad)
        return 1
    print('links: clean')
    return 0


def version():
    vf = (ROOT / 'VERSION').read_text(encoding='utf-8').strip()
    m = re.search(r'version:\s*"([^"]+)"', (ROOT / 'skill/skills/debate-prep/SKILL.md').read_text(encoding='utf-8'))
    sv = m.group(1) if m else None
    if vf != sv:
        print('VERSION MISMATCH:', vf, sv)
        return 1
    print('version: clean', vf)
    return 0


def secrets():
    pats = [r'ghp_[A-Za-z0-9]{36}', r'github_pat_[A-Za-z0-9_]{20,}', r'AKIA[0-9A-Z]{16}',
            r'-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----']
    bad = []
    for p in files():
        if p.suffix.lower() in BINARY_EXT:
            continue
        t = p.read_text(encoding='utf-8', errors='replace')
        for pat in pats:
            if re.search(pat, t):
                bad.append(str(p.relative_to(ROOT)))
                break
    if bad:
        print('SECRETS:', bad)
        return 1
    print('secrets: clean')
    return 0


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'mojibake'
    sys.exit({'mojibake': mojibake, 'reserved': reserved, 'drift': drift, 'links': links, 'version': version, 'secrets': secrets}[cmd]())
