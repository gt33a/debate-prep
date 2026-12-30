# -*- coding: utf-8 -*-
"""Convert a formatted debate-prep .docx back to GitHub-friendly Markdown.

Heuristics tuned to the pack's styling:
  run size >=16 -> H1, >=13 -> H2, >=11.5 & 黑体 -> H3,
  黑体+bold+size11 lead run -> **bold lead** + rest,
  size <=10 -> blockquote note, tables -> GFM tables.
Usage: python docx2md.py input.docx output.md
"""
import sys
from pathlib import Path
from docx import Document
from docx.oxml.ns import qn
from docx.table import Table
from docx.text.paragraph import Paragraph


def _first_run_props(par):
    for r in par.runs:
        if not r.text.strip():
            continue
        size = r.font.size.pt if r.font.size else 11
        ea = None
        rpr = r._element.find(qn('w:rPr'))
        if rpr is not None:
            rf = rpr.find(qn('w:rFonts'))
            if rf is not None:
                ea = rf.get(qn('w:eastAsia'))
        return size, ea, bool(r.font.bold)
    return 11, None, False


def _md_table(tbl):
    rows = []
    for row in tbl.rows:
        cells = [c.text.strip().replace('|', '\\|').replace('\n', '<br>') for c in row.cells]
        rows.append(cells)
    if not rows:
        return []
    ncol = max(len(r) for r in rows)
    rows = [r + [''] * (ncol - len(r)) for r in rows]
    out = ['| ' + ' | '.join(rows[0]) + ' |',
           '|' + '|'.join(['---'] * ncol) + '|']
    for r in rows[1:]:
        out.append('| ' + ' | '.join(r) + ' |')
    return out


def convert(docx_path, md_path):
    doc = Document(docx_path)
    lines = []
    seen_h1 = False
    for child in doc.element.body.iterchildren():
        if child.tag == qn('w:p'):
            par = Paragraph(child, doc)
            text = par.text.strip()
            if not text:
                continue
            size, ea, bold = _first_run_props(par)
            if size >= 16:
                seen_h1 = True
                lines.append('# ' + text)
            elif not seen_h1:
                # cover preamble before the first H1 stays plain text, not a heading
                lines.append(text)
            elif size >= 13:
                lines.append('## ' + text)
            elif size >= 11.5 and ea == '黑体':
                lines.append('### ' + text)
            elif ea == '黑体' and bold and size <= 11:
                lead = par.runs[0].text
                rest = text[len(lead):]
                lines.append('**' + lead.strip() + '**' + rest)
            elif size <= 10:
                lines.append('> ' + text)
            else:
                lines.append(text)
            lines.append('')
        elif child.tag == qn('w:tbl'):
            lines.extend(_md_table(Table(child, doc)))
            lines.append('')
    Path(md_path).write_text('\n'.join(lines), encoding='utf-8')
    return md_path


if __name__ == '__main__':
    convert(sys.argv[1], sys.argv[2])
    print('OK', sys.argv[2])
