# -*- coding: utf-8 -*-
"""Convert the debate-prep markdown files to formatted Word documents."""
import re
import sys
from pathlib import Path

from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

BODY_FONT = "宋体"
HEAD_FONT = "微软雅黑"
QUOTE_FONT = "楷体"
LATIN_FONT = "Times New Roman"

INLINE_BOLD = re.compile(r"(\*\*.+?\*\*)")


def set_run_font(run, east=BODY_FONT, latin=LATIN_FONT, size=12, bold=False, color=None):
    run.font.name = latin
    run.font.size = Pt(size)
    run.font.bold = bold
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = rpr.makeelement(qn("w:rFonts"), {})
        rpr.append(rfonts)
    rfonts.set(qn("w:eastAsia"), east)
    if color is not None:
        run.font.color.rgb = RGBColor(*color)


def add_runs(par, text, east=BODY_FONT, size=12, bold=False, color=None):
    for piece in INLINE_BOLD.split(text):
        if not piece:
            continue
        if piece.startswith("**") and piece.endswith("**"):
            r = par.add_run(piece[2:-2])
            set_run_font(r, east=east, size=size, bold=True, color=color)
        else:
            r = par.add_run(piece)
            set_run_font(r, east=east, size=size, bold=bold, color=color)


def add_paragraph(doc, text, east=BODY_FONT, size=12, bold=False, indent=None,
                  space_after=6, color=None, line=1.35):
    par = doc.add_paragraph()
    pf = par.paragraph_format
    pf.space_after = Pt(space_after)
    pf.line_spacing = line
    if indent is not None:
        pf.left_indent = Cm(indent)
    add_runs(par, text, east=east, size=size, bold=bold, color=color)
    return par


def add_heading(doc, text, level):
    sizes = {1: 18, 2: 15, 3: 13, 4: 12}
    par = doc.add_paragraph()
    pf = par.paragraph_format
    pf.space_before = Pt(14 if level <= 2 else 10)
    pf.space_after = Pt(8 if level <= 2 else 6)
    pf.line_spacing = 1.25
    add_runs(par, text, east=HEAD_FONT, size=sizes.get(level, 12), bold=True,
             color=(0x1F, 0x3B, 0x63) if level <= 2 else (0x33, 0x33, 0x33))
    return par


def add_table(doc, rows):
    cells = [[c.strip() for c in row.strip().strip("|").split("|")] for row in rows]
    cells = [r for r in cells if not all(re.fullmatch(r":?-{3,}:?", c or "---") for c in r)]
    if not cells:
        return
    ncol = max(len(r) for r in cells)
    table = doc.add_table(rows=len(cells), cols=ncol)
    table.style = "Table Grid"
    for i, row in enumerate(cells):
        for j in range(ncol):
            cell = table.cell(i, j)
            text = row[j] if j < len(row) else ""
            par = cell.paragraphs[0]
            par.paragraph_format.line_spacing = 1.2
            add_runs(par, text, east=BODY_FONT, size=10.5, bold=(i == 0))
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def convert(md_path: Path, docx_path: Path):
    lines = md_path.read_text(encoding="utf-8").splitlines()
    doc = Document()
    for section in doc.sections:
        section.top_margin = Cm(2.2)
        section.bottom_margin = Cm(2.2)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.5)

    i = 0
    first_h1 = True
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            i += 1
            continue
        if stripped == "---":
            i += 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m:
            level = len(m.group(1))
            text = m.group(2).strip()
            if level == 1 and first_h1:
                doc.core_properties.title = text
                first_h1 = False
            add_heading(doc, text, level)
            i += 1
            continue
        if stripped.startswith(">"):
            quote_lines = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote_lines.append(lines[i].strip().lstrip(">").strip())
                i += 1
            par = doc.add_paragraph()
            pf = par.paragraph_format
            pf.left_indent = Cm(0.6)
            pf.space_after = Pt(8)
            pf.line_spacing = 1.35
            for k, ql in enumerate(quote_lines):
                if k > 0:
                    par.add_run().add_break()
                add_runs(par, ql, east=QUOTE_FONT, size=12)
            continue
        if stripped.startswith("|"):
            table_rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_rows.append(lines[i].strip())
                i += 1
            add_table(doc, table_rows)
            continue
        m = re.match(r"^(\s*)-\s+(.*)$", line)
        if m:
            depth = len(m.group(1)) // 2
            text = m.group(2).strip()
            add_paragraph(doc, "• " + text, indent=0.4 + 0.5 * depth, space_after=3)
            i += 1
            continue
        m = re.match(r"^(\s*)(\d+)\.\s+(.*)$", line)
        if m:
            depth = len(m.group(1)) // 2
            text = m.group(3).strip()
            add_paragraph(doc, m.group(2) + ". " + text, indent=0.4 + 0.5 * depth, space_after=3)
            i += 1
            continue
        add_paragraph(doc, stripped)
        i += 1

    doc.save(docx_path)
    return docx_path


def main():
    folder = Path(sys.argv[1])
    for md in sorted(folder.glob("*.md")):
        out = md.with_suffix(".docx")
        convert(md, out)
        print("OK", out.name)


if __name__ == "__main__":
    main()