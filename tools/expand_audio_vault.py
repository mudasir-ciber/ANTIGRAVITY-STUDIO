"""
All-Niche Pro Studio Audio Vault Expander (Epidemic Sound MCP -> Local Vault + Catalogs)
Expands Mudasir's global vault to cover ALL YouTube documentary & explainer niches:
  - MUSIC: +8 genres (05..12) x 5 strictly instrumental tracks = +40 full MP3 tracks (56 total)
  - SFX:   +8 packs  (13..20) x ~13 real studio WAVs         = +104 WAV SFX (258+ total)
Deduplicates strictly across ALL existing files by 6-char Epidemic ID suffix!
"""
import argparse, concurrent.futures, json, pathlib, re, socket, subprocess, sys, threading, time, urllib.request
socket.setdefaulttimeout(25)
CLI_LOCK = threading.Lock()

sys.path.insert(0, r"e:\SKILL")
from epidemic_cli import EpidemicClient

SFX_ROOT = pathlib.Path(r"e:\SKILL\SFX")
MUS_ROOT = pathlib.Path(r"e:\SKILL\MUSIC")
EP_SFX   = SFX_ROOT / "epidemic"
EP_MUS   = MUS_ROOT / "epidemic"

BANNED_WORDS = ("christmas", "santa", "jingle", "xmas", "holiday", "sleigh", "reindeer", "carol", "halloween")

MUSIC_PLAN = [
    ("05_finance_business_luxury", [
        ("minimal luxury corporate modern bass", 2),
        ("wall street business documentary sleek beat", 2),
        ("stylish modern success minimal house", 2),
    ], 5),
    ("06_true_crime_dark_mystery", [
        ("true crime dark suspense investigation piano", 2),
        ("eerie dark mystery cello drone thriller", 2),
        ("cold case detective dark underscore", 2),
    ], 5),
    ("07_science_ai_futuristic", [
        ("science documentary synth arpeggio futuristic", 2),
        ("artificial intelligence technology ambient pulse", 2),
    ], 4),
    ("08_history_geopolitics_war", [
        ("history documentary orchestral strings tension", 2),
        ("geopolitics war documentary percussion dramatic", 2),
    ], 3),
    ("09_lofi_chill_explainer", [
        ("lofi chill study smooth rhodes beat", 2),
        ("calm storytelling chill hip hop underscore", 2),
    ], 3),
    ("10_sports_adrenaline_action", [
        ("sports action energetic driving beat", 2),
        ("adrenaline workout motivation trap percussion", 2),
    ], 3),
    ("11_epic_cinematic_climax", [
        ("epic cinematic trailer triumphant orchestral", 2),
        ("inspirational orchestral climax soaring strings", 2),
    ], 3),
    ("12_comedy_quirky_upbeat", [
        ("quirky pizzicato playful comedy documentary", 2),
        ("upbeat quirky marimba fun explainer groove", 2),
    ], 3),
]

# Each entry: (folder_name, [(search_term, want_count, max_ms), ...])
SFX_PLAN = [
    ("13_finance_money_cash", [
        ("cash register kaching money", 2, 3500),
        ("counting paper money bills", 2, 4000),
        ("coins drop clink metal", 2, 3000),
        ("stock market bell ring", 2, 4000),
        ("credit card swipe beep payment", 2, 3000),
    ]),
    ("14_true_crime_suspense_heart", [
        ("heartbeat pulse slow", 2, 5000),
        ("police siren distant", 2, 6000),
        ("handcuffs metal click lock", 2, 2500),
        ("horror eerie dark sting", 2, 5000),
        ("prison cell metal door slam", 2, 3500),
    ]),
    ("15_tech_ai_data_scifi", [
        ("radar sonar ping beep", 2, 3000),
        ("sci fi biometric scanner", 2, 3500),
        ("futuristic hologram ui whoosh", 2, 3000),
        ("computer data processing beep", 2, 4000),
        ("robot servo movement", 2, 3000),
    ]),
    ("16_clock_time_countdown", [
        ("clock ticking fast", 2, 5000),
        ("stopwatch button click", 2, 2000),
        ("countdown timer beep ding", 2, 3500),
        ("tape cassette rewind", 2, 3500),
        ("grandfather clock chime", 2, 5000),
    ]),
    ("17_newsroom_typewriter_stamps", [
        ("vintage typewriter typing", 2, 4500),
        ("typewriter bell carriage return", 2, 2500),
        ("rubber stamp slam paper", 2, 2500),
        ("newspaper page turn rustle", 2, 3500),
        ("pencil writing sketch paper", 2, 3500),
    ]),
    ("18_crowd_sports_applause", [
        ("stadium crowd cheer roar", 2, 6000),
        ("crowd gasp shock surprise", 2, 3500),
        ("audience applause clapping", 2, 5000),
        ("referee sports whistle", 2, 2500),
        ("race car fast pass by whoosh", 2, 4000),
    ]),
    ("19_cartoon_pop_comedy_accents", [
        ("pop bubble plop mouth", 2, 2000),
        ("vinyl record scratch stop", 2, 2500),
        ("magic sparkle chime", 2, 3000),
        ("quiz correct answer bell ding", 2, 2500),
        ("game show wrong buzzer error", 2, 2500),
    ]),
    ("20_nature_weather_transitions", [
        ("thunder crack storm", 2, 6000),
        ("rain falling ambience", 2, 7000),
        ("wind gust swoosh", 2, 5000),
        ("fireplace crackle", 2, 6000),
        ("water splash drop", 2, 3000),
    ]),
]

