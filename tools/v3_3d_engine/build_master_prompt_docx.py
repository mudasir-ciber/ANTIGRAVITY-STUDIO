"""
Generates clean, studio-formatted, 100% copy-pasteable Microsoft Word (.docx) files:
  1. e:\SKILL\ANTIGRAVITY_VIDEO_EDITOR_MASTER_PROMPT.md ->
       e:\SKILL\ANTIGRAVITY_VIDEO_EDITOR_MASTER_PROMPT_V3_FINAL.docx
       e:\SKILL\ANTIGRAVITY_VIDEO_EDITOR_MASTER_PROMPT.docx
  2. e:\SKILL\VISUAL_MATCH_UPGRADE_PATCH.md ->
       e:\SKILL\VISUAL_MATCH_UPGRADE_PATCH.docx
"""
import pathlib, re, shutil
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

MD_MASTER = pathlib.Path(r"e:\SKILL\ANTIGRAVITY_VIDEO_EDITOR_MASTER_PROMPT.md")
OUT_V3_FINAL = pathlib.Path(r"e:\SKILL\ANTIGRAVITY_VIDEO_EDITOR_MASTER_PROMPT_V3_FINAL.docx")
OUT_MAIN = pathlib.Path(r"e:\SKILL\ANTIGRAVITY_VIDEO_EDITOR_MASTER_PROMPT.docx")
MD_PATCH = pathlib.Path(r"e:\SKILL\VISUAL_MATCH_UPGRADE_PATCH.md")
OUT_PATCH = pathlib.Path(r"e:\SKILL\VISUAL_MATCH_UPGRADE_PATCH.docx")

DARK_BG = "141626"
ACCENT_PURPLE = RGBColor(0x6D, 0x28, 0xD9)
DEEP_NAVY = RGBColor(0x0F, 0x17, 0x2A)
BODY_GRAY = RGBColor(0x1E, 0x29, 0x3B)
MUTED_GRAY = RGBColor(0x47, 0x55, 0x69)
CODE_COLOR = RGBColor(0x5B, 0x21, 0xB6)


def set_cell_shading(cell, hex_color: str):
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shd)


def set_para_shading(para, hex_color: str, border_color: str = None):
    pPr = para._p.get_or_add_pPr()
    pPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>'))
    if border_color:
        pBdr = parse_xml(
            f'<w:pBdr {nsdecls("w")}>'
            f'<w:left w:val="single" w:sz="24" w:space="8" w:color="{border_color}"/>'
            f'<w:top w:val="single" w:sz="4" w:space="4" w:color="E2E8F0"/>'
            f'<w:bottom w:val="single" w:sz="4" w:space="4" w:color="E2E8F0"/>'
            f'<w:right w:val="single" w:sz="4" w:space="8" w:color="E2E8F0"/>'
            f'</w:pBdr>'
        )
        pPr.append(pBdr)


def set_bottom_border(para, hex_color: str = "7C3AED", sz: int = 12):
    pPr = para._p.get_or_add_pPr()
    pPr.append(parse_xml(
        f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="{sz}" w:space="4" w:color="{hex_color}"/></w:pBdr>'
    ))


