---
name: yt-dlp
description: Download videos, specific timestamped clips, high-quality audio tracks, subtitles/transcripts, thumbnails, and metadata from YouTube and 1,000+ video platforms using the locally installed yt-dlp in E:/SKILL/yt-dlp. Use for sourcing B-roll, reference clips (e.g., for HyperFrames reverse-any-video), podcast audio, subtitles/SRT files, or video metadata for editing pipelines.
---

# yt-dlp (Local Installation)

- **Repository**: `E:/SKILL/yt-dlp` (`yt-dlp/yt-dlp`)
- **Executable**: `E:/SKILL/yt-dlp/.venv/Scripts/yt-dlp.exe`
- **FFmpeg integration**: Automatically uses system FFmpeg 9.0.2 on PATH for merging streams, cutting sections, and audio/video format conversion.

## Common Video Editing & Production Commands

### 1. Download Best Edit-Ready MP4 (H.264 + AAC)
```powershell
& "E:\SKILL\yt-dlp\.venv\Scripts\yt-dlp.exe" -f "bv*[vcodec^=avc1]+ba[acodec^=mp4a]/b[ext=mp4]/bv*+ba" --merge-output-format mp4 -o "%(title)s.%(ext)s" "<URL>"
```

### 2. Download Only a Specific Clip / Time Range (Fast B-Roll)
```powershell
& "E:\SKILL\yt-dlp\.venv\Scripts\yt-dlp.exe" --download-sections "*00:01:10-00:01:45" --force-keyframes-at-cuts -f "bv*+ba/b" --merge-output-format mp4 -o "clip.%(ext)s" "<URL>"
```

### 3. Extract Clean Audio Only (WAV for Mixing / MP3)
```powershell
& "E:\SKILL\yt-dlp\.venv\Scripts\yt-dlp.exe" -x --audio-format wav --audio-quality 0 -o "%(title)s.%(ext)s" "<URL>"
```

### 4. Fetch Subtitles / Transcripts Only (No Video Download)
```powershell
& "E:\SKILL\yt-dlp\.venv\Scripts\yt-dlp.exe" --skip-download --write-subs --write-auto-subs --sub-lang "en,ur" --convert-subs srt -o "%(title)s.%(ext)s" "<URL>"
```

### 5. Inspect Formats or Dump Metadata JSON
```powershell
& "E:\SKILL\yt-dlp\.venv\Scripts\yt-dlp.exe" -F "<URL>"
& "E:\SKILL\yt-dlp\.venv\Scripts\yt-dlp.exe" --dump-json --skip-download "<URL>"
```

### 6. Download Thumbnail Only
```powershell
& "E:\SKILL\yt-dlp\.venv\Scripts\yt-dlp.exe" --skip-download --write-thumbnail --convert-thumbnails png -o "%(title)s.%(ext)s" "<URL>"
```

## Notes
- Respect copyright and only download media you have permission to use (e.g. own uploads, Creative Commons/public-domain archive footage, or reference study).
- If a site requires JS signature solving on Windows, Node.js is already installed on PATH (`--js-runtimes node`).
