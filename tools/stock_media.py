"""
Reusable Copyright-Free Stock Media Fetcher (Pixabay + Coverr 4K + Unsplash + NASA Public Domain + Vecteezy 4K/PNG/Vector).
Reads PIXABAY_API_KEY, COVERR_API_KEY, UNSPLASH_ACCESS_KEY, NASA_API_KEY, VECTEEZY_SECRET_KEY, and VECTEEZY_ACCOUNT_ID safely from e:\SKILL\.env.

Usage:
  e:\SKILL\lemo-opuscar\.venv\Scripts\python.exe e:\SKILL\tools\stock_media.py \
      --source pixabay-video --query "night city skyline" --orientation horizontal --limit 5 --download-dir out_dir
  e:\SKILL\lemo-opuscar\.venv\Scripts\python.exe e:\SKILL\tools\stock_media.py \
      --source coverr-video --query "city night" --orientation horizontal --limit 5 --download-dir out_dir
  e:\SKILL\lemo-opuscar\.venv\Scripts\python.exe e:\SKILL\tools\stock_media.py \
      --source vecteezy-video --query "city night" --orientation horizontal --limit 5 --download-dir out_dir
  e:\SKILL\lemo-opuscar\.venv\Scripts\python.exe e:\SKILL\tools\stock_media.py \
      --source vecteezy-png --query "gold trophy" --limit 5 --download-dir out_dir
  e:\SKILL\lemo-opuscar\.venv\Scripts\python.exe e:\SKILL\tools\stock_media.py \
      --source unsplash --query "luxury boardroom dark" --orientation landscape --limit 5 --download-dir out_dir
  e:\SKILL\lemo-opuscar\.venv\Scripts\python.exe e:\SKILL\tools\stock_media.py \
      --source nasa-video --query "earth orbit space" --limit 5 --download-dir out_dir
"""
import argparse, json, os, pathlib, subprocess, urllib.parse

ENV_PATH = pathlib.Path(r"e:\SKILL\.env")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"


def load_env(path: pathlib.Path = ENV_PATH) -> dict:
    env = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if not s or s.startswith("#") or "=" not in s:
                continue
            k, v = s.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    return env


def curl_json(url: str, headers: list = None) -> dict:
    cmd = ["curl.exe", "-4", "-s", "-L", "--max-time", "30", "-A", UA]
    for h in (headers or []):
        cmd += ["-H", h]
    cmd.append(url)
    try:
        raw = subprocess.check_output(cmd, stderr=subprocess.DEVNULL).decode("utf-8", errors="ignore")
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"HTTP fetch failed (curl exit {e.returncode})") from None
    return json.loads(raw)


def curl_download(url: str, dst: pathlib.Path):
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["curl.exe", "-4", "-s", "-L", "--fail", "--retry", "2", "--max-time", "180", "-A", UA, "-o", str(dst), url], check=True)


def search_pixabay_video(key: str, query: str, limit: int = 5, orientation: str = "horizontal"):
    q = urllib.parse.quote(query)
    url = f"https://pixabay.com/api/videos/?key={key}&q={q}&per_page={max(3, min(20, limit * 2))}&safesearch=true"
    data = curl_json(url)
    results = []
    for h in data.get("hits", []):
        vids = h.get("videos", {})
        # Prefer large (1920x1080) or medium (1280x720)
        best = vids.get("large") or vids.get("medium") or vids.get("small")
        if not best or not best.get("url"):
            continue
        w, ht = int(best.get("width", 0)), int(best.get("height", 0))
        if orientation == "horizontal" and w < ht:
            continue
        if orientation == "vertical" and ht < w:
            continue
        results.append({
            "id": h["id"], "tags": h.get("tags", ""), "duration": h.get("duration", 0),
            "width": w, "height": ht, "url": best["url"], "ext": ".mp4"
        })
        if len(results) >= limit:
            break
    return data.get("totalHits", 0), results


def search_pixabay_photo(key: str, query: str, limit: int = 5, orientation: str = "horizontal"):
    q = urllib.parse.quote(query)
    ori = "horizontal" if orientation in ("horizontal", "landscape") else ("vertical" if orientation in ("vertical", "portrait") else "all")
    url = f"https://pixabay.com/api/?key={key}&q={q}&image_type=photo&orientation={ori}&per_page={max(3, min(20, limit))}&safesearch=true"
    data = curl_json(url)
    results = []
    for h in data.get("hits", [])[:limit]:
        results.append({
            "id": h["id"], "tags": h.get("tags", ""),
            "width": h.get("imageWidth", 0), "height": h.get("imageHeight", 0),
            "url": h.get("largeImageURL") or h.get("webformatURL"), "ext": ".jpg"
        })
    return data.get("totalHits", 0), results


