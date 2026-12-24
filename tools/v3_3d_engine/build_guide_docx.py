"""
Generates a clean, studio-styled English Step-by-Step Guide DOCX:
  e:\SKILL\HOW_TO_USE_MASTER_PROMPT_GUIDE.docx
"""
import pathlib
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

OUT_DOCX = pathlib.Path(r"e:\SKILL\HOW_TO_USE_MASTER_PROMPT_GUIDE.docx")

DARK_BG = "141626"
ACCENT_PURPLE = RGBColor(0x6D, 0x28, 0xD9)
DEEP_NAVY = RGBColor(0x0F, 0x17, 0x2A)
BODY_GRAY = RGBColor(0x1E, 0x29, 0x3B)
MUTED_GRAY = RGBColor(0x47, 0x55, 0x69)


def set_cell_shading(cell, hex_color: str):
    cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>'))


def set_para_box(para, fill_hex: str, left_hex: str):
    pPr = para._p.get_or_add_pPr()
    pPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))
    pPr.append(parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'<w:left w:val="single" w:sz="24" w:space="8" w:color="{left_hex}"/>'
        f'<w:top w:val="single" w:sz="4" w:space="4" w:color="E2E8F0"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="4" w:color="E2E8F0"/>'
        f'<w:right w:val="single" w:sz="4" w:space="8" w:color="E2E8F0"/>'
        f'</w:pBdr>'
    ))


