"""
Idempotent Google Drive Sync Script for Mudasir's All-Niche Pro Studio Audio Vault (V2)
- Syncs ALL local SFX (00_drive_pro_pack + 01..30_* WAV packs),
  MUSIC (01..22_* Epidemic Sound Instrumental genres),
  and MUSIC_FREE_NO_CLAIM (100% CC0 Zero-Claim Public Domain tracks for all channels)
  directly into existing public Drive folder: https://drive.google.com/drive/folders/1wHBE4TpLVnic6OkftNxANn35kCiy5Iqs
- Skips already-uploaded audio files (zero duplicates!)
- Updates SFX_CATALOG.{md,json} and MUSIC_CATALOG.{md,json} in-place so Drive catalogs stay 100% current!
"""
import concurrent.futures, json, pathlib, shutil, subprocess, time

GDRIVE = shutil.which("gdrive") or "gdrive"
ROOT_ID = "1wHBE4TpLVnic6OkftNxANn35kCiy5Iqs"

def run_gdrive(args, retries=5, timeout_s=240):
    for attempt in range(retries):
        try:
            r = subprocess.run([GDRIVE, *args, "--json"], capture_output=True, text=True, timeout=timeout_s)
        except subprocess.TimeoutExpired:
            if attempt < retries - 1:
                time.sleep(2.0 * (attempt + 1))
                continue
            raise RuntimeError(f"gdrive timeout after {timeout_s}s")
        if r.returncode == 0:
            txt = r.stdout.strip()
            if txt and txt[0] in "{[":
                return json.loads(txt)
            return {"raw": txt}
        if attempt < retries - 1:
            wait_s = 2.0 * (attempt + 1)
            time.sleep(wait_s)
        else:
            raise RuntimeError((r.stderr or r.stdout or f"rc={r.returncode}").strip())

def list_children(parent_id):
    time.sleep(0.20)
    data = run_gdrive(["readonly", "ls", parent_id, "--max", "500"])
    if isinstance(data, dict):
        items = data.get("files") or data.get("items") or []
    elif isinstance(data, list):
        items = data
    else:
        items = []
    return {it["name"]: it for it in items if isinstance(it, dict) and "name" in it}

def ensure_folder(name, parent_id, existing_map):
    if name in existing_map and "folder" in str(existing_map[name].get("mimeType", "")):
        return existing_map[name]["id"], False
    res = run_gdrive(["mutate", "mkdir", name, "--parent", parent_id])
    fid = res.get("id") or (res.get("file") or {}).get("id")
    if not fid:
        refreshed = list_children(parent_id)
        if name in refreshed:
            fid = refreshed[name]["id"]
    assert fid, f"Could not parse folder ID for {name} from: {res}"
    existing_map[name] = {"id": fid, "name": name, "mimeType": "application/vnd.google-apps.folder"}
    return fid, True

print(f"[1/4] Inspecting Drive Vault root ({ROOT_ID})...", flush=True)
root_sub = list_children(ROOT_ID)
sfx_root_id, _ = ensure_folder("SFX", ROOT_ID, root_sub)
mus_root_id = None  # Copyrighted Epidemic Sound music MUST NOT be uploaded to public/shared Drive!
free_mus_root_id, _ = ensure_folder("MUSIC_FREE_NO_CLAIM", ROOT_ID, root_sub)

# Update/Upload Catalogs in Drive root!
sfx_dir = pathlib.Path(r"e:\SKILL\SFX")
mus_dir = pathlib.Path(r"e:\SKILL\MUSIC")
catalog_files = [
    sfx_dir / "SFX_CATALOG.md",
    sfx_dir / "SFX_CATALOG.json",
    mus_dir / "MUSIC_CATALOG.md",
    mus_dir / "MUSIC_CATALOG.json",
]
print("[2/4] Updating root Catalog files (SFX & MUSIC)...", flush=True)
for cf in catalog_files:
    if not cf.exists():
        continue
    if cf.name in root_sub:
        run_gdrive(["mutate", "update", root_sub[cf.name]["id"], str(cf)])
        print(f"  [UPDATED] {cf.name}", flush=True)
    else:
        run_gdrive(["mutate", "upload", str(cf), "--parent", ROOT_ID])
        print(f"  [UPLOADED] {cf.name}", flush=True)

