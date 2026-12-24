---
name: demucs-vocals
description: Isolate clean human speech/vocals and strip copyrighted background/TV music from any real-voice interview, podcast, news, or broadcast clip using locally installed Meta Research Demucs (htdemucs, CPU-only) in E:/SKILL/demucs. Use whenever a real-voice clip contains background music underneath the speaker to eliminate YouTube Content ID copyright claims.
---

# Demucs Vocal Isolation (Copyright Shield)

- **Repository:** `e:\SKILL\demucs` (Meta Research `facebookresearch/demucs`, v4 `htdemucs`)
- **Python Environment:** `e:\SKILL\demucs\.venv\Scripts\python.exe` (lightweight CPU-only PyTorch + `soundfile`)
- **Reusable Tool:** `e:\SKILL\tools\isolate_vocals.py`

## Quick Usage
Strip background TV/copyrighted music from any video or audio clip (or a surgical time slice):

```powershell
e:\SKILL\demucs\.venv\Scripts\python.exe e:\SKILL\tools\isolate_vocals.py `
  --in "path\to\interview_clip.mp4" `
  --out "path\to\clean_vocals.wav" `
  --ss 10.5 --t 7.5
```

## Best Practices
- Always pass `--ss` and `--t` so Demucs only processes the exact `3–10s` real-voice excerpt (takes ~4–8 seconds on CPU!).
- Mix the isolated `clean_vocals.wav` cleanly over licensed instrumental music from `e:\SKILL\MUSIC\` so zero third-party copyrighted background music survives into the final master!