def search_coverr_video(api_key: str, query: str, limit: int = 5, orientation: str = "horizontal"):
    q = urllib.parse.quote(query)
    flt = "&filter=is_vertical:true" if orientation in ("vertical", "portrait") else ""
    url = f"https://api.coverr.co/videos?query={q}&urls=true&page_size={max(5, min(25, limit * 2))}{flt}"
    data = curl_json(url, headers=[f"Authorization: Bearer {api_key}"])
    vids = data.get("videos") or data.get("hits") or []
    if isinstance(vids, int):
        vids = data.get("videos", [])
    results = []
    for h in vids:
        urls = h.get("urls") or {}
        mp4 = urls.get("mp4_download") or urls.get("mp4") or urls.get("mp4_preview")
        if not mp4:
            continue
        is_v = bool(h.get("is_vertical", False))
        if orientation in ("horizontal", "landscape") and is_v:
            continue
        if orientation in ("vertical", "portrait") and not is_v:
            continue
        w = int(h.get("max_width") or (1080 if is_v else 1920))
        ht = int(h.get("max_height") or (1920 if is_v else 1080))
        results.append({
            "id": h.get("id", ""), "tags": h.get("title") or h.get("description") or "",
            "duration": h.get("duration", 0), "width": w, "height": ht,
            "url": mp4, "ext": ".mp4"
        })
        if len(results) >= limit:
            break
    total = data.get("hits") if isinstance(data.get("hits"), int) else data.get("total", len(results))
    return total, results


def search_unsplash(access_key: str, query: str, limit: int = 5, orientation: str = "landscape"):
    q = urllib.parse.quote(query)
    ori_map = {"horizontal": "landscape", "landscape": "landscape", "vertical": "portrait", "portrait": "portrait", "square": "squarish", "squarish": "squarish"}
    ori = ori_map.get(orientation, "landscape")
    url = f"https://api.unsplash.com/search/photos?query={q}&orientation={ori}&per_page={max(1, min(20, limit))}"
    data = curl_json(url, headers=[f"Authorization: Client-ID {access_key}", "Accept-Version: v1"])
    results = []
    for h in data.get("results", [])[:limit]:
        urls = h.get("urls", {})
        results.append({
            "id": h["id"], "desc": (h.get("alt_description") or h.get("description") or "")[:70],
            "width": h.get("width", 0), "height": h.get("height", 0),
            "photographer": (h.get("user") or {}).get("name", ""),
            "url": urls.get("regular") or urls.get("full"), "ext": ".jpg"
        })
    return data.get("total", 0), results


def search_nasa_media(query: str, media_type: str = "video", limit: int = 5):
    q = urllib.parse.quote(query)
    url = f"https://images-api.nasa.gov/search?q={q}&media_type={media_type}&page_size={max(5, min(20, limit * 2))}"
    data = curl_json(url)
    col = data.get("collection") or {}
    items_raw = col.get("items") or []
    total = (col.get("metadata") or {}).get("total_hits", len(items_raw))
    results = []
    for it in items_raw:
        meta = (it.get("data") or [{}])[0]
        nasa_id = meta.get("nasa_id", "")
        href = it.get("href", "")
        if not nasa_id or not href:
            continue
        try:
            assets = curl_json(href)
        except Exception:
            continue
        chosen = None
        if media_type == "video":
            for pref in ("~orig.mp4", "~large.mp4", "~medium.mp4", ".mp4"):
                chosen = next((u for u in assets if u.lower().endswith(pref)), None)
                if chosen:
                    break
            ext = ".mp4"
        else:
            for pref in ("~orig.jpg", "~large.jpg", "~medium.jpg", ".jpg", ".png"):
                chosen = next((u for u in assets if u.lower().endswith(pref)), None)
                if chosen:
                    break
            ext = ".jpg"
        if not chosen:
            continue
        results.append({
            "id": nasa_id,
            "tags": (meta.get("title") or "")[:70],
            "width": 1920 if media_type == "video" else 0,
            "height": 1080 if media_type == "video" else 0,
            "url": chosen.replace(" ", "%20"),
            "ext": ext,
        })
        if len(results) >= limit:
            break
    return total, results


def fetch_nasa_apod(api_key: str, count: int = 1):
    # Use single-day endpoint when count==1 (much faster than random count scan on NASA servers!)
    q = f"&count={min(5, count)}" if count > 1 else ""
    url = f"https://api.nasa.gov/planetary/apod?api_key={api_key}{q}"
    data = curl_json(url)
    if isinstance(data, dict):
        data = [data]
    results = []
    for h in data:
        u = h.get("hdurl") or h.get("url")
        if not u:
            continue
        results.append({
            "id": h.get("date", "apod"),
            "tags": f"[{h.get('media_type','image')}] {(h.get('title') or '')[:60]}",
            "width": 0, "height": 0,
            "url": u, "ext": ".jpg",
        })
    return len(results), results


