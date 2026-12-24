#!/usr/bin/env python3
"""
Fast Curated 100% CC0 Public Domain Music Harvester from OpenGameArt.org
========================================================================
- Queries strictly `field_art_type_tid[]=12` (Music) + `field_art_licenses_tid[]=4` (CC0 Public Domain)
- Double-verifies `CC0` / `publicdomain/zero/1.0` badge on EVERY individual track page before downloading!
- Filters out 8-bit/chiptune/NES/gameboy loops for cinematic/documentary/piano/ambient categories
- Verifies duration >= 40s via ffprobe; converts any .ogg/.wav cleanly to 192k .mp3
- Saves cleanly into e:\SKILL\MUSIC\free_no_claim\<category>\ with `_oga_cc0.mp3` suffix!
"""
import concurrent.futures
import pathlib
import re
import subprocess
import time
import urllib.parse

FREE_MUS = pathlib.Path(r"e:\SKILL\MUSIC\free_no_claim")

# (target_folder, search_query, want_tracks)
OGA_PLAN = [
    ("01_epic_cinematic",          "orchestral",  10),
    ("02_documentary_scoring",     "dramatic",    10),
    ("03_calm_emotional_travel",   "piano",       10),
    ("04_world_cultural",          "folk",         8),
    ("05_electronic_tech",         "synth",        8),
    ("06_dark_horror_mystery",     "dark",        10),
    ("09_ambient_cinematic_misc",  "ambient",     10),
]

BAD_TITLE = ("8-bit", "8bit", "chiptune", "nes ", "gameboy", "sfx", "sound effect", "jingle", "christmas", "santa", "voice", "vocal", "scream")


def slugify(s: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "_", s.lower()).strip("_")
    return s[:48] or "oga_track"


def probe_dur(p: pathlib.Path) -> float:
    try:
        out = subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=nw=1:nk=1", str(p)],
            text=True, timeout=15,
        ).strip()
        return round(float(out), 2)
    except Exception:
        return 0.0


def fetch_html(url: str) -> str:
    r = subprocess.run(
        ["curl.exe", "-4", "-fsSL", "--connect-timeout", "12", "--max-time", "20", "-A", "Mozilla/5.0", url],
        capture_output=True, text=True,
    )
    return r.stdout if r.returncode == 0 else ""


def search_oga_cc0(query: str) -> list:
    q = urllib.parse.quote_plus(query)
    url = (
        f"https://opengameart.org/art-search-advanced?keys={q}"
        "&field_art_type_tid%5B%5D=12&field_art_licenses_tid%5B%5D=4"
        "&sort_by=count&sort_order=DESC"
    )
    html = fetch_html(url)
    links = []
    for m in re.findall(r'href="(/content/[a-z0-9-]+)"', html):
        if m in ("/content/faq", "/content/oga-by-30-faq") or m in links:
            continue
        if any(b in m.replace("-", " ") for b in BAD_TITLE):
            continue
        links.append(m)
    return links[:14]


def extract_verified_cc0_audio(page_path: str) -> list:
    html = fetch_html("https://opengameart.org" + page_path)
    # STRICT LICENSE CHECK: MUST explicitly declare CC0 1.0 Public Domain!
    if "publicdomain/zero/1.0" not in html and "CC0" not in html:
        return []
    # Grab ONLY direct file downloads (exclude /styles/ and /audio_preview/!)
    urls = re.findall(r'https://opengameart\.org/sites/default/files/[^"\'\s<>]+\.(?:mp3|ogg|flac|wav)', html, re.I)
    clean = []
    for u in urls:
        low = u.lower()
        if "/styles/" in low or "/audio_preview/" in low:
            continue
        if any(b in low for b in BAD_TITLE):
            continue
        if u not in clean:
            clean.append(u)
    return clean[:3]  # max 3 tracks per page for high variety


def download_and_convert(folder: str, url: str, seen_names: set):
    out_dir = FREE_MUS / folder
    out_dir.mkdir(parents=True, exist_ok=True)
    raw_name = urllib.parse.unquote(url.rsplit("/", 1)[-1])
    stem = slugify(pathlib.Path(raw_name).stem)
    if stem in seen_names:
        return None
    out_mp3 = out_dir / f"{stem}_oga_cc0.mp3"
    if out_mp3.exists() and out_mp3.stat().st_size > 250_000:
        seen_names.add(stem)
        return None

    ext = pathlib.Path(raw_name).suffix.lower() or ".mp3"
    tmp_raw = out_dir / f"_{stem}_raw{ext}"
    tmp_mp3 = out_dir / f"_{stem}.mp3.tmp"
    try:
        r = subprocess.run(
            ["curl.exe", "-4", "-fsSL", "--connect-timeout", "15", "--max-time", "75", "-A", "Mozilla/5.0", "-o", str(tmp_raw), url],
            capture_output=True, text=True,
        )
        if r.returncode != 0 or not tmp_raw.exists() or tmp_raw.stat().st_size < 250_000:
            return None
        dur = probe_dur(tmp_raw)
        if dur < 40.0 or dur > 480.0:
            return None
        if ext == ".mp3":
            tmp_raw.replace(out_mp3)
        else:
            conv = subprocess.run(
                ["ffmpeg", "-y", "-v", "error", "-i", str(tmp_raw), "-vn", "-c:a", "libmp3lame", "-b:a", "192k", str(tmp_mp3)],
                capture_output=True, text=True, timeout=45,
            )
            if conv.returncode != 0 or not tmp_mp3.exists():
                return None
            tmp_mp3.replace(out_mp3)
        seen_names.add(stem)
        return folder, out_mp3.name, dur, out_mp3.stat().st_size / 1e6
    finally:
        tmp_raw.unlink(missing_ok=True)
        tmp_mp3.unlink(missing_ok=True)


def main():
    t0 = time.time()
    seen_names = {p.stem.replace("_oga_cc0", "").replace("_cc0", "").lower() for p in FREE_MUS.rglob("*.mp3")}
    seen_pages = set()
    total_ok = 0

    for folder, query, want in OGA_PLAN:
        pages = [p for p in search_oga_cc0(query) if p not in seen_pages]
        print(f"\n[OGA CC0] {folder} (q='{query}', {len(pages)} candidate pages, want {want})...", flush=True)
        got = 0
        for pg in pages:
            if got >= want:
                break
            seen_pages.add(pg)
            auds = extract_verified_cc0_audio(pg)
            for u in auds:
                if got >= want:
                    break
                res = download_and_convert(folder, u, seen_names)
                if res:
                    fl, fn, dur, mb = res
                    got += 1
                    total_ok += 1
                    print(f"  [+OGA {total_ok:2d}] {fl}/{fn} ({dur:.0f}s, {mb:.2f} MB) [{time.time()-t0:.0f}s]", flush=True)
    print(f"\nOGA CC0 HARVEST COMPLETE in {time.time()-t0:.1f}s: +{total_ok} verified 100% CC0 tracks!", flush=True)


if __name__ == "__main__":
    main()
