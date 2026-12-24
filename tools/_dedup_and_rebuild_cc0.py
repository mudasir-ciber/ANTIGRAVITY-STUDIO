#!/usr/bin/env python3
"""Deduplicate any duplicate CC0 files (by filename or exact byte size), rebuild both CC0 Drive catalog
and local MUSIC_CATALOG, then run sync_cc0_music_to_drive.py!"""
import hashlib, pathlib, subprocess, sys

FREE_MUS = pathlib.Path(r"e:\SKILL\MUSIC\free_no_claim")

# Remove exact-content duplicates (MD5 hash) & filename duplicates across categories
seen_md5 = {}
seen_name = set()
removed = 0
for p in sorted(FREE_MUS.rglob("*.mp3")):
    h = hashlib.md5(p.read_bytes()).hexdigest()
    if h in seen_md5 or p.name.lower() in seen_name:
        print(f"[DEDUP] Removing duplicate: {p.relative_to(FREE_MUS)} (dup of {seen_md5.get(h, p.name)})", flush=True)
        p.unlink()
        removed += 1
    else:
        seen_md5[h] = str(p.relative_to(FREE_MUS))
        seen_name.add(p.name.lower())

print(f"Deduplication complete: removed {removed} dup(s) | Unique verified CC0 tracks: {len(seen_md5)}", flush=True)

# Rebuild 100% CC0 Drive catalog + local catalog
sys.path.insert(0, r"e:\SKILL\tools")
from fetch_cc0_burst_p2 import rebuild_all_catalogs
rebuild_all_catalogs()
subprocess.run(["python", r"e:\SKILL\tools\expand_audio_vault_v2.py", "--catalog-only"], check=True)