def search_vecteezy(secret_key: str, account_id: str, query: str, content_type: str = "video", limit: int = 5, orientation: str = "horizontal"):
    q = urllib.parse.quote(query)
    ori_param = ""
    if content_type in ("video", "photo"):
        if orientation in ("horizontal", "landscape"):
            ori_param = "&orientation=horizontal"
        elif orientation in ("vertical", "portrait"):
            ori_param = "&orientation=vertical"
        elif orientation in ("square", "squarish"):
            ori_param = "&orientation=square"
    url = f"https://api.vecteezy.com/v2/{account_id}/resources?term={q}&content_type={content_type}&per_page={max(3, min(25, limit))}{ori_param}"
    headers = [f"Authorization: Bearer {secret_key}", "Accept: application/json"]
    data = curl_json(url, headers=headers)
    total = data.get("total_resources", 0)
    ext_map = {"video": ".mp4", "photo": ".jpg", "png": ".png", "vector": ".zip"}
    results = []
    for r in (data.get("resources") or [])[:limit]:
        meta = r.get("file_metadata") or {}
        sizes = meta.get("available_download_sizes") or []
        best_sz = next((s for s in sizes if s.get("id") in ("original", "x-large", "medium")), sizes[0] if sizes else {})
        w = int(best_sz.get("width") or (r.get("dimensions") or {}).get("width") or 0)
        ht = int(best_sz.get("height") or (r.get("dimensions") or {}).get("height") or 0)
        results.append({
            "id": r["id"],
            "tags": (r.get("title") or "")[:70],
            "width": w, "height": ht,
            "download_api": f"https://api.vecteezy.com/v2/{account_id}/resources/{r['id']}/download",
            "download_headers": headers,
            "url": r.get("preview_url") or r.get("thumbnail_2x_url") or "",
            "ext": ext_map.get(content_type, ".bin"),
        })
    return total, results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--source",
        choices=[
            "pixabay-video", "pixabay-photo", "coverr-video", "unsplash",
            "nasa-video", "nasa-photo", "nasa-apod",
            "vecteezy-video", "vecteezy-photo", "vecteezy-png", "vecteezy-vector",
        ],
        required=True,
    )
    ap.add_argument("--query", default="space")
    ap.add_argument("--orientation", default="horizontal")
    ap.add_argument("--limit", type=int, default=5)
    ap.add_argument("--download-dir", default=None)
    args = ap.parse_args()

    env = load_env()
    if args.source.startswith("pixabay"):
        key = env.get("PIXABAY_API_KEY") or os.environ.get("PIXABAY_API_KEY")
        assert key, "PIXABAY_API_KEY missing in e:\\SKILL\\.env"
        if args.source == "pixabay-video":
            tot, items = search_pixabay_video(key, args.query, args.limit, args.orientation)
        else:
            tot, items = search_pixabay_photo(key, args.query, args.limit, args.orientation)
    elif args.source == "coverr-video":
        key = env.get("COVERR_API_KEY") or os.environ.get("COVERR_API_KEY")
        assert key, "COVERR_API_KEY missing in e:\\SKILL\\.env"
        tot, items = search_coverr_video(key, args.query, args.limit, args.orientation)
    elif args.source.startswith("vecteezy-"):
        key = env.get("VECTEEZY_SECRET_KEY") or os.environ.get("VECTEEZY_SECRET_KEY")
        acc = env.get("VECTEEZY_ACCOUNT_ID") or os.environ.get("VECTEEZY_ACCOUNT_ID")
        assert key and acc, "VECTEEZY_SECRET_KEY / VECTEEZY_ACCOUNT_ID missing in e:\\SKILL\\.env"
        ctype = args.source.split("-", 1)[1]
        tot, items = search_vecteezy(key, acc, args.query, ctype, args.limit, args.orientation)
    elif args.source == "nasa-video":
        tot, items = search_nasa_media(args.query, "video", args.limit)
    elif args.source == "nasa-photo":
        tot, items = search_nasa_media(args.query, "image", args.limit)
    elif args.source == "nasa-apod":
        key = env.get("NASA_API_KEY") or os.environ.get("NASA_API_KEY")
        assert key, "NASA_API_KEY missing in e:\\SKILL\\.env"
        tot, items = fetch_nasa_apod(key, args.limit)
    else:
        key = env.get("UNSPLASH_ACCESS_KEY") or os.environ.get("UNSPLASH_ACCESS_KEY")
        assert key, "UNSPLASH_ACCESS_KEY missing in e:\\SKILL\\.env"
        tot, items = search_unsplash(key, args.query, args.limit, args.orientation)

    print(f"[{args.source.upper()}] query={args.query!r} | total={tot} | returned={len(items)}")
    for idx, it in enumerate(items):
        meta = it.get("tags") or it.get("desc") or ""
        print(f"  {idx+1}. id={it['id']} | {it['width']}x{it['height']} | {meta[:60]}")
        if args.download_dir:
            dl_url = it["url"]
            if it.get("download_api"):
                resp = curl_json(it["download_api"], headers=it.get("download_headers"))
                dl_url = resp.get("url") or dl_url
            dst = pathlib.Path(args.download_dir) / f"{args.source.replace('-', '_')}_{it['id']}{it['ext']}"
            curl_download(dl_url, dst)
            print(f"     -> saved {dst.name} ({dst.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
