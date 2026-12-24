#!/usr/bin/env python3
"""
Visual-Match Engine Tool #2 — Pre-Render Frame-vs-Narration Storyboard QA
=========================================================================
Generates side-by-side Storyboard Proof Sheets BEFORE full video rendering:
  LEFT  : Two actual visual frames per shot (EARLY ~20% + LATE ~75%) so mid-clip
          camera cuts, wrong subjects, watermarks, or vlogger faces are caught instantly.
  RIGHT : Shot ID, timestamp, duration, kind, source clip/resolution, EXACT SPOKEN
          NARRATION WORDS synced to that shot, planned description, and automatic
          RED warning badges (REPEATED CLIP, LONG SHOT >6.5s, LOW RES, STATIC IMAGE).

Supports multiple timeline JSON schemas automatically:
  - Documentary schema: {shots: [{sid, s0, s1, kind, clip, bg_clip, desc, rendered_3d}], lib: {k: [path, ss, ...]}}
  - Travel schema:      {shots: [{idx, start_s, end_s, key, src, ss, dur_s, overlay}]}
  - Generic schema:     {shots: [{id, start, end, src, ss, spoken, desc, kind}]}

Requires ONLY Python 3.10+, FFmpeg/ffprobe, and Pillow (PIL).
Usage:
  python tools/storyboard_match_qa.py --plan projects/my_vid/shot_plan.json --words projects/my_vid/master_timeline.json --out-dir projects/my_vid/qa_storyboard
"""

import argparse
import concurrent.futures
import io
import json
import math
import os
import pathlib
import subprocess
import sys
import textwrap
from typing import Any, Dict, List, Optional, Tuple