def slugify(s: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "_", s.lower()).strip("_")
    return s[:48] or "audio"

def existing_id6(root: pathlib.Path) -> set:
    ids = set()
    if root.exists():
        for p in root.rglob("*"):
            if p.is_file() and p.suffix.lower() in (".mp3", ".wav", ".m4a"):
                m = re.search(r"_([0-9a-f]{6})$", p.stem.lower())
                if m:
                    ids.add(m.group(1))
    return ids

def extract_url(res: dict) -> str:
    txt = "".join(b.get("text", "") for b in res.get("content", []))
    m = re.search(r'https://[^\s"\'\\]+', txt)
    if not m:
        raise RuntimeError(f"No signed download URL found: {txt[:300]}")
    return m.group(0)

def safe_download(url: str, out_path: pathlib.Path, retries: int = 2):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_suffix(out_path.suffix + ".tmp")
    for attempt in range(retries):
        try:
            r = subprocess.run([
                "curl.exe", "-4", "-fsSL", "--connect-timeout", "15",
                "--speed-limit", "3000", "--speed-time", "30", "--max-time", "210",
                "-o", str(tmp), url
            ], capture_output=True, text=True)
            if r.returncode == 0 and tmp.exists() and tmp.stat().st_size >= 4096:
                tmp.replace(out_path)
                return
            err_msg = (r.stderr or f"curl rc={r.returncode}").strip()
            tmp.unlink(missing_ok=True)
            raise RuntimeError(err_msg)
        except Exception:
            tmp.unlink(missing_ok=True)
            if attempt == retries - 1:
                raise
            time.sleep(1.5)

def expand_music(cli: EpidemicClient):
    for tmpf in EP_MUS.rglob("*.tmp"):
        tmpf.unlink(missing_ok=True)
    seen = existing_id6(EP_MUS)
    total_new = 0
    print(f"\n=== EXPANDING ALL-NICHE INSTRUMENTAL MUSIC (existing IDs: {len(seen)}) ===", flush=True)
    for folder, queries, target_n in MUSIC_PLAN:
        out_dir = EP_MUS / folder
        out_dir.mkdir(parents=True, exist_ok=True)
        have = len(list(out_dir.glob("*.mp3")))
        if have >= target_n:
            print(f"  [SKIP] {folder}: already has {have}/{target_n} tracks", flush=True)
            continue
        print(f"\n[{folder}] need {target_n - have} more tracks...", flush=True)
        jobs = []
        for q_term, per_q in queries:
            if have + len(jobs) >= target_n:
                break
            try:
                res = cli.call_tool("SearchRecordings", {
                    "query": {"term": q_term},
                    "filter": {"vocals": False, "duration": {"min": 95000, "max": 185000}},
                    "first": 10
                })
                txt = "".join(b.get("text", "") for b in res.get("content", []))
                data = json.loads(txt)
                nodes = data.get("data", {}).get("recordings", {}).get("nodes", [])
            except Exception as e:
                print(f"    [WARN] Search '{q_term}' failed: {e}", flush=True)
                continue
            added_q = 0
            for nd in nodes:
                if have + len(jobs) >= target_n or added_q >= per_q:
                    break
                rec = nd.get("recording", nd)
                rid = rec.get("id", "")
                title = rec.get("title", "track")
                tl = title.lower()
                if any(bw in tl for bw in BANNED_WORDS):
                    continue
                id6 = rid.replace("-", "")[:6].lower()
                if not id6 or id6 in seen:
                    continue
                fname = f"{slugify(title)}_{id6}.mp3"
                dur_s = (rec.get("audioFile") or {}).get("durationInMilliseconds", 0) / 1000.0
                seen.add(id6)
                added_q += 1
                jobs.append((rid, out_dir / fname, fname, dur_s))
        def _dl_m(j):
            rid, out_path, fname, dur_s = j
            with CLI_LOCK:
                dl_res = cli.call_tool("DownloadRecording", {
                    "id": rid,
                    "options": {"fileType": "MP3", "stemType": "FULL"}
                })
                url = extract_url(dl_res)
            safe_download(url, out_path)
            return fname, dur_s, out_path.stat().st_size / 1e6
        with concurrent.futures.ThreadPoolExecutor(max_workers=1) as ex:
            futs = [ex.submit(_dl_m, j) for j in jobs]
            for fut in concurrent.futures.as_completed(futs):
                try:
                    fname, dur_s, mb = fut.result()
                    total_new += 1
                    print(f"    [+] {folder}/{fname} ({dur_s:.0f}s, {mb:.2f} MB)", flush=True)
                except Exception as e:
                    print(f"    [ERR] download: {e}", flush=True)
    print(f"\nMUSIC EXPANSION DONE: +{total_new} new instrumental tracks downloaded!", flush=True)