def add_inline_formatted(para, text: str, base_size: float = 10.0, base_color=BODY_GRAY):
    """Parse **bold**, *italic*, and `code` inline Markdown spans cleanly."""
    token_re = re.compile(r'(\*\*.*?\*\*|`[^`]+`|\*[^*\n]+?\*)')
    pos = 0
    for m in token_re.finditer(text):
        if m.start() > pos:
            r = para.add_run(text[pos:m.start()])
            r.font.name = "Calibri"
            r.font.size = Pt(base_size)
            r.font.color.rgb = base_color
        tok = m.group(0)
        if tok.startswith("**") and tok.endswith("**"):
            inner = tok[2:-2]
            # Handle nested `code` inside **bold**
            for sub in re.split(r'(`[^`]+`)', inner):
                if not sub:
                    continue
                r = para.add_run(sub[1:-1] if (sub.startswith("`") and sub.endswith("`")) else sub)
                r.bold = True
                if sub.startswith("`") and sub.endswith("`"):
                    r.font.name = "Consolas"
                    r.font.size = Pt(base_size - 0.6)
                    r.font.color.rgb = CODE_COLOR
                else:
                    r.font.name = "Calibri"
                    r.font.size = Pt(base_size)
                    r.font.color.rgb = DEEP_NAVY
        elif tok.startswith("`") and tok.endswith("`"):
            r = para.add_run(tok[1:-1])
            r.font.name = "Consolas"
            r.font.size = Pt(base_size - 0.6)
            r.font.color.rgb = CODE_COLOR
        elif tok.startswith("*") and tok.endswith("*"):
            r = para.add_run(tok[1:-1])
            r.italic = True
            r.font.name = "Calibri"
            r.font.size = Pt(base_size)
            r.font.color.rgb = MUTED_GRAY
        pos = m.end()
    if pos < len(text):
        r = para.add_run(text[pos:])
        r.font.name = "Calibri"
        r.font.size = Pt(base_size)
        r.font.color.rgb = base_color