from PIL import Image, ImageDraw, ImageFont

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = []
    if bold:
        candidates += [
            r"e:\SKILL\assets_global\fonts\Inter-Bold.ttf",
            r"C:\Windows\Fonts\segoeuib.ttf",
            r"C:\Windows\Fonts\arialbd.ttf",
            r"C:\Windows\Fonts\NirmalaB.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        ]
    else:
        candidates += [
            r"C:\Windows\Fonts\segoeui.ttf",
            r"C:\Windows\Fonts\Nirmala.ttf",
            r"C:\Windows\Fonts\Nirmala.ttc",
            r"C:\Windows\Fonts\arial.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/System/Library/Fonts/Supplemental/Arial.ttf",
        ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()


def fmt_tc(sec: float) -> str:
    m = int(sec // 60)
    s = sec - m * 60
    return f"{m:02d}:{s:05.2f}"


def load_words(words_path: Optional[str]) -> Tuple[List[Dict], List[Dict]]:
    """Returns (words_list, sentences_list) from common alignment JSON files."""
    if not words_path or not os.path.exists(words_path):
        return [], []
    data = json.loads(pathlib.Path(words_path).read_text(encoding="utf-8"))
    words: List[Dict] = []
    sents: List[Dict] = []
    if isinstance(data, dict):
        if isinstance(data.get("words"), list):
            words = data["words"]
        if isinstance(data.get("sentences"), list):
            sents = data["sentences"]
    elif isinstance(data, list) and data:
        first = data[0]
        if isinstance(first, dict) and ("raw" in first or "word" in first):
            words = data
        elif isinstance(first, dict) and "text" in first:
            sents = data
    return words, sents


def spoken_for_range(s0: float, s1: float, words: List[Dict], sents: List[Dict]) -> str:
    if words:
        toks = []
        for w in words:
            ws = float(w.get("start", w.get("s", 0.0)))
            if s0 - 0.10 <= ws < s1 - 0.03:
                tok = w.get("raw") or w.get("word") or w.get("text") or ""
                if tok:
                    toks.append(str(tok).strip())
        if toks:
            return " ".join(toks)
    if sents:
        parts = []
        for sn in sents:
            a = float(sn.get("start", sn.get("start_s", 0.0)))
            b = float(sn.get("end", sn.get("end_s", a)))
            ov = min(s1, b) - max(s0, a)
            if ov > 0.18:
                parts.append(str(sn.get("text", "")).strip())
        if parts:
            return " ".join(parts)
    return ""


def probe_media(path: pathlib.Path) -> Tuple[int, int, float]:
    if not path.exists():
        return 0, 0, 0.0
    if path.suffix.lower() in IMAGE_EXTS:
        try:
            with Image.open(path) as im:
                return im.width, im.height, 0.0
        except Exception:
            return 0, 0, 0.0
    cmd = [
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height",
        "-show_entries", "format=duration",
        "-of", "json", str(path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        return 0, 0, 0.0
    data = json.loads(res.stdout or "{}")
    st = (data.get("streams") or [{}])[0]
    fmt = data.get("format") or {}
    return int(st.get("width") or 0), int(st.get("height") or 0), float(fmt.get("duration") or 0.0)


def grab_frame(path: Optional[pathlib.Path], ts: float, tw: int, th: int, label: str = "") -> Image.Image:
    if not path or not path.exists():
        im = Image.new("RGB", (tw, th), (24, 18, 28))
        d = ImageDraw.Draw(im)
        d.text((14, th // 2 - 10), label or "NO RENDERED MEDIA YET", fill=(255, 160, 120), font=load_font(14, True))
        return im
    if path.suffix.lower() in IMAGE_EXTS:
        try:
            src = Image.open(path).convert("RGB")
            src.thumbnail((tw, th), Image.Resampling.LANCZOS)
            bg = Image.new("RGB", (tw, th), (10, 12, 18))
            bg.paste(src, ((tw - src.width) // 2, (th - src.height) // 2))
            return bg
        except Exception:
            pass
    vf = (
        f"scale={tw}:{th}:force_original_aspect_ratio=decrease,"
        f"pad={tw}:{th}:(ow-iw)/2:(oh-ih)/2:color=#0A0C12"
    )
    cmd = [
        "ffmpeg", "-v", "error",
        "-ss", f"{max(0.0, ts):.3f}",
        "-i", str(path),
        "-frames:v", "1",
        "-vf", vf,
        "-f", "image2pipe", "-vcodec", "png", "-",
    ]
    res = subprocess.run(cmd, capture_output=True)
    if res.returncode == 0 and res.stdout:
        try:
            return Image.open(io.BytesIO(res.stdout)).convert("RGB")
        except Exception:
            pass
    im = Image.new("RGB", (tw, th), (35, 16, 18))
    d = ImageDraw.Draw(im)
    d.text((12, th // 2 - 8), f"FRAME ERR @ {ts:.1f}s", fill=(255, 110, 110), font=load_font(13, True))
    return im


def normalize_shot(raw: Dict[str, Any], idx: int, lib: Dict[str, Any], words: List[Dict], sents: List[Dict]) -> Dict[str, Any]:
    sid = raw.get("sid", raw.get("idx", raw.get("id", idx)))
    s0 = float(raw.get("s0", raw.get("start_s", raw.get("start", raw.get("t0", 0.0)))))
    s1 = float(raw.get("s1", raw.get("end_s", raw.get("end", raw.get("t1", s0 + float(raw.get("dur_s", 3.0)))))))
    dur = max(0.1, round(s1 - s0, 3))
    kind = str(raw.get("kind") or ("image" if str(raw.get("src", "")).lower().endswith(tuple(IMAGE_EXTS)) else "broll"))
    clip_key = raw.get("clip") or raw.get("key") or raw.get("bg_clip") or raw.get("id") or ""
    desc = str(raw.get("desc") or raw.get("overlay") or raw.get("note") or "")

    # Resolve media path + seek offset ss
    media_path: Optional[pathlib.Path] = None
    ss = float(raw.get("ss", 0.0))
    speed = 1.0
    using_rendered = False

    if raw.get("rendered_3d") and os.path.exists(str(raw["rendered_3d"])):
        media_path = pathlib.Path(str(raw["rendered_3d"]))
        ss = 0.0
        using_rendered = True
    elif raw.get("src"):
        media_path = pathlib.Path(str(raw["src"]))
    elif clip_key and clip_key in lib:
        entry = lib[clip_key]
        if isinstance(entry, (list, tuple)) and entry:
            media_path = pathlib.Path(str(entry[0]))
            if len(entry) >= 2 and raw.get("ss") is None:
                ss = float(entry[1])
            if len(entry) >= 5:
                speed = float(entry[4]) or 1.0
        elif isinstance(entry, dict) and entry.get("path"):
            media_path = pathlib.Path(str(entry["path"]))
            ss = float(entry.get("ss", ss))

    spoken = str(raw.get("spoken") or "").strip()
    if not spoken:
        spoken = spoken_for_range(s0, s1, words, sents)
    if not spoken:
        spoken = "[SILENT / COLD-OPEN / HEADING / OUTRO]"

    return {
        "sid": sid,
        "s0": s0,
        "s1": s1,
        "dur": dur,
        "kind": kind,
        "clip_key": str(clip_key),
        "desc": desc,
        "media_path": media_path,
        "ss": ss,
        "speed": speed,
        "using_rendered": using_rendered,
        "spoken": spoken,
    }


def extract_shot_visuals(sh: Dict[str, Any], tw: int, th: int) -> Dict[str, Any]:
    mp: Optional[pathlib.Path] = sh["media_path"]
    w, h, mdur = probe_media(mp) if mp else (0, 0, 0.0)
    is_img = bool(mp and mp.suffix.lower() in IMAGE_EXTS)

    if is_img:
        f1 = grab_frame(mp, 0.0, tw, th)
        f2 = f1.copy()
        t1_lbl, t2_lbl = "STATIC IMG", "STATIC IMG"
    elif mp and mp.exists():
        span = sh["dur"] * sh["speed"]
        t_early = sh["ss"] + min(0.20 * span, max(0.0, mdur - sh["ss"] - 0.15))
        t_late = sh["ss"] + min(0.78 * span, max(0.0, mdur - sh["ss"] - 0.12))
        if mdur > 0.2:
            t_early = min(max(0.0, t_early), max(0.0, mdur - 0.10))
            t_late = min(max(0.0, t_late), max(0.0, mdur - 0.10))
        f1 = grab_frame(mp, t_early, tw, th)
        f2 = grab_frame(mp, t_late, tw, th)
        t1_lbl, t2_lbl = f"EARLY {t_early:.1f}s", f"LATE {t_late:.1f}s"
    else:
        f1 = grab_frame(None, 0.0, tw, th, f"{sh['kind'].upper()} (UNRENDERED)")
        f2 = grab_frame(None, 0.0, tw, th, sh["clip_key"] or "NO MEDIA")
        t1_lbl, t2_lbl = "EARLY", "LATE"

    sh["width"] = w
    sh["height"] = h
    sh["is_image"] = is_img
    sh["f1"] = f1
    sh["f2"] = f2
    sh["t1_lbl"] = t1_lbl
    sh["t2_lbl"] = t2_lbl
    return sh


def render_storyboard_pages(
    shots: List[Dict[str, Any]],
    out_dir: pathlib.Path,
    niche: str,
    rows_per_page: int,
    max_shot_sec: float,
) -> Tuple[List[pathlib.Path], Dict[str, Any]]:
    tw, th = 320, 180
    pad_x = 18
    row_h = 204
    row_gap = 12
    sheet_w = 1660

    f_banner = load_font(20, True)
    f_hdr = load_font(17, True)
    f_spoken = load_font(18, True)
    f_desc = load_font(14, False)
    f_badge = load_font(13, True)

    # Track repeated B-roll source files across the entire timeline
    seen_sources: Dict[str, int] = {}
    audit = {
        "total_shots": len(shots),
        "broll_shots": 0,
        "repeated_broll_shots": [],
        "long_broll_shots": [],
        "low_res_shots": [],
        "static_image_shots": [],
    }

    for sh in shots:
        flags = []
        is_broll = sh["kind"].lower() in ("broll", "video", "clip", "image")
        src_key = str(sh["media_path"]).lower() if sh["media_path"] else ""

        if is_broll:
            audit["broll_shots"] += 1
            if src_key:
                seen_sources[src_key] = seen_sources.get(src_key, 0) + 1
                if seen_sources[src_key] > 1:
                    flags.append(f"REPEATED CLIP (#{seen_sources[src_key]}x)")
                    audit["repeated_broll_shots"].append({"sid": sh["sid"], "clip": sh["clip_key"], "file": sh["media_path"].name})
            if sh["dur"] > max_shot_sec:
                flags.append(f"LONG SHOT ({sh['dur']:.1f}s > {max_shot_sec:.1f}s - SPLIT BEAT)")
                audit["long_broll_shots"].append({"sid": sh["sid"], "dur": sh["dur"]})

        if sh["width"] > 0 and sh["height"] > 0 and sh["height"] < 1080 and sh["width"] < 1080:
            flags.append(f"LOW RES ({sh['width']}x{sh['height']})")
            audit["low_res_shots"].append({"sid": sh["sid"], "res": f"{sh['width']}x{sh['height']}"})

        if sh["is_image"]:
            audit["static_image_shots"].append({"sid": sh["sid"], "clip": sh["clip_key"]})
            if niche == "travel":
                flags.append("BAN: STATIC IMAGE IN TRAVEL NICHE!")

        sh["flags"] = flags

    pages: List[pathlib.Path] = []
    total_pages = max(1, math.ceil(len(shots) / rows_per_page))

    for p_idx in range(total_pages):
        chunk = shots[p_idx * rows_per_page : (p_idx + 1) * rows_per_page]
        sheet_h = 56 + len(chunk) * (row_h + row_gap) + 14
        canvas = Image.new("RGB", (sheet_w, sheet_h), (11, 14, 20))
        draw = ImageDraw.Draw(canvas)

        # Page banner
        draw.rectangle([0, 0, sheet_w, 46], fill=(24, 29, 44))
        draw.text(
            (pad_x, 12),
            f"PRE-RENDER STORYBOARD MATCH QA  |  Page {p_idx + 1}/{total_pages}  |  Rate EVERY shot 1-10 vs SPOKEN words (Reject < 8/10)",
            fill=(242, 246, 255),
            font=f_banner,
        )

        y = 56
        for sh in chunk:
            has_flags = bool(sh["flags"])
            outline = (225, 72, 72) if has_flags else (46, 60, 84)
            draw.rounded_rectangle([pad_x, y, sheet_w - pad_x, y + row_h], radius=8, fill=(18, 22, 32), outline=outline, width=2)

            # Left: 2 frames side-by-side (Early + Late)
            x1 = pad_x + 12
            fy = y + 12
            canvas.paste(sh["f1"], (x1, fy))
            draw.rounded_rectangle([x1 + 6, fy + 6, x1 + 112, fy + 26], radius=4, fill=(8, 10, 16))
            draw.text((x1 + 11, fy + 8), sh["t1_lbl"], fill=(255, 224, 102), font=f_badge)

            x2 = x1 + tw + 10
            canvas.paste(sh["f2"], (x2, fy))
            draw.rounded_rectangle([x2 + 6, fy + 6, x2 + 112, fy + 26], radius=4, fill=(8, 10, 16))
            draw.text((x2 + 11, fy + 8), sh["t2_lbl"], fill=(130, 225, 255), font=f_badge)

            # Right: Shot metadata + EXACT SPOKEN WORDS + Flags
            tx = x2 + tw + 20
            res_str = f"{sh['width']}x{sh['height']}" if sh["width"] else "N/A"
            hdr = (
                f"SHOT #{sh['sid']}   |   {fmt_tc(sh['s0'])} -> {fmt_tc(sh['s1'])} ({sh['dur']:.2f}s)   |   "
                f"{sh['kind'].upper()}   |   {sh['clip_key']}  [{res_str}]"
            )
            kind_col = (102, 217, 255) if sh["kind"] == "broll" else (255, 196, 86)
            draw.text((tx, y + 12), hdr, fill=kind_col, font=f_hdr)

            # Spoken narration box
            draw.text((tx, y + 40), "SPOKEN:", fill=(120, 238, 162), font=f_badge)
            wrapped_spoken = textwrap.wrap(sh["spoken"], width=74)[:4]
            sy = y + 58
            for line in wrapped_spoken:
                draw.text((tx, sy), line, fill=(250, 252, 255), font=f_spoken)
                sy += 23

            # Plan description
            if sh["desc"]:
                desc_line = textwrap.shorten(f"PLAN: {sh['desc']}", width=104, placeholder="...")
                draw.text((tx, y + 154), desc_line, fill=(158, 172, 196), font=f_desc)

            # Warning flags bar (bottom right)
            if sh["flags"]:
                flag_txt = "  |  ".join(sh["flags"])
                draw.rounded_rectangle([tx, y + 174, sheet_w - pad_x - 14, y + 196], radius=4, fill=(115, 24, 28))
                draw.text((tx + 8, y + 177), f"! {flag_txt}", fill=(255, 232, 232), font=f_badge)
            else:
                draw.text((tx, y + 177), "AUTO CHECK: PASS  (Still verify visual semantic match >= 8/10 by eye!)", fill=(96, 178, 128), font=f_badge)

            y += row_h + row_gap

        out_path = out_dir / f"storyboard_qa_p{p_idx + 1:02d}.jpg"
        canvas.save(out_path, format="JPEG", quality=80, optimize=True)
        pages.append(out_path)

    return pages, audit


def main():
    ap = argparse.ArgumentParser(description="Generate Pre-Render Frame-vs-Narration Storyboard QA Proof Sheets.")
    ap.add_argument("--plan", required=True, help="Path to shot_plan.json or timeline.json")
    ap.add_argument("--words", default="", help="Optional path to vo_words.json / master_timeline.json / aligned_sentences.json")
    ap.add_argument("--out-dir", default="", help="Output folder for Storyboard QA PNGs")
    ap.add_argument("--niche", default="documentary", choices=["documentary", "travel", "general"], help="Video niche for auto-flagging rules")
    ap.add_argument("--rows-per-page", type=int, default=8, help="Shots per PNG page (default: 8)")
    ap.add_argument("--max-shot-sec", type=float, default=6.5, help="Flag B-roll shots longer than this (default: 6.5s)")
    ap.add_argument("--limit", type=int, default=0, help="Optional limit to first N shots for quick testing")
    ap.add_argument("--workers", type=int, default=4, help="Parallel FFmpeg workers (default: 4)")
    args = ap.parse_args()

    plan_path = pathlib.Path(args.plan).resolve()
    if not plan_path.exists():
        print(f"ERROR: plan file not found: {plan_path}", file=sys.stderr)
        sys.exit(1)

    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    raw_shots = plan.get("shots") if isinstance(plan, dict) else plan
    lib = plan.get("lib", {}) if isinstance(plan, dict) else {}
    if not raw_shots:
        print("ERROR: No 'shots' array found in plan JSON.", file=sys.stderr)
        sys.exit(1)

    if args.limit > 0:
        raw_shots = raw_shots[: args.limit]

    words, sents = load_words(args.words)
    out_dir = pathlib.Path(args.out_dir).resolve() if args.out_dir else (plan_path.parent / "qa_storyboard")
    out_dir.mkdir(parents=True, exist_ok=True)

    norm_shots = [normalize_shot(s, i, lib, words, sents) for i, s in enumerate(raw_shots)]
    print(f"Building Storyboard Match QA for {len(norm_shots)} shots (niche={args.niche})...")

    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.workers)) as ex:
        enriched = list(ex.map(lambda s: extract_shot_visuals(s, 320, 180), norm_shots))

    pages, audit = render_storyboard_pages(enriched, out_dir, args.niche, args.rows_per_page, args.max_shot_sec)

    summary_path = out_dir / "storyboard_audit_summary.json"
    summary_path.write_text(json.dumps(audit, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"DONE: Generated {len(pages)} Storyboard QA page(s) in {out_dir}")
    for p in pages:
        print(f"  PAGE: {p}")
    print(f"  AUDIT SUMMARY: {summary_path}")
    print(
        f"  FLAGS: repeated_broll={len(audit['repeated_broll_shots'])}, "
        f"long_broll={len(audit['long_broll_shots'])}, "
        f"low_res={len(audit['low_res_shots'])}, "
        f"static_images={len(audit['static_image_shots'])}"
    )


if __name__ == "__main__":
    main()