def expand_sfx(cli: EpidemicClient):
    for tmpf in EP_SFX.rglob("*.tmp"):
        tmpf.unlink(missing_ok=True)
    seen = existing_id6(EP_SFX)
    total_new = 0
    print(f"\n=== EXPANDING ALL-NICHE STUDIO WAV SFX (existing IDs: {len(seen)}) ===", flush=True)
    for folder, queries in SFX_PLAN:
        out_dir = EP_SFX / folder
        out_dir.mkdir(parents=True, exist_ok=True)
        target_total = sum(w for _, w, _ in queries)
        have_folder = len(list(out_dir.glob("*.wav")))
        if have_folder >= target_total:
            print(f"  [SKIP] {folder}: already has {have_folder}/{target_total} WAVs", flush=True)
            continue
        print(f"\n[{folder}] target ~{target_total} WAVs (currently {have_folder})...", flush=True)
        jobs = []
        for q_term, want_n, max_ms in queries:
            try:
                res = cli.call_tool("SearchSoundEffects", {
                    "query": {"term": q_term},
                    "filter": {"duration": {"min": 120, "max": max_ms}},
                    "first": 10
                })
                txt = "".join(b.get("text", "") for b in res.get("content", []))
                data = json.loads(txt)
                nodes = data.get("data", {}).get("soundEffects", {}).get("nodes", [])
            except Exception as e:
                print(f"    [WARN] Search '{q_term}' failed: {e}", flush=True)
                continue
            got = 0
            for nd in nodes:
                if got >= want_n:
                    break
                sf = nd.get("soundEffect", nd)
                sid = sf.get("id", "")
                title = sf.get("title", "sfx")
                id6 = sid.replace("-", "")[:6].lower()
                if not id6 or id6 in seen:
                    continue
                fname = f"{slugify(title)}_{id6}.wav"
                dur_s = (sf.get("audioFile") or {}).get("durationInMilliseconds", 0) / 1000.0
                seen.add(id6)
                got += 1
                jobs.append((sid, out_dir / fname, fname, dur_s))
        def _dl_s(j):
            sid, out_path, fname, dur_s = j
            with CLI_LOCK:
                dl_res = cli.call_tool("DownloadSoundEffect", {
                    "id": sid,
                    "options": {"fileType": "WAV"}
                })
                url = extract_url(dl_res)
            safe_download(url, out_path)
            return fname, dur_s, out_path.stat().st_size / 1024.0
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
            futs = [ex.submit(_dl_s, j) for j in jobs]
            for fut in concurrent.futures.as_completed(futs):
                try:
                    fname, dur_s, kb = fut.result()
                    total_new += 1
                    print(f"    [+] {folder}/{fname} ({dur_s:.2f}s, {kb:.0f} KB)", flush=True)
                except Exception as e:
                    print(f"    [ERR] download: {e}", flush=True)
    print(f"\nSFX EXPANSION DONE: +{total_new} new studio WAV SFX downloaded!", flush=True)

