#!/usr/bin/env python3
"""
Visual-Match Engine Tool #1 — Eyes-Open 1-FPS Clip Filmstrip Indexer
=====================================================================
Extracts full-span timestamped frames across every video clip in a folder,
packs them into dark-studio contact sheet PNGs (with resolution, duration,
and bitrate warnings), and generates a starter `clip_visual_index.json`
template so the AI watches EVERY second of every clip BEFORE editing.

Requires ONLY Python 3.10+, FFmpeg/ffprobe, and Pillow (PIL).
Usage:
  python tools/index_clips.py --clips-dir projects/my_vid/clips --out-dir projects/my_vid/qa_clip_index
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
from typing import Dict, List, Optional, Tuple

from PIL import Image, ImageDraw, ImageFont

VIDEO_EXTS = {".mp4", ".mov", ".mkv", ".webm", ".m4v", ".avi"}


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


def probe_video(path: pathlib.Path) -> Dict:
    cmd = [
        "ffprobe", "-v", "error",
        "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate,bit_rate",
        "-show_entries", "format=duration,bit_rate,size",
        "-of", "json", str(path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        return {"error": res.stderr.strip()[:200], "width": 0, "height": 0, "duration": 0.0, "kbps": 0}
    data = json.loads(res.stdout or "{}")
    stream = (data.get("streams") or [{}])[0]
    fmt = data.get("format") or {}
    w = int(stream.get("width") or 0)
    h = int(stream.get("height") or 0)
    dur = float(fmt.get("duration") or 0.0)
    br = int(stream.get("bit_rate") or fmt.get("bit_rate") or 0)
    kbps = round(br / 1000) if br else (round((int(fmt.get("size") or 0) * 8) / max(dur, 0.1) / 1000))
    fps_str = stream.get("r_frame_rate") or "30/1"
    try:
        num, den = fps_str.split("/")
        fps = round(float(num) / max(float(den), 1.0), 2)
    except Exception:
        fps = 0.0
    return {"width": w, "height": h, "duration": round(dur, 3), "kbps": kbps, "fps": fps}


def extract_frame(path: pathlib.Path, ts: float, thumb_w: int, thumb_h: int) -> Image.Image:
    vf = (
        f"scale={thumb_w}:{thumb_h}:force_original_aspect_ratio=decrease,"
        f"pad={thumb_w}:{thumb_h}:(ow-iw)/2:(oh-ih)/2:color=#0B0E14"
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
    img = Image.new("RGB", (thumb_w, thumb_h), (28, 16, 20))
    d = ImageDraw.Draw(img)
    d.text((12, thumb_h // 2 - 8), f"READ ERR @ {ts:.1f}s", fill=(255, 110, 110), font=load_font(14, True))
    return img


def sample_timestamps(dur: float, fps: float, max_frames: int) -> List[float]:
    if dur <= 0.1:
        return [0.0]
    # Guarantee at least 4 samples across short clips (if >= 1.5s), capped at max_frames
    n = max(min(max_frames, max(4, int(round(dur * fps)))), 1)
    if dur < 1.5:
        n = min(3, max_frames)
    if n == 1:
        return [round(dur * 0.3, 2)]
    end_t = max(0.05, dur - 0.15)
    step = end_t / (n - 1) if n > 1 else 0.0
    return [round(min(end_t, i * step), 2) for i in range(n)]


def process_clip(path: pathlib.Path, fps: float, max_frames: int, thumb_w: int, thumb_h: int) -> Tuple[pathlib.Path, Dict, List[Tuple[float, Image.Image]]]:
    meta = probe_video(path)
    ts_list = sample_timestamps(meta["duration"], fps, max_frames)
    frames = []
    for ts in ts_list:
        frames.append((ts, extract_frame(path, ts, thumb_w, thumb_h)))
    return path, meta, frames


def render_sheets(
    items: List[Tuple[pathlib.Path, Dict, List[Tuple[float, Image.Image]]]],
    out_dir: pathlib.Path,
    cols: int,
    thumb_w: int,
    thumb_h: int,
    clips_per_sheet: int,
) -> List[pathlib.Path]:
    f_title = load_font(19, bold=True)
    f_meta = load_font(15, bold=False)
    f_badge = load_font(14, bold=True)
    f_warn = load_font(14, bold=True)

    pad_x = 18
    gap_x = 10
    gap_y = 10
    header_h = 44
    block_gap = 18
    sheet_w = pad_x * 2 + cols * thumb_w + (cols - 1) * gap_x

    written: List[pathlib.Path] = []
    total_pages = max(1, math.ceil(len(items) / clips_per_sheet))

    for page_idx in range(total_pages):
        chunk = items[page_idx * clips_per_sheet : (page_idx + 1) * clips_per_sheet]
        # Compute total sheet height dynamically
        total_h = 56  # top banner
        block_heights = []
        for _, _, frames in chunk:
            rows = max(1, math.ceil(len(frames) / cols))
            bh = header_h + rows * thumb_h + (rows - 1) * gap_y + 12
            block_heights.append(bh)
            total_h += bh + block_gap

        canvas = Image.new("RGB", (sheet_w, total_h), (12, 15, 22))
        draw = ImageDraw.Draw(canvas)

        # Top page banner
        draw.rectangle([0, 0, sheet_w, 46], fill=(22, 27, 40))
        draw.text(
            (pad_x, 12),
            f"EYES-OPEN CLIP VISUAL INDEX  |  Page {page_idx + 1}/{total_pages}  |  Inspect every frame BEFORE timeline planning",
            fill=(235, 240, 250),
            font=f_title,
        )

        y = 56
        for (path, meta, frames), bh in zip(chunk, block_heights):
            w, h, dur, kbps = meta["width"], meta["height"], meta["duration"], meta["kbps"]
            low_res = (h < 1080 and w < 1080)
            low_br = (kbps > 0 and kbps < 1800)
            border_col = (220, 68, 68) if (low_res or low_br) else (46, 62, 88)

            # Block container
            draw.rounded_rectangle([pad_x - 6, y, sheet_w - pad_x + 6, y + bh], radius=8, fill=(18, 22, 32), outline=border_col, width=2)

            # Header text
            status_tag = "REJECT: LOW-RES (<1080p)" if low_res else ("WARN: LOW BITRATE" if low_br else "HD/4K OK")
            status_col = (255, 95, 95) if low_res else ((255, 196, 70) if low_br else (72, 224, 145))
            rel_name = path.name
            draw.text((pad_x + 4, y + 10), f"{rel_name}", fill=(255, 255, 255), font=f_title)
            meta_str = f"{w}x{h}  •  {dur:.2f}s  •  {kbps} kbps  •  {meta.get('fps', 0)} fps"
            draw.text((pad_x + 420, y + 13), meta_str, fill=(175, 188, 210), font=f_meta)
            draw.text((sheet_w - pad_x - 230, y + 13), status_tag, fill=status_col, font=f_warn)

            fy0 = y + header_h
            for fi, (ts, im) in enumerate(frames):
                r = fi // cols
                c = fi % cols
                fx = pad_x + c * (thumb_w + gap_x)
                fy = fy0 + r * (thumb_h + gap_y)
                canvas.paste(im, (fx, fy))
                # Timestamp pill on top-left
                pill_txt = f"t={ts:.2f}s"
                draw.rounded_rectangle([fx + 6, fy + 6, fx + 92, fy + 28], radius=4, fill=(8, 10, 16))
                draw.text((fx + 12, fy + 9), pill_txt, fill=(255, 222, 89), font=f_badge)

            y += bh + block_gap

        out_path = out_dir / f"clip_index_sheet_{page_idx + 1:02d}.jpg"
        canvas.save(out_path, format="JPEG", quality=80, optimize=True)
        written.append(out_path)

    return written


def main():
    ap = argparse.ArgumentParser(description="Generate Eyes-Open 1-FPS clip filmstrip sheets + index template.")
    ap.add_argument("--clips-dir", required=True, help="Folder containing downloaded raw video clips")
    ap.add_argument("--out-dir", default="", help="Output folder for PNG sheets and JSON template")
    ap.add_argument("--fps", type=float, default=1.0, help="Target frame sample rate (default: 1.0 fps)")
    ap.add_argument("--max-frames", type=int, default=8, help="Max frames extracted per clip (default: 8)")
    ap.add_argument("--cols", type=int, default=4, help="Thumbnails per row (default: 4)")
    ap.add_argument("--thumb-w", type=int, default=384, help="Thumbnail width px (default: 384)")
    ap.add_argument("--clips-per-sheet", type=int, default=4, help="Clips per PNG sheet (default: 4)")
    ap.add_argument("--workers", type=int, default=4, help="Parallel FFmpeg workers (default: 4)")
    args = ap.parse_args()

    clips_dir = pathlib.Path(args.clips_dir).resolve()
    if not clips_dir.exists():
        print(f"ERROR: clips-dir not found: {clips_dir}", file=sys.stderr)
        sys.exit(1)

    out_dir = pathlib.Path(args.out_dir).resolve() if args.out_dir else (clips_dir.parent / "qa_clip_index")
    out_dir.mkdir(parents=True, exist_ok=True)

    clip_files = sorted([p for p in clips_dir.iterdir() if p.is_file() and p.suffix.lower() in VIDEO_EXTS])
    if not clip_files:
        print(f"ERROR: No video files found in {clips_dir}", file=sys.stderr)
        sys.exit(1)

    thumb_h = int(round(args.thumb_w * 9 / 16))
    print(f"Indexing {len(clip_files)} clips from {clips_dir} ({args.fps} fps, max {args.max_frames} frames/clip)...")

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.workers)) as ex:
        futs = [ex.submit(process_clip, p, args.fps, args.max_frames, args.thumb_w, thumb_h) for p in clip_files]
        for fut in futs:
            results.append(fut.result())

    sheets = render_sheets(results, out_dir, args.cols, args.thumb_w, thumb_h, args.clips_per_sheet)

    # Write starter visual index template for AI to populate after inspecting the sheets
    template = {}
    low_res_count = 0
    for path, meta, frames in results:
        is_low = (meta["height"] < 1080 and meta["width"] < 1080)
        if is_low:
            low_res_count += 1
        template[path.stem] = {
            "file": str(path),
            "width": meta["width"],
            "height": meta["height"],
            "duration": meta["duration"],
            "kbps": meta["kbps"],
            "sampled_ts": [ts for ts, _ in frames],
            "quality_ok": not is_low,
            "has_vlogger_or_watermark": False,
            "clean_segments": [
                {
                    "start": 0.0,
                    "end": meta["duration"],
                    "shows": "INSPECT SHEET AND DESCRIBE EXACT SUBJECT/ACTION/LOCATION",
                    "avoid_notes": "",
                }
            ],
        }

    tpl_path = out_dir / "clip_visual_index_template.json"
    tpl_path.write_text(json.dumps(template, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"DONE: Generated {len(sheets)} contact sheet(s) in {out_dir}")
    for s in sheets:
        print(f"  SHEET: {s}")
    print(f"  INDEX TEMPLATE: {tpl_path}")
    if low_res_count:
        print(f"  WARNING: {low_res_count} clip(s) are below 1080p — marked RED on sheets!")


if __name__ == "__main__":
    main()
