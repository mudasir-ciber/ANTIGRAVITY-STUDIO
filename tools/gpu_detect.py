#!/usr/bin/env python3
"""
GPU Render Detector (e:\\SKILL\\tools\\gpu_detect.py)
====================================================
Auto-detects the fastest WORKING hardware H.264 encoder on this PC by actually
test-encoding a 1-second 1080p clip (not just listing encoders), then prints the
exact FFmpeg args + Chrome ANGLE mode to use. Results are cached in
e:\\SKILL\\tools\\gpu_profile.json.

Priority: NVIDIA (h264_nvenc) > AMD (h264_amf) > Intel (h264_qsv) > CPU (libx264)

Usage:
  python tools/gpu_detect.py            # detect (uses cache if present)
  python tools/gpu_detect.py --refresh  # force re-detect

In Python render scripts:
  from gpu_detect import get_profile
  P = get_profile()
  cmd += P["ffmpeg_video_args"]          # replaces -c:v libx264 -preset fast -crf 15
  # pix_fmt is already included; keep -profile/-level/-r/-video_track_timescale as before
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "gpu_profile.json")

# Quality-matched settings (verified SSIM >= 0.99 vs libx264 crf 15 on Intel UHD 620)
CANDIDATES = [
    ("nvidia", "h264_nvenc", ["-c:v", "h264_nvenc", "-preset", "p7", "-tune", "hq", "-rc", "vbr", "-cq", "17", "-b:v", "0", "-pix_fmt", "yuv420p"]),
    ("amd",    "h264_amf",   ["-c:v", "h264_amf", "-quality", "quality", "-rc", "cqp", "-qp_i", "16", "-qp_p", "18", "-qp_b", "20", "-pix_fmt", "yuv420p"]),
    ("intel",  "h264_qsv",   ["-c:v", "h264_qsv", "-preset", "veryslow", "-global_quality", "16", "-pix_fmt", "nv12"]),
]
CPU_ARGS = ["-c:v", "libx264", "-preset", "fast", "-crf", "15", "-pix_fmt", "yuv420p"]


def _gpu_names():
    try:
        out = subprocess.check_output(
            ["powershell", "-NoProfile", "-Command",
             "(Get-CimInstance Win32_VideoController).Name"],
            text=True, timeout=20)
        return [l.strip() for l in out.splitlines() if l.strip()]
    except Exception:
        return []


def _test_encoder(args):
    cmd = ["ffmpeg", "-hide_banner", "-v", "error", "-f", "lavfi",
           "-i", "testsrc2=s=1920x1080:r=30:d=1"] + args + ["-frames:v", "30", "-f", "null", "-"]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        return r.returncode == 0
    except Exception:
        return False


def detect():
    names = _gpu_names()
    prof = {"gpus": names, "vendor": "cpu", "encoder": "libx264",
            "ffmpeg_video_args": CPU_ARGS, "chrome_gl": "swiftshader"}
    for vendor, enc, args in CANDIDATES:
        if _test_encoder(args):
            prof.update(vendor=vendor, encoder=enc, ffmpeg_video_args=args)
            break
    # Chrome ANGLE d3d11 works on any DirectX11 GPU (Intel/AMD/NVIDIA)
    if names and any(k in " ".join(names).lower() for k in ("intel", "amd", "radeon", "nvidia", "geforce", "rtx", "quadro", "arc")):
        prof["chrome_gl"] = "d3d11"
    with open(CACHE, "w", encoding="utf-8") as f:
        json.dump(prof, f, indent=2)
    return prof


def get_profile(refresh=False):
    if not refresh and os.path.exists(CACHE):
        try:
            return json.load(open(CACHE, encoding="utf-8"))
        except Exception:
            pass
    return detect()


if __name__ == "__main__":
    p = get_profile(refresh="--refresh" in sys.argv)
    print(f"GPUs        : {', '.join(p['gpus']) or 'unknown'}")
    print(f"Vendor      : {p['vendor'].upper()}")
    print(f"FFmpeg      : {' '.join(p['ffmpeg_video_args'])}")
    print(f"Chrome ANGLE: --gl {p['chrome_gl']}")
    print(f"Cache       : {CACHE}")
