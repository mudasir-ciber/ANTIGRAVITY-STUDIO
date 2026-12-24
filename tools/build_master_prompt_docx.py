import re
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor

MD_PATH = r"e:\SKILL\ANTIGRAVITY_VIDEO_EDITOR_MASTER_PROMPT.md"
OUT_DOCX = r"e:\SKILL\ANTIGRAVITY_VIDEO_EDITOR_MASTER_PROMPT_V4_FINAL.docx"

NAVY = RGBColor(0x11, 0x24, 0x45)
TEAL = RGBColor(0x0E, 0x5A, 0x7A)
DARK = RGBColor(0x1F, 0x29, 0x37)
MUTED = RGBColor(0x4B, 0x55, 0x63)
CODE_FG = RGBColor(0x1E, 0x3A, 0x5F)


def set_cell_shading(cell, fill_hex):
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shd)


def set_cell_margins(cell, top=80, bottom=80, left=120, right=120):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_table_borders(table, color="CBD5E1"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def add_inline_runs(p, text, base_size=10.5, base_color=DARK, base_bold=False, base_italic=False):
    # Parse **bold** (allowing inner backtick code like `blender-*`), `code`, and *italic* cleanly
    pattern = re.compile(r"(\*\*(?:(?!\*\*).)+\*\*|`[^`]+`|\*(?!\s)(?:(?!\*).)+?\*)")
    pos = 0
    for m in pattern.finditer(text):
        if m.start() > pos:
            r = p.add_run(text[pos:m.start()])
            r.font.name = "Calibri"
            r.font.size = Pt(base_size)
            r.font.color.rgb = base_color
            r.bold = base_bold
            r.italic = base_italic
        tok = m.group(0)
        if tok.startswith("**") and tok.endswith("**"):
            add_inline_runs(p, tok[2:-2], base_size=base_size, base_color=base_color, base_bold=True, base_italic=base_italic)
        elif tok.startswith("`") and tok.endswith("`"):
            r = p.add_run(tok[1:-1])
            r.font.name = "Consolas"
            r.font.size = Pt(max(9.0, base_size - 0.8))
            r.font.color.rgb = CODE_FG
            r.bold = base_bold
            r.italic = base_italic
        elif tok.startswith("*") and tok.endswith("*"):
            ic = MUTED if not base_bold else base_color
            add_inline_runs(p, tok[1:-1], base_size=base_size, base_color=ic, base_bold=base_bold, base_italic=True)
        pos = m.end()
    if pos < len(text):
        r = p.add_run(text[pos:])
        r.font.name = "Calibri"
        r.font.size = Pt(base_size)
        r.font.color.rgb = base_color
        r.bold = base_bold
        r.italic = base_italic


def add_bottom_border(p, color="1E3A5F", sz="10"):
    pPr = p._p.get_or_add_pPr()
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="4" w:color="{color}"/>'
        f'</w:pBdr>'
    )
    pPr.append(pBdr)