def build_one(md_path: pathlib.Path, out_primary: pathlib.Path, subtitle: str, out_mirror: pathlib.Path = None):
    doc = docx.Document()
    for sec in doc.sections:
        sec.top_margin = Inches(0.65)
        sec.bottom_margin = Inches(0.65)
        sec.left_margin = Inches(0.72)
        sec.right_margin = Inches(0.72)

    lines = md_path.read_text(encoding="utf-8").splitlines()
    i = 0
    in_start_banner = False

    while i < len(lines):
        raw = lines[i]
        s = raw.strip()

        if not s or s == "---":
            i += 1
            continue

        # Top H1 Title Banner
        if s.startswith("# "):
            title_txt = s[2:].strip()
            tbl = doc.add_table(rows=1, cols=1)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            cell = tbl.cell(0, 0)
            set_cell_shading(cell, DARK_BG)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(4)
            r = p.add_run(title_txt)
            r.bold = True
            r.font.name = "Segoe UI"
            r.font.size = Pt(16.5)
            r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

            p2 = cell.add_paragraph()
            p2.paragraph_format.space_before = Pt(0)
            p2.paragraph_format.space_after = Pt(10)
            r2 = p2.add_run(subtitle)
            r2.font.name = "Calibri"
            r2.font.size = Pt(9.5)
            r2.font.color.rgb = RGBColor(0xC4, 0xB5, 0xFD)
            doc.add_paragraph().paragraph_format.space_after = Pt(2)
            i += 1
            continue

        # H2 Phase / Major Section Heading
        if s.startswith("## "):
            h_txt = s[3:].strip()
            in_start_banner = h_txt.startswith("START NOW")
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(13)
            p.paragraph_format.space_after = Pt(5)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(h_txt)
            r.bold = True
            r.font.name = "Segoe UI"
            r.font.size = Pt(12.5)
            r.font.color.rgb = ACCENT_PURPLE if not in_start_banner else RGBColor(0xFF, 0xFF, 0xFF)
            if in_start_banner:
                set_para_shading(p, "5B21B6")
            else:
                set_bottom_border(p, "7C3AED", sz=10)
            i += 1
            continue

        # H3 Subsection Heading
        if s.startswith("### "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(s[4:].strip())
            r.bold = True
            r.font.name = "Segoe UI"
            r.font.size = Pt(10.8)
            r.font.color.rgb = DEEP_NAVY
            i += 1
            continue

        # Markdown Table
        if s.startswith("|") and s.endswith("|"):
            t_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                t_lines.append(lines[i].strip())
                i += 1
            rows_data = []
            for tl in t_lines:
                cells = [c.strip() for c in tl.strip("|").split("|")]
                if all(re.match(r'^[-:\s]+$', c) for c in cells):
                    continue
                rows_data.append(cells)
            if rows_data:
                ncols = len(rows_data[0])
                tbl = doc.add_table(rows=len(rows_data), cols=ncols)
                tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
                tbl.style = "Table Grid"
                for ri, rvals in enumerate(rows_data):
                    for ci, val in enumerate(rvals[:ncols]):
                        cell = tbl.cell(ri, ci)
                        p = cell.paragraphs[0]
                        p.paragraph_format.space_before = Pt(3)
                        p.paragraph_format.space_after = Pt(3)
                        if ri == 0:
                            set_cell_shading(cell, "1E1B4B")
                            r = p.add_run(val.replace("**", ""))
                            r.bold = True
                            r.font.name = "Segoe UI"
                            r.font.size = Pt(9.0)
                            r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                        else:
                            if ri % 2 == 0:
                                set_cell_shading(cell, "F5F3FF")
                            add_inline_formatted(p, val, base_size=8.8)
            doc.add_paragraph().paragraph_format.space_after = Pt(2)
            continue

        # Numbered or Bulleted items (preserving indentation depth cleanly)
        indent_spaces = len(raw) - len(raw.lstrip(" "))
        m_num = re.match(r'^(\d+\.)\s+(.*)$', s)
        m_bul = re.match(r'^[-*]\s+(.*)$', s)

        if m_num or m_bul:
            p = doc.add_paragraph()
            level = 0 if indent_spaces < 2 else (1 if indent_spaces < 5 else 2)
            p.paragraph_format.left_indent = Inches(0.22 + level * 0.24)
            p.paragraph_format.first_line_indent = Inches(-0.18)
            p.paragraph_format.space_before = Pt(1.5)
            p.paragraph_format.space_after = Pt(2.5)
            p.paragraph_format.line_spacing = 1.12
            if m_num:
                rn = p.add_run(m_num.group(1) + " ")
                rn.bold = True
                rn.font.name = "Calibri"
                rn.font.size = Pt(9.8)
                rn.font.color.rgb = ACCENT_PURPLE
                add_inline_formatted(p, m_num.group(2), base_size=9.8)
            else:
                rb = p.add_run("•  " if level == 0 else ("▪  " if level == 1 else "◦  "))
                rb.bold = True
                rb.font.name = "Calibri"
                rb.font.size = Pt(9.8)
                rb.font.color.rgb = ACCENT_PURPLE if level == 0 else MUTED_GRAY
                add_inline_formatted(p, m_bul.group(1), base_size=9.6)
            i += 1
            continue

        # Regular paragraph (or highlighted START NOW callout box)
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        if in_start_banner:
            set_para_shading(p, "F5F3FF", border_color="7C3AED")
            add_inline_formatted(p, s, base_size=10.2, base_color=DEEP_NAVY)
        else:
            add_inline_formatted(p, s, base_size=10.0)
        i += 1

    doc.save(out_primary)
    print(f"SAVED DOCX    -> {out_primary} ({out_primary.stat().st_size:,} bytes)")
    if out_mirror:
        shutil.copy2(out_primary, out_mirror)
        print(f"UPDATED MAIN  -> {out_mirror} ({out_mirror.stat().st_size:,} bytes)")


def build():
    build_one(
        MD_MASTER,
        OUT_V3_FINAL,
        "V3 FINAL  •  Auto GPU Rendering (SSIM>=0.99)  •  Visual-Match Director  •  482-File Audio Vault V2 (+32 Free CC0)  •  5 Stock APIs  •  Auto AGENTS.md",
        out_mirror=OUT_MAIN,
    )
    if MD_PATCH.exists():
        build_one(
            MD_PATCH,
            OUT_PATCH,
            "1-Paste Running-Chat Upgrade  •  Zero Reinstalls  •  Eyes-Open 1-FPS Indexing + Pre-Render Early/Late Storyboard QA (<8/10 Gate)",
        )


if __name__ == "__main__":
    build()
