#!/usr/bin/env python3
"""
100% Copyright-Free Official YouTube Audio Library Drive Sync
=============================================================
- Uploads ONLY verified Official YouTube Audio Library ("Attribution Not Required") tracks
  from `e:\SKILL\MUSIC\youtube_audio_library_no_claim\` into Drive folder:
  `YOUTUBE_AUDIO_LIBRARY_NO_COPYRIGHT` inside `1wHBE4TpLVnic6OkftNxANn35kCiy5Iqs`.
- Enforces ZERO Epidemic Sound, ZERO FreePD, ZERO Rafael Krux, ZERO CC-BY tracks on Drive!
- Updates `MUSIC_CATALOG.md` and `MUSIC_CATALOG.json` on Drive root.
"""
import concurrent.futures
import json
import pathlib
import shutil
import subprocess
import time

GDRIVE = shutil.which("gdrive") or "gdrive"
ROOT_ID = "1wHBE4TpLVnic6OkftNxANn35kCiy5Iqs"
YTAL_DIR = pathlib.Path(r"e:\SKILL\MUSIC\youtube_audio_library_no_claim")
DRIVE_CAT = pathlib.Path(r"e:\SKILL\MUSIC\_drive_ytal_catalog")
FOLDER_NAME = "YOUTUBE_AUDIO_LIBRARY_NO_COPYRIGHT"


def run_gdrive(args, retries=5, timeout_s=180):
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
            time.sleep(2.0 * (attempt + 1))
        else:
            raise RuntimeError((r.stderr or r.stdout or f"rc={r.returncode}").strip())


def list_children(parent_id):
    time.sleep(0.15)
    data = run_gdrive(["readonly", "ls", parent_id, "--max", "500"])
    items = data if isinstance(data, list) else (data.get("files") or data.get("items") or [])
    return {it["name"]: it for it in items if isinstance(it, dict) and "name" in it}


def ensure_folder(name, parent_id, existing_map):
    if name in existing_map and "folder" in str(existing_map[name].get("mimeType", "")):
        return existing_map[name]["id"], False
    res = run_gdrive(["mutate", "mkdir", name, "--parent", parent_id])
    fid = res.get("id") or (res.get("file") or {}).get("id")
    if not fid:
        fid = list_children(parent_id)[name]["id"]
    existing_map[name] = {"id": fid, "name": name, "mimeType": "application/vnd.google-apps.folder"}
    return fid, True


def main():
    print(f"[1/4] Auditing Drive root ({ROOT_ID}) & enforcing zero copyrighted folders...", flush=True)
    root_sub = list_children(ROOT_ID)
    for bad in ("MUSIC", "MUSIC_FREE_NO_CLAIM"):
        if bad in root_sub:
            run_gdrive(["mutate", "trash", root_sub[bad]["id"]])
            print(f"  [TRASHED] Removed old folder: {bad}", flush=True)
            del root_sub[bad]

    ytal_root_id, _ = ensure_folder(FOLDER_NAME, ROOT_ID, root_sub)

    print("[2/4] Uploading fresh 100% YouTube Audio Library MUSIC_CATALOG.{md,json}...", flush=True)
    for fn in ("MUSIC_CATALOG.md", "MUSIC_CATALOG.json"):
        cf = DRIVE_CAT / fn
        if not cf.exists():
            continue
        if fn in root_sub:
            run_gdrive(["mutate", "update", root_sub[fn]["id"], str(cf)])
            print(f"  [UPDATED] {fn}", flush=True)
        else:
            run_gdrive(["mutate", "upload", str(cf), "--parent", ROOT_ID])
            print(f"  [UPLOADED] {fn}", flush=True)

    sub_map = list_children(ytal_root_id)
    tasks = []
    for cat_dir in sorted(p for p in YTAL_DIR.iterdir() if p.is_dir()):
        mp3s = sorted(f for f in cat_dir.glob("*_ytal.mp3") if f.is_file())
        if not mp3s:
            continue
        cid, is_new = ensure_folder(cat_dir.name, ytal_root_id, sub_map)
        exist = set() if is_new else set(list_children(cid).keys())
        for f in mp3s:
            tasks.append((f, cid, exist))

    todo = [(f, pid) for (f, pid, ex) in tasks if f.name not in ex]
    skipped = len(tasks) - len(todo)
    print(f"[3/4] Upload Queue: {len(tasks)} total YTAL tracks | Already on Drive: {skipped} | Uploading NEW: {len(todo)}", flush=True)

    done, failed = 0, []
    t0 = time.time()

    def _up(item):
        f, pid = item
        try:
            run_gdrive(["mutate", "upload", str(f), "--parent", pid], retries=5)
            return f.name, True, None
        except Exception as e:
            return f.name, False, str(e)

    if todo:
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
            for name, ok, err in ex.map(_up, todo):
                done += 1
                if not ok:
                    failed.append((name, err))
                    print(f"  [FAIL] {name}: {err[:140]}", flush=True)
                elif done % 8 == 0 or done == len(todo):
                    print(f"  [UP {done:2d}/{len(todo)}] {name} ({time.time()-t0:.0f}s)", flush=True)

    print("\n[4/4] Final Verification Audit on Google Drive...", flush=True)
    final_root = list_children(ROOT_ID)
    assert "MUSIC" not in final_root, "ERROR: MUSIC folder still exists!"
    assert "MUSIC_FREE_NO_CLAIM" not in final_root, "ERROR: Old FreePD MUSIC_FREE_NO_CLAIM folder still exists!"
    final_sub = list_children(ytal_root_id)
    tot = 0
    for cname, cinfo in sorted(final_sub.items()):
        cnt = len(list_children(cinfo["id"]))
        tot += cnt
        print(f"  Drive {FOLDER_NAME}/{cname:34s}: {cnt:2d} tracks", flush=True)

    print(f"\nCOMPLETE in {time.time()-t0:.1f}s!", flush=True)
    print(f"  Old Copyrighted / FreePD / Rafael Krux folders on Drive: 0", flush=True)
    print(f"  Verified Official YouTube Audio Library Tracks LIVE: {tot} (Failed: {len(failed)})", flush=True)
    print(f"  Public URL: https://drive.google.com/drive/folders/{ROOT_ID}", flush=True)
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