def build_docx():
    with open(MD_PATH, encoding="utf-8") as f:
        lines = f.read().splitlines()

    doc = Document()
    for sec in doc.sections:
        sec.top_margin = Inches(0.65)
        sec.bottom_margin = Inches(0.65)
        sec.left_margin = Inches(0.70)
        sec.right_margin = Inches(0.70)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = DARK

    i = 0
    n = len(lines)
    while i < n:
        ln = lines[i]
        s = ln.strip()

        if not s or s == "---":
            i += 1
            continue

        # Markdown table block
        if s.startswith("|") and s.endswith("|"):
            tbl_lines = []
            while i < n and lines[i].strip().startswith("|") and lines[i].strip().endswith("|"):
                tbl_lines.append(lines[i].strip())
                i += 1
            rows = []
            for tl in tbl_lines:
                cells = [c.strip() for c in tl.strip("|").split("|")]
                if all(re.fullmatch(r"[:\-\s]+", c) for c in cells):
                    continue
                rows.append(cells)
            if rows:
                ncols = max(len(r) for r in rows)
                table = doc.add_table(rows=len(rows), cols=ncols)
                table.alignment = WD_TABLE_ALIGNMENT.CENTER
                set_table_borders(table)
                for r_idx, r_data in enumerate(rows):
                    tr = table.rows[r_idx]
                    for c_idx in range(ncols):
                        val = r_data[c_idx] if c_idx < len(r_data) else ""
                        cell = tr.cells[c_idx]
                        set_cell_margins(cell, top=70, bottom=70, left=100, right=100)
                        p = cell.paragraphs[0]
                        p.paragraph_format.space_before = Pt(1)
                        p.paragraph_format.space_after = Pt(1)
                        if r_idx == 0:
                            set_cell_shading(cell, "112445")
                            add_inline_runs(p, val, base_size=9.5, base_color=RGBColor(0xFF, 0xFF, 0xFF), base_bold=True)
                        else:
                            if r_idx % 2 == 0:
                                set_cell_shading(cell, "F1F5F9")
                            add_inline_runs(p, val, base_size=9.2, base_color=DARK)
                sp = doc.add_paragraph()
                sp.paragraph_format.space_before = Pt(0)
                sp.paragraph_format.space_after = Pt(4)
            continue

        # H1 Title (skip # prefix cleanly, style as executive banner header)
        if s.startswith("# "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(6)
            add_inline_runs(p, s[2:].strip(), base_size=15.5, base_color=NAVY, base_bold=True)
            add_bottom_border(p, color="112445", sz="14")
            i += 1
            continue

        # H2 Section Heading
        if s.startswith("## "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            add_inline_runs(p, s[3:].strip(), base_size=12.5, base_color=NAVY, base_bold=True)
            add_bottom_border(p, color="CBD5E1", sz="6")
            i += 1
            continue

        # H3 Subheading
        if s.startswith("### "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(7)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.keep_with_next = True
            add_inline_runs(p, s[4:].strip(), base_size=11.0, base_color=TEAL, base_bold=True)
            i += 1
            continue

        # Nested bullet / numbered items (calculate indentation level cleanly)
        indent = len(ln) - len(ln.lstrip(" "))
        m_num = re.match(r"^(\d+)\.\s+(.*)$", s)
        m_bul = re.match(r"^[-*•]\s+(.*)$", s)

        if m_num:
            num, body = m_num.group(1), m_num.group(2)
            p = doc.add_paragraph()
            left_in = 0.25 + (0.28 * (indent // 2))
            p.paragraph_format.left_indent = Inches(left_in)
            p.paragraph_format.first_line_indent = Inches(-0.22)
            p.paragraph_format.space_before = Pt(1.5)
            p.paragraph_format.space_after = Pt(2.5)
            p.paragraph_format.line_spacing = 1.12
            r_num = p.add_run(f"{num}. ")
            r_num.font.name = "Calibri"
            r_num.font.size = Pt(10.2)
            r_num.font.color.rgb = NAVY
            r_num.bold = True
            add_inline_runs(p, body, base_size=10.2)
            i += 1
            continue

        if m_bul:
            body = m_bul.group(1)
            level = min(2, indent // 2)
            bullet_char = ["•  ", "▪  ", "◦  "][level]
            p = doc.add_paragraph()
            left_in = 0.25 + (0.25 * level)
            p.paragraph_format.left_indent = Inches(left_in)
            p.paragraph_format.first_line_indent = Inches(-0.18)
            p.paragraph_format.space_before = Pt(1.2)
            p.paragraph_format.space_after = Pt(2.2)
            p.paragraph_format.line_spacing = 1.12
            r_b = p.add_run(bullet_char)
            r_b.font.name = "Calibri"
            r_b.font.size = Pt(10.0)
            r_b.font.color.rgb = TEAL
            r_b.bold = True
            add_inline_runs(p, body, base_size=10.2)
            i += 1
            continue

        # Regular paragraph
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        add_inline_runs(p, s, base_size=10.4)
        i += 1

    doc.save(OUT_DOCX)
    print(f"SAVED DOCX -> {OUT_DOCX}")

    # Verify by reading back
    vdoc = Document(OUT_DOCX)
    non_empty = [p.text for p in vdoc.paragraphs if p.text.strip()]
    total_chars = sum(len(t) for t in non_empty)
    print(f"VERIFIED: {len(non_empty)} paragraphs | {len(vdoc.tables)} tables | {total_chars} chars")
    print(f"  First line: {non_empty[0]}")
    print(f"  Last line:  {non_empty[-1][:110]}...")


if __name__ == "__main__":
    build_docx()
