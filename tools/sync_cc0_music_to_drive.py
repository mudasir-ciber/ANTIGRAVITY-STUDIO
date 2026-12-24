#!/usr/bin/env python3
"""
100% Copyright-Free CC0 Music-Only Google Drive Sync
====================================================
- Uploads ONLY verified 100% CC0 Public Domain tracks from `e:\SKILL\MUSIC\free_no_claim\`
  into Drive folder `MUSIC_FREE_NO_CLAIM` (`1mTmjtanaFCgobRkoznsp9bQm84gGperG`).
- NEVER uploads copyrighted Epidemic Sound music!
- Updates `MUSIC_CATALOG.md` and `MUSIC_CATALOG.json` on Drive root with the 100% CC0-only catalog.
- Verifies that zero copyrighted `MUSIC` folder exists in Drive root (`1wHBE4TpLVnic6OkftNxANn35kCiy5Iqs`).
"""
import concurrent.futures
import json
import pathlib
import shutil
import subprocess
import time

GDRIVE = shutil.which("gdrive") or "gdrive"
ROOT_ID = "1wHBE4TpLVnic6OkftNxANn35kCiy5Iqs"
FREE_MUS = pathlib.Path(r"e:\SKILL\MUSIC\free_no_claim")
DRIVE_CAT = pathlib.Path(r"e:\SKILL\MUSIC\_drive_cc0_catalog")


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
        refreshed = list_children(parent_id)
        fid = refreshed[name]["id"]
    existing_map[name] = {"id": fid, "name": name, "mimeType": "application/vnd.google-apps.folder"}
    return fid, True


def main():
    print(f"[1/4] Auditing Drive Vault root ({ROOT_ID})...", flush=True)
    root_sub = list_children(ROOT_ID)

    # Hard safety check: trash copyrighted MUSIC folder if somehow present
    if "MUSIC" in root_sub:
        run_gdrive(["mutate", "trash", root_sub["MUSIC"]["id"]])
        print("  [TRASHED] Removed copyrighted MUSIC folder from Drive!", flush=True)
        del root_sub["MUSIC"]

    free_root_id, _ = ensure_folder("MUSIC_FREE_NO_CLAIM", ROOT_ID, root_sub)

    # Update Drive MUSIC_CATALOG.{md,json} with 100% CC0-ONLY catalog
    print("[2/4] Updating Drive MUSIC_CATALOG.{md,json} to 100% CC0-only...", flush=True)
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

    # Queue ONLY 100% CC0 files from free_no_claim/
    free_sub = list_children(free_root_id)
    tasks = []
    for cat_dir in sorted(p for p in FREE_MUS.iterdir() if p.is_dir()):
        mp3s = sorted(f for f in cat_dir.glob("*.mp3") if f.is_file())
        if not mp3s:
            continue
        cid, is_new = ensure_folder(cat_dir.name, free_root_id, free_sub)
        exist = set() if is_new else set(list_children(cid).keys())
        for f in mp3s:
            tasks.append((f, cid, exist))

    todo = [(f, pid) for (f, pid, ex) in tasks if f.name not in ex]
    skipped = len(tasks) - len(todo)
    print(f"[3/4] CC0 Upload Queue: {len(tasks)} total CC0 tracks | Already on Drive: {skipped} | Uploading NEW: {len(todo)}", flush=True)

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
                elif done % 10 == 0 or done == len(todo):
                    print(f"  [UP {done:3d}/{len(todo)}] {name} ({time.time()-t0:.0f}s)", flush=True)

    # Final verification audit of Drive root & total CC0 tracks on Drive
    print("\n[4/4] Final Verification Audit on Google Drive...", flush=True)
    final_root = list_children(ROOT_ID)
    assert "MUSIC" not in final_root, "ERROR: Copyrighted MUSIC folder still present!"
    final_free = list_children(free_root_id)
    tot_drive = 0
    for cname, cinfo in sorted(final_free.items()):
        cnt = len(list_children(cinfo["id"]))
        tot_drive += cnt
        print(f"  Drive MUSIC_FREE_NO_CLAIM/{cname:26s}: {cnt:3d} CC0 tracks", flush=True)
    print(f"\nDRIVE CLEANUP & CC0 SYNC COMPLETE in {time.time()-t0:.1f}s!", flush=True)
    print(f"  Copyrighted MUSIC folder on Drive: 0 (COMPLETELY REMOVED)", flush=True)
    print(f"  Total 100% CC0 Zero-Claim Tracks LIVE on Drive: {tot_drive} (Failed uploads: {len(failed)})", flush=True)
    print(f"  Public URL: https://drive.google.com/drive/folders/{ROOT_ID}", flush=True)
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