def probe_dur(p: pathlib.Path) -> float:
    try:
        out = subprocess.check_output([
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=nw=1:nk=1", str(p)
        ], text=True).strip()
        return round(float(out), 2)
    except Exception:
        return 0.0

def rebuild_catalogs():
    print("\n=== REBUILDING MASTER SFX & MUSIC CATALOGS ===", flush=True)
    # 1. SFX Catalog
    sfx_cat = {"total_files": 0, "categories": {}}
    sfx_md = ["# Pro Studio SFX Vault Catalog (All-Niche Epidemic Sound WAV + Pro Pack)\n"]
    top_mp3 = sorted(p for p in SFX_ROOT.glob("*.mp3") if p.is_file())
    if top_mp3:
        items = [{"file": p.name, "rel": p.name, "kb": round(p.stat().st_size/1024, 1)} for p in top_mp3]
        sfx_cat["categories"]["00_drive_pro_pack"] = items
        sfx_cat["total_files"] += len(items)
        sfx_md.append(f"\n## 00_drive_pro_pack ({len(items)} files)\n")
        for it in items:
            sfx_md.append(f"- `{it['file']}` ({it['kb']} KB)")
    for d in sorted(p for p in EP_SFX.iterdir() if p.is_dir()):
        files = sorted(f for f in d.iterdir() if f.is_file() and f.suffix.lower() in (".wav", ".mp3"))
        items = [{"file": f.name, "rel": f"epidemic/{d.name}/{f.name}", "kb": round(f.stat().st_size/1024, 1)} for f in files]
        sfx_cat["categories"][d.name] = items
        sfx_cat["total_files"] += len(items)
        sfx_md.append(f"\n## {d.name} ({len(items)} files)\n")
        for it in items:
            sfx_md.append(f"- `{it['file']}` ({it['kb']} KB)")
    sfx_md.insert(1, f"**Total SFX Files:** `{sfx_cat['total_files']}` across `{len(sfx_cat['categories'])}` folders.\n")
    (SFX_ROOT / "SFX_CATALOG.json").write_text(json.dumps(sfx_cat, indent=2), encoding="utf-8")
    (SFX_ROOT / "SFX_CATALOG.md").write_text("\n".join(sfx_md) + "\n", encoding="utf-8")

    # 2. Music Catalog
    mus_cat = {"total_tracks": 0, "genres": {}}
    mus_md = ["# Pro Studio Instrumental Music Vault Catalog (All-Niche Epidemic Sound)\n"]
    for d in sorted(p for p in EP_MUS.iterdir() if p.is_dir()):
        files = sorted(f for f in d.iterdir() if f.is_file() and f.suffix.lower() in (".mp3", ".wav", ".m4a"))
        items = [{"file": f.name, "rel": f"epidemic/{d.name}/{f.name}", "dur_s": probe_dur(f), "mb": round(f.stat().st_size/1e6, 2)} for f in files]
        mus_cat["genres"][d.name] = items
        mus_cat["total_tracks"] += len(items)
        mus_md.append(f"\n## {d.name} ({len(items)} tracks)\n")
        for it in items:
            mus_md.append(f"- `{it['file']}` — `{it['dur_s']}s` ({it['mb']} MB)")
    mus_md.insert(1, f"**Total Instrumental Tracks:** `{mus_cat['total_tracks']}` across `{len(mus_cat['genres'])}` niche folders.\n")
    (MUS_ROOT / "MUSIC_CATALOG.json").write_text(json.dumps(mus_cat, indent=2), encoding="utf-8")
    (MUS_ROOT / "MUSIC_CATALOG.md").write_text("\n".join(mus_md) + "\n", encoding="utf-8")

    print(f"  SFX_CATALOG updated:   {sfx_cat['total_files']} SFX files across {len(sfx_cat['categories'])} categories")
    print(f"  MUSIC_CATALOG updated: {mus_cat['total_tracks']} instrumental tracks across {len(mus_cat['genres'])} genres")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--music-only", action="store_true")
    ap.add_argument("--sfx-only", action="store_true")
    ap.add_argument("--catalog-only", action="store_true")
    args = ap.parse_args()
    if args.catalog_only:
        rebuild_catalogs()
    else:
        cli = EpidemicClient()
        if not args.sfx_only:
            expand_music(cli)
        if not args.music_only:
            expand_sfx(cli)
        rebuild_catalogs()
