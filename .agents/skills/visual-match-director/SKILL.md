---
name: visual-match-director
description: Enforces studio-grade visual-to-narration matching across all video projects (documentary, travel, explainer, shorts). Use during Phase 2 planning and Phase 3 pre-render QA to build Script-First Visual Beat Sheets, run Eyes-Open 1-FPS clip indexing (`tools/index_clips.py`), apply Mixed Visual Language (real photos, headline cutouts, maps, diagrams instead of generic fallback B-roll), and pass the mandatory Pre-Render Frame-vs-Narration Storyboard QA gate (`tools/storyboard_match_qa.py`) rejecting any shot below 8/10 match before rendering.
---

# Visual-Match Director (V4.0 Studio Engine)

Use this skill on **EVERY** video project before locking a timeline or rendering shots. Its sole mission is eliminating mismatched, generic, repeated, or blindfolded B-roll so every visual locks tightly to the live spoken narration.

---

## The 5 Non-Negotiable Visual-Match Pillars

### Pillar 1 — Script-First Visual Beat Sheet (NEVER Recycle Generic Clip Pools!)
- Break the aligned script into **Visual Beats of `2.5s–4.5s` (1 visual idea = 1 beat)** — split long 8–12s sentences at natural clauses so visuals evolve with every new fact/action instead of sitting static on one clip.
- For every beat, lock its exact **Visual Type BEFORE downloading anything**:
  - `[EXACT EVENT CLIP]` — real footage of that specific event/action/landmark
  - `[REAL PHOTO / PROFILE]` — verified editorial portrait/photo (when mentioning a person/executive/leader; strict `FACE_UNLOCK`)
  - `[ARTICLE / QUOTE RECEIPT]` — animated news headline, FIA/official document, tweet, or quote cutout (when citing statements, penalties, reports, contracts, or disagreements)
  - `[MAP / ROUTE / DIAGRAM]` — animated geographic/circuit map (`remotion-maps`, `hyperframes`, `diagram-design`) when mentioning cities, routes, turns, or mechanisms
  - `[SPECIFIC 4K STOCK]` — clean 4K/1080p footage matching the exact subject (`>= 70%–100%` match in Travel niche; `>= 80%–100%` in Documentary)
- **HARD BAN:** NEVER use an `alt_pool` random fallback array and NEVER bulk-recycle unrelated clips from previous video projects (e.g., never drop Monaco/Monza/Singapore clips into an Abu Dhabi or Mexico City sentence!).

### Pillar 2 — Mixed Visual Language (Don't Force Generic Video B-Roll on Non-Videoable Sentences!)
- If the narrator discusses a **person's reaction/disagreement** (e.g., *"Zak Brown strongly disagrees"*), a **contract/report/date** (*"reports disagree on Mexico City"*, *"contract through 2030"*), or a **specific rule/turn**, **DO NOT** slap a random generic vehicle/landscape clip over it!
- Instead, visually match the exact meaning using the Reference Video's visual grammar: real editorial photos with subtle motion, highlighted news/report receipts, animated map pins/routes, or 3D SaaS/editorial cards.
- *(Exception: In clean bright Travel/Scenic videos where the Reference uses `0%` static images and `0%` SaaS, keep 100% pure moving 4K/HD location/nature clips matching at least `70%–100%` of the spoken idea.)*

### Pillar 3 — Eyes-Open 1-FPS Clip Indexing (`tools/index_clips.py` — Watch BEFORE Editing!)
- NEVER assign clips by filename alone (`nor_rus.mp4`, `dal_boat_02.mp4`, `winter_02.mp4`)! A 10-second clip often contains 3–4 internal camera cuts where only `0.4s–3.2s` matches and `3.2s–8.0s` cuts to crowd/vloggers/wrong subjects.
- Run:
  ```powershell
  python tools/index_clips.py --clips-dir "<project>/clips" --out-dir "<project>/qa_clip_index" --fps 1.0 --max-frames 8
  ```
- Open **EVERY generated `clip_index_sheet_XX.png` via `read_file`**, inspect every frame from start to finish, and save `<project>/clip_visual_index.json` recording the **exact clean timestamp windows** (`start`, `end`, `shows`, `avoid_notes`) for every usable clip.
- Immediately reject and ban any clip containing vloggers/selfie cams, low-res `< 1080p`, watermarks/bumpers, or wrong locations.

### Pillar 4 — Pre-Render Frame-vs-Narration Storyboard Proof Sheet (`tools/storyboard_match_qa.py`)
- After generating `shot_plan.json` / `timeline.json` and **BEFORE running full B-roll/3D rendering**, run:
  ```powershell
  python tools/storyboard_match_qa.py --plan "<project>/shot_plan.json" --words "<project>/master_timeline.json" --out-dir "<project>/qa_storyboard" --niche documentary
  ```
  *(Use `--niche travel` for Travel/Scenic projects so static images are auto-flagged RED!)*
- This script renders paginated dark-studio PNG sheets (`storyboard_qa_p01.png`, ...) showing for **EVERY shot**:
  - **Left:** TWO actual frames from that shot (`EARLY ~20%` and `LATE ~75%`) — catching mid-clip scene cuts instantly!
  - **Right:** Shot ID, timestamp, duration, resolution, **EXACT SPOKEN WORDS** synced to that shot, and automatic RED flags (`REPEATED CLIP`, `LONG SHOT >6.5s`, `LOW RES`, `STATIC IMAGE`).

### Pillar 5 — Hard `< 8/10` Rejection Gate (Zero Compromises Before Rendering!)
- Visually read **EVERY `storyboard_qa_pXX.png` via `read_file`**.
- Compare the **2 actual video frames on the left** directly against the **SPOKEN text on the right** and score each shot `1–10`:
  - **`8–10/10` (PASS):** Visual directly depicts the exact subject/person/event/place/concept being spoken (in both EARLY and LATE frames) with clean framing.
  - **`< 8/10` (FAIL — MUST FIX BEFORE RENDER!):** Generic unrelated filler, wrong circuit/city/person, repeated clip, mid-clip cut to irrelevant shot, or long static shot covering multiple ideas.
- Fix EVERY `< 8/10` shot (source exact clip, trim `ss` to the exact verified sub-range, swap to real photo / article cutout / map / diagram, or split long shot into 2 beats), re-run `storyboard_match_qa.py`, and confirm **100% PASS** before rendering the full video!
- *(Optional User Check: When the user wants visual approval before a long render, show them the `storyboard_qa_pXX.png` path(s) so they can approve in 30 seconds before rendering begins!)*