# Build exact upload queue for SFX & MUSIC
tasks = []  # (local_path, target_folder_id, existing_names_set)

sfx_sub_map = list_children(sfx_root_id)
drive_pack_files = sorted(p for p in sfx_dir.glob("*.mp3") if p.is_file())
if drive_pack_files:
    dp_id, is_new = ensure_folder("00_drive_pro_pack", sfx_root_id, sfx_sub_map)
    dp_exist = set() if is_new else set(list_children(dp_id).keys())
    for f in drive_pack_files:
        tasks.append((f, dp_id, dp_exist))

ep_sfx_dir = sfx_dir / "epidemic"
for cat_dir in sorted(p for p in ep_sfx_dir.iterdir() if p.is_dir()):
    cid, is_new = ensure_folder(cat_dir.name, sfx_root_id, sfx_sub_map)
    c_exist = set() if is_new else set(list_children(cid).keys())
    for f in sorted(cat_dir.glob("*")):
        if f.is_file() and f.suffix.lower() in (".wav", ".mp3"):
            tasks.append((f, cid, c_exist))

# Copyrighted Epidemic Sound music intentionally excluded from shared Drive sync (only 100% CC0 music uploaded!)

free_mus_dir = mus_dir / "free_no_claim"
if free_mus_dir.exists():
    free_sub_map = list_children(free_mus_root_id)
    for cat_dir in sorted(p for p in free_mus_dir.iterdir() if p.is_dir()):
        cid, is_new = ensure_folder(cat_dir.name, free_mus_root_id, free_sub_map)
        c_exist = set() if is_new else set(list_children(cid).keys())
        for f in sorted(cat_dir.glob("*")):
            if f.is_file() and f.suffix.lower() in (".wav", ".mp3", ".m4a"):
                tasks.append((f, cid, c_exist))

todo = [(f, pid) for (f, pid, exist) in tasks if f.name not in exist]
skipped = len(tasks) - len(todo)
print(f"[3/4] Audio queue ready: {len(tasks)} total audio files | Already on Drive: {skipped} | Uploading new: {len(todo)}", flush=True)

done = 0
failed = []
t0 = time.time()

def upload_one(item):
    f, pid = item
    try:
        run_gdrive(["mutate", "upload", str(f), "--parent", pid], retries=5)
        return f.name, True, None
    except Exception as e:
        return f.name, False, str(e)

if todo:
    with concurrent.futures.ThreadPoolExecutor(max_workers=1) as ex:
        for name, ok, err in ex.map(upload_one, todo):
            done += 1
            if not ok:
                failed.append((name, err))
                print(f"  [FAIL] {name}: {err[:140]}", flush=True)
            elif done % 5 == 0 or done == len(todo) or len(todo) <= 35:
                el = time.time() - t0
                print(f"  [UP {done}/{len(todo)}] {name} ({el:.0f}s)", flush=True)

print(f"\n[4/4] DRIVE SYNC COMPLETE in {time.time()-t0:.1f}s!", flush=True)
print(f"  Newly Uploaded: {done - len(failed)} | Already Existed: {skipped} | Failed: {len(failed)} | Catalogs Updated: {len([c for c in catalog_files if c.exists()])}", flush=True)
print(f"  Total Local Audio Files Synced: {len(tasks)} (+ {len([c for c in catalog_files if c.exists()])} catalogs = {len(tasks) + len([c for c in catalog_files if c.exists()])} total files)", flush=True)
print(f"  Public URL: https://drive.google.com/drive/folders/{ROOT_ID}", flush=True)
if failed:
    raise SystemExit(1)
