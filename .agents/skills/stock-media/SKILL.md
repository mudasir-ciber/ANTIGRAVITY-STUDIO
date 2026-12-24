---
name: stock-media
description: Search and download 100% copyright-free 1080p/4K stock B-roll videos (Pixabay, Coverr, Vecteezy & NASA Public Domain), editorial HD photographs (Unsplash, Pixabay, Vecteezy & NASA), and transparent PNG cutouts & vectors (Vecteezy) using local API keys stored safely in E:/SKILL/.env via E:/SKILL/tools/stock_media.py. Use whenever a video needs clean cinematic B-roll, photography, transparent PNG cutouts, vectors, or space/science footage (horizontal 16:9 or vertical 9:16) with zero copyright risk and zero TV logos.
---

# Royalty-Free & Public-Domain Stock Media Engine (Pixabay + Coverr + Vecteezy + Unsplash + NASA)

- **Tool:** `e:\SKILL\tools\stock_media.py` (uses `e:\SKILL\lemo-opuscar\.venv\Scripts\python.exe`)
- **Credentials:** Loaded automatically from `e:\SKILL\.env` (`PIXABAY_API_KEY`, `COVERR_API_KEY`, `VECTEEZY_SECRET_KEY`, `VECTEEZY_ACCOUNT_ID`, `UNSPLASH_ACCESS_KEY`, `NASA_API_KEY`). **NEVER print or expose `.env` contents.**

## Quick Usage
```powershell
# Pixabay 1080p/2.5K stock video B-roll (horizontal 16:9 or vertical 9:16)
e:\SKILL\lemo-opuscar\.venv\Scripts\python.exe e:\SKILL\tools\stock_media.py `
  --source pixabay-video --query "night city lights" --orientation horizontal --limit 5 --download-dir "path\to\broll"

# Coverr 4K/1080p cinema stock video B-roll (horizontal 16:9 or vertical 9:16)
e:\SKILL\lemo-opuscar\.venv\Scripts\python.exe e:\SKILL\tools\stock_media.py `
  --source coverr-video --query "city night" --orientation horizontal --limit 5 --download-dir "path\to\broll"

# Vecteezy 4K/1080p stock video, HD photos, transparent PNG cutouts & vectors
e:\SKILL\lemo-opuscar\.venv\Scripts\python.exe e:\SKILL\tools\stock_media.py `
  --source vecteezy-video --query "city night" --orientation horizontal --limit 5 --download-dir "path\to\broll"
e:\SKILL\lemo-opuscar\.venv\Scripts\python.exe e:\SKILL\tools\stock_media.py `
  --source vecteezy-png --query "gold trophy" --limit 5 --download-dir "path\to\pngs"

# Unsplash 4K-6K HD editorial photography (landscape, portrait, or squarish)
e:\SKILL\lemo-opuscar\.venv\Scripts\python.exe e:\SKILL\tools\stock_media.py `
  --source unsplash --query "dark corporate boardroom" --orientation landscape --limit 5 --download-dir "path\to\photos"

# NASA 100% Public-Domain Space, Earth-Orbit, Rockets & Astronomy (Zero Copyright!)
e:\SKILL\lemo-opuscar\.venv\Scripts\python.exe e:\SKILL\tools\stock_media.py `
  --source nasa-video --query "earth from space iss" --limit 5 --download-dir "path\to\broll"
```