def add_step(doc, step_num: str, title: str, bullets: list, note: str = None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(9)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    r1 = p.add_run(f"STEP {step_num}  —  ")
    r1.bold = True
    r1.font.name = "Segoe UI"
    r1.font.size = Pt(11.5)
    r1.font.color.rgb = ACCENT_PURPLE
    r2 = p.add_run(title)
    r2.bold = True
    r2.font.name = "Segoe UI"
    r2.font.size = Pt(11.5)
    r2.font.color.rgb = DEEP_NAVY

    for lead, body in bullets:
        bp = doc.add_paragraph()
        bp.paragraph_format.left_indent = Inches(0.28)
        bp.paragraph_format.first_line_indent = Inches(-0.16)
        bp.paragraph_format.space_before = Pt(1.5)
        bp.paragraph_format.space_after = Pt(2.5)
        bp.paragraph_format.line_spacing = 1.15
        rb = bp.add_run("•  ")
        rb.bold = True
        rb.font.name = "Calibri"
        rb.font.size = Pt(10.0)
        rb.font.color.rgb = ACCENT_PURPLE
        if lead:
            rl = bp.add_run(lead)
            rl.bold = True
            rl.font.name = "Calibri"
            rl.font.size = Pt(10.0)
            rl.font.color.rgb = DEEP_NAVY
        rt = bp.add_run(body)
        rt.font.name = "Calibri"
        rt.font.size = Pt(10.0)
        rt.font.color.rgb = BODY_GRAY

    if note:
        np_ = doc.add_paragraph()
        np_.paragraph_format.left_indent = Inches(0.28)
        np_.paragraph_format.space_before = Pt(2)
        np_.paragraph_format.space_after = Pt(4)
        set_para_box(np_, "F5F3FF", "7C3AED")
        rn = np_.add_run(note)
        rn.italic = True
        rn.font.name = "Calibri"
        rn.font.size = Pt(9.5)
        rn.font.color.rgb = DEEP_NAVY


def main():
    doc = docx.Document()
    for sec in doc.sections:
        sec.top_margin = Inches(0.65)
        sec.bottom_margin = Inches(0.65)
        sec.left_margin = Inches(0.75)
        sec.right_margin = Inches(0.75)

    # Top Studio Header Banner
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_shading(cell, DARK_BG)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("HOW TO USE THE AI VIDEO EDITOR MASTER PROMPT")
    r.bold = True
    r.font.name = "Segoe UI"
    r.font.size = Pt(16.5)
    r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    p2 = cell.add_paragraph()
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(10)
    r2 = p2.add_run("Complete Step-by-Step User Guide  •  Google Antigravity & Claude Code  •  16:9 YouTube, 9:16 Reels/Shorts, 1:1 & 4:5")
    r2.font.name = "Calibri"
    r2.font.size = Pt(9.8)
    r2.font.color.rgb = RGBColor(0xC4, 0xB5, 0xFD)

    intro = doc.add_paragraph()
    intro.paragraph_format.space_before = Pt(8)
    intro.paragraph_format.space_after = Pt(4)
    ri = intro.add_run(
        "Follow these 8 simple steps to turn Google Antigravity (or Claude Code) into a complete, "
        "automated documentary and 3D motion-graphics video editor on your laptop or PC:"
    )
    ri.font.name = "Calibri"
    ri.font.size = Pt(10.5)
    ri.font.color.rgb = BODY_GRAY

    add_step(doc, "1", "Open a Clean Workspace Folder", [
        ("Launch Your AI Agent: ", "Open Google Antigravity (recommended) or Claude Code on your Windows, macOS, or Linux computer."),
        ("Create a Fresh Folder: ", "Open an empty project folder (for example, D:\\AI_Videos or Documents/AI_Videos) with at least 10–15 GB of free disk space."),
    ])

    add_step(doc, "2", "Copy & Paste the Master Prompt", [
        ("Open the Master Prompt File: ", "Open ANTIGRAVITY_VIDEO_EDITOR_MASTER_PROMPT_V2.docx."),
        ("Copy Everything: ", "Press Ctrl + A (Cmd + A on Mac), then Ctrl + C (Cmd + C) to copy the entire prompt."),
        ("Start the Session: ", "Paste it into a brand-new chat and press Enter."),
    ])

    add_step(doc, "3", "Automatic PC / Laptop System Check (Phase 0A)", [
        ("Instant Prerequisite Scan: ", "The AI automatically checks your computer for 6 required tools: Git, Node.js (20+), Python (3.10+), FFmpeg, Google Chrome, and Blender."),
        ("Missing Tool Gate: ", "If any tool is missing, the AI will stop cleanly and give you the exact official download link. Simply install the missing tool(s) and reply 'Done' — it will re-check and continue automatically."),
    ])

    add_step(doc, "4", "One-Time Automatic Studio Setup (Phase 0B)", [
        ("12 Open-Source Engines Installed: ", "The AI installs all 12 video, 3D, diagram, transcription, footage, and Demucs AI vocal-isolation tools automatically inside your workspace."),
        ("281-File Pro Studio Audio Vault: ", "It also downloads and organizes 232 licensed WAV/MP3 sound effects and 45 instrumental music tracks across 12 niches."),
    ], note="Note: This studio installation happens only ONCE and takes a few minutes. Every future video you make will reuse it instantly!")

    add_step(doc, "5", "Share Your Reference Video (Phase 1)", [
        ("Style Blueprint Only: ", "When prompted, share a YouTube URL or a local video file showing the editing style, pacing, and vibe you want to clone."),
        ("Deep Frame-by-Frame Cloning: ", "The AI inspects the reference video's visuals, captions, cuts, music ducking, and SFX, then locks its style into REFERENCE_BIBLE.md."),
    ], note="Important: The Reference Video is strictly for EDITING STYLE ONLY — your own video topic can be 100% different!")

    add_step(doc, "6", "Send Your Video Script (Phase 2)", [
        ("Upload or Paste Your Script: ", "Send your script as a .docx file, .txt file, or pasted chat text."),
        ("100% Visual Plan: ", "The AI breaks down your script into chapters, characters, real-voice moments, and 3D explainer beats, then presents your complete visual editing plan."),
    ])

    add_step(doc, "7", "Provide Voiceover, Aspect Ratio & Branding", [
        ("1. Voiceover Audio: ", "Upload or point to your recorded voiceover file (.mp3 or .wav)."),
        ("2. Choose Your Video Aspect Ratio: ", "Tell the AI which format you want — 16:9 (YouTube 1920x1080), 9:16 (Reels / Shorts / TikTok 1080x1920), 1:1 Square, or 4:5 Portrait."),
        ("3. Channel Branding & Preferences (Optional): ", "Share your Channel Name and Channel Logo file (for the cold-open intro, subtle corner watermark, and 3D Subscribe + Bell outro) along with any custom requests (e.g., 0% AI images, ~10% 3D SaaS animations, exact number of blurred headings, strict logo blurring)."),
    ])

    add_step(doc, "8", "Sit Back & Receive Your Final Broadcast MP4 (Phase 3)", [
        ("Autonomous End-to-End Editing: ", "The AI word-syncs every cut and caption to your voiceover (±0.04s), sources real HD footage, lip-synced real-voice clips, and high-res character portraits."),
        ("3D Motion Graphics & Copyright Safety: ", "It renders 3D animated SaaS dashboards, 3D real-photo character profile cards, split-frame live captions, and a 3D cursor-click + golden ringing bell Subscribe outro — while blurring third-party TV/channel logos and mixing broadcast audio (-14.5 LUFS) with synced SFX."),
        ("Decoded Visual & Audio QA: ", "Before delivering your final MP4, it inspects decoded video frames AND checks the mixed audio so you receive a ready-to-upload master file!"),
    ])

    # Quick Pro Tips Box
    pt = doc.add_paragraph()
    pt.paragraph_format.space_before = Pt(10)
    pt.paragraph_format.space_after = Pt(4)
    rt = pt.add_run("QUICK PRO TIPS FOR BEST RESULTS")
    rt.bold = True
    rt.font.name = "Segoe UI"
    rt.font.size = Pt(11.0)
    rt.font.color.rgb = ACCENT_PURPLE

    tips = [
        ("Keep Your PC Awake: ", "Plug in your laptop and keep it awake while the final 1080p render runs."),
        ("Fast Targeted Revisions: ", "Want to tweak one specific scene after watching the final video? Just ask! Every shot is cached individually, so revisions only re-render the changed shots instead of starting from scratch."),
        ("Use Any Niche: ", "Works equally well for Sports, Finance, Tech, True Crime, History, Science, Business Documentaries, and Vertical 9:16 Shorts/Reels."),
    ]
    for lead, body in tips:
        tp = doc.add_paragraph()
        tp.paragraph_format.left_indent = Inches(0.20)
        tp.paragraph_format.space_before = Pt(2)
        tp.paragraph_format.space_after = Pt(3)
        set_para_box(tp, "F8FAFC", "6D28D9")
        r1 = tp.add_run(lead)
        r1.bold = True
        r1.font.name = "Calibri"
        r1.font.size = Pt(9.8)
        r1.font.color.rgb = DEEP_NAVY
        r2 = tp.add_run(body)
        r2.font.name = "Calibri"
        r2.font.size = Pt(9.8)
        r2.font.color.rgb = BODY_GRAY

    doc.save(OUT_DOCX)
    print(f"SAVED GUIDE DOCX -> {OUT_DOCX} ({OUT_DOCX.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
