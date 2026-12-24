# Universal Video Production Standards & Standing Workflow (V3 FINAL Locked)

## Mandatory 3-Phase Workflow (Every Project — Never Skip Ahead!)
1. **Phase 1 — Universal Reference Video Cloning (Style ONLY!):** Inspect reference video frame-by-frame (contact sheets via `read_file`) AND audio/sound-by-sound (pacing, brightness, drone ratio, vignette presence, captions, real-voice inserts, cultural music tone, ducking, SFX density) → save `REFERENCE_BIBLE.md`, confirm completion, and ask for the Script.
2. **Phase 2 — Script Analysis, Character Map & Mandatory 3-Item Ask:** Read the full script (English, Urdu, Hindi, Roman Urdu/Hinglish, Arabic, or any language), map chapters/beats + every character's exact first-spoken sentence (`FACE_UNLOCK`), build `SCRIPT_AND_PLAN.md` matching `REFERENCE_BIBLE.md` → confirm completion and explicitly ask for ALL 3 before Phase 3:
   - **1. Voiceover Audio File** (`.mp3` / `.wav` — full OR **1-minute sample** for sample-first approval)
   - **2. Video Aspect Ratio / Format (`REQUIRED`):** `16:9` (`1920×1080` / `4K`), `9:16` (`1080×1920`), `1:1` (`1080×1080`), `4:5` (`1080×1350`), or custom
   - **3. Channel Branding & Custom Preferences (`Optional`):** Channel Name, Channel Logo (or clean no-branding look), custom tweaks
3. **Phase 3 — Autonomous Broadcast-Grade Multi-Ratio Production:** Align multilingual word-level timestamps (`±0.05s`), source 4K/2.5K/1080p footage & culturally authentic studio audio, render 3D/motion graphics if fitting style, run mandatory 3-Stage Visual + Direct Final-MP4 A/V Sync Proof QA, and deliver the verified Final MP4.

---

## Core V3 FINAL Visual-Match, GPU & Non-Negotiable Production Rules (All Niches & All Languages)

0. **Visual-Match Director Engine (5 Mandatory Pillars — ZERO Generic Mismatches!):**
   - **Script-First Visual Beat Sheet (`2.5–4.5s` Beats):** Split long 8–12s sentences at natural clauses (`1 visual idea = 1 beat`) and lock each beat's exact visual type (`[EXACT EVENT CLIP]`, `[REAL PHOTO/PROFILE]`, `[ARTICLE/QUOTE RECEIPT]`, `[MAP/ROUTE/DIAGRAM]`, `[SPECIFIC 4K STOCK]`) BEFORE downloading. **HARD BAN** on `alt_pool` random fallback arrays and bulk-recycling unrelated clips from previous projects!
   - **Mixed Visual Language:** Stop forcing random generic B-roll over non-videoable documentary lines (executive disagreements, contracts, reports, cities, turns) — use real editorial photos with subtle motion, highlighted news/document cutouts, animated maps, or 3D SaaS/editorial cards matching Reference style! *(Travel/Scenic clean style keeps 100% pure moving 4K/HD footage.)*
   - **Eyes-Open 1-FPS Clip Indexing (`e:\SKILL\tools\index_clips.py`):** NEVER pick/trim clips by filename alone! Run `index_clips.py` on every downloaded clips folder, visually inspect every `clip_index_sheet_XX.png` via `read_file`, and save verified clean sub-ranges in `clip_visual_index.json` (catching mid-clip camera cuts to vloggers, crowds, or burnt-in text).
   - **Pre-Render Frame-vs-Narration Storyboard Proof Sheet (`e:\SKILL\tools\storyboard_match_qa.py`):** BEFORE full rendering, run `storyboard_match_qa.py` to generate paginated PNG sheets showing **EARLY (`20%`) + LATE (`78%`) frames** side-by-side with the **EXACT SPOKEN WORDS** + automatic RED warnings (`REPEATED CLIP`, `LONG SHOT >6.5s`, `LOW RES`, `STATIC IMAGE IN TRAVEL NICHE`).
   - **Hard `< 8/10` Pre-Render Rejection Gate:** Inspect EVERY `storyboard_qa_pXX.png` via `read_file` and score every shot `1–10` against the spoken text. **REJECT and replace EVERY shot `< 8/10`** before running full rendering!

1. **Reference Video = 100% Supreme Boss (True Chameleon & Clean-Style Rule):**
   - Clone ONLY editing craft, pacing, framing, color brightness, and audio atmosphere — NEVER mix the Reference Video's topic/characters into the user's Script topic.
   - **Clean-Style Protection:** If a Travel/Scenic or clean documentary reference uses `100%` bright full-bleed footage with `0%` SaaS, `0%` captions, `0%` dark vignette, and calm `4–8s` breathing cuts + soothing music, respect THAT exact clean bright look — NEVER force dark overlays, black corner vignettes, emojis, or noisy SFX!
2. **Hard Ultra-High-Res Floor (`0%` `720p` / Soft Clips) + 4K/2.5K Lanczos Supersampling + Automated `cropdetect` (ALL Niches):**
   - Every B-roll clip MUST be native **`>= 1920×1080`** (prefer native `3840×2160` 4K & `2560×1440` 2.5K `5–20 Mbps` masters; minimum crisp native `1080p >= 2200–2500 kbps`). **0% `720p`**, **0% blurry/soft clips**, **0% heavy crops**.
   - Supersample 4K/2.5K → 1080p with `flags=lanczos` + micro-sharpening (`unsharp=5:5:0.42:5:5:0.0`) at `libx264 crf 16`, keeping clip stretch ratios **`<= 1.48x`** (`pts_mul <= 1.50`, zero tail freeze frames!).
   - Use fast instant-seek `mp4_dash` (`[ext=mp4][protocol^=http]`) grouped by video ID + `ffmpeg -ss ... -c:v copy` for YouTube 4K/2.5K/1080p sourcing.
   - Run automated `ffmpeg cropdetect` across ALL timeline clips before full render to strip any 2.2:1/2.35:1 black letterbox bars so **100% of shots are uniform full-bleed edge-to-edge**.
3. **ZERO Talking-Head / Vlogger / Selfie / AI-Avatar B-Roll — "Ban the Entire Source" + Full-Span `~1 FPS` Visual QA (ALL Niches):**
   - NEVER try to "trim around" a vlogger, selfie, talking-head, or AI-presenter video to extract B-roll — **BAN THE ENTIRE SOURCE VIDEO**. *(Deliberate Split-Frame real-voice archival quotes/interviews in documentary/commentary videos are the ONLY exception.)*
   - Inspect EVERY candidate B-roll clip across its **full start-to-end duration** (`6–8 frames` / `~1 fps` contact sheets via `read_file`) BEFORE locking the timeline — never approve a clip from a single thumbnail!
4. **Universal Multilingual Forced Word Alignment (`±0.05s` — ZERO Early Visual Drift!):**
   - Use `faster-whisper small.en` for English; **ALWAYS use a cached multilingual `faster-whisper` (`base` / `small` — NEVER `.en`!) for Urdu, Hindi, Arabic, or any non-English voiceover**.
   - **Cross-Script Phonetic Alignment:** When matching **Roman Urdu / Hinglish** scripts against Whisper's native **Urdu/Devanagari** output (or vice versa), transliterate both into a normalized phonetic consonant-skeleton before `SequenceMatcher` so direct word match hits **`>= 98%` (`±0.05s`)**!
   - **ZERO Character-Weight Interpolation Fallback:** Never guess float timestamps proportionally by character length! Bind every cut, heading, location/subject tag (`ov_delay`), profile card, and SFX directly to its verified Whisper spoken word (`pre_roll = 0.08–0.10s`).
   - **Index-Locked Pause Shifts & `sync_audit.txt`:** Shift timestamps after inserted silent heading pauses strictly by **sentence/word index** (never brittle float comparisons!), and inspect `sync_audit.txt` before rendering.
5. **Silent Blurred-Background Headings, ZERO Text Doubling & ZERO Unspoken / Spoiler Labels (ALL Niches):**
   - **Silent Blurred Headings:** Place chapter headings ONLY on natural voiceover pauses (`>= 0.55s`) or cleanly inserted `2.2–2.8s` breathing silences at real Whisper sentence gaps — **0% voiceover speaking during headings**, blurred moving background (`gblur=sigma=15`), and gentle musical swell.
   - **Zero Text Doubling & Zero Unspoken/Spoiler Labels:** Audit BOTH our overlays AND source footage text for collisions. NEVER display a heading or landmark/subject tag before that exact word/name is spoken (never spoil mystery hooks!).
6. **1-Minute Sample-First Workflow (When Requested):**
   - When the user provides a 1-minute sample voiceover first, build the complete broadcast-quality 1-minute sample matching the exact reference DNA and wait for approval before scaling to full-length.
7. **0% AI-Generated Stills by Default:**
   - Rely exclusively on real 4K/2.5K/1080p video footage, our 5 copyright-free Stock Media APIs (`Pixabay`, `Coverr`, `Vecteezy`, `Unsplash`, `NASA` via `e:\SKILL\tools\stock_media.py`), authentic archival/editorial web photos (non-travel niches), and TRUE 3D motion graphics.
8. **Zero Duplicate Narration B-Roll & Zero Broadcast Clutter:**
   - Enforce `assert len(used_clips) == len(narration_shots)` (and never repeat the exact same background file on a heading immediately adjacent to a sharp shot using that clip). Strip 100% of broadcast title bumpers (`"REPLAY"`, `"LAP XX"`), wipes, watermarks, and black frames.

---

## Travel & Scenic Niche Specific Rules

9. **At Least `60%+` High-Res Drone / Aerial Shots (`target 65%–78%`) + `0%` Static Images:**
   - Programmatically enforce `drone_pct_by_duration >= 60%` of sweeping 4K/2.5K/1080p aerial & drone cinema.
   - NEVER pad Travel/Scenic videos with static images or Ken Burns slideshows — use **100% clean, pure, moving 4K/HD cinematic video clips**. *(Documentary/History/Commentary niches still use authentic archival/editorial photos & 3D Profile Cards when fitting style.)*
10. **`>= 80%` Direct Narration-to-Visual Match + Strict Geographic Authenticity:**
    - Match **80%–100%** of spoken narration directly to exact subject/landmark visuals while ALWAYS prioritizing razor-sharp 4K/HD quality over ugly/vlogger clips.
    - NEVER substitute unrelated iconic foreign landscapes for a named real destination. Search our 5 Stock APIs first; if unavailable, source clean `4K/2.5K/1080p` YouTube aerials (`yt-dlp -4` `mp4_dash`) prioritizing `CC-BY`, short transformative clips (`4–9s`), 100% muted original audio, 100% cropped/blurred logos/text, and unified cinema grading + copyright-free music.

---

## Cultural Music, Documentary, 3D Motion & Copyright Rules

11. **Culturally & Regionally Authentic Copyright-Free Music + 482-File Audio Vault V2 (`-14.5 LUFS` + Deep Vocal-Pocket Ducking):**
    - Match background music strictly to the **region, culture, language, and mood of the topic**. Check `./MUSIC/epidemic/` (`98` Epidemic tracks across `22` niches/cultures for Epidemic whitelisted channels) or **`./MUSIC/free_no_claim/` (`32` 100% Zero-Claim CC0 Public Domain tracks across `8` moods — safe for ALL non-Epidemic channels!)** and `./SFX/` (`348` WAV/MP3 across `31` packs) FIRST; if a regional soundscape is missing, source verified copyright-free instrumentals and **ear-verify via `read_file`**!
    - Keep narration music deeply ducked (`~0.17–0.20` + vocal-pocket EQ) so voiceover stays 100% crystal clear; use car/ambient SFX **sparingly ONLY where naturally fitting**; ZERO synthetic sine beeps or noise blasts (only clean `1000Hz` broadcast profanity bleep); continuous `3.5s` crossfades, `0.45s` ducking, and 2-pass FFmpeg `loudnorm` (`-14.5 LUFS / -1.0 dBTP`).
12. **Strict `FACE_UNLOCK`, High-Res Real Portraits & Balanced 3D Card Budget (`<= 15–18%` Max Runtime):**
    - NEVER show any person's face/portrait even `1ms` before their name is spoken (`t_appear >= FACE_UNLOCK[person]`; `>= 3.0–3.5s` minimum readable hold on `9:16` Left Portrait + Right Black Vignette person reveals). Visually verify studio/editorial portraits on contact sheets (zero Getty/Alamy/Shutterstock watermarks, zero mics blocking faces, zero wrong people).
    - **NO Card Overload:** Reserve 3D SaaS, Receipt & Diagram cards ONLY for peak high-impact data moments (`4.0–6.0s` each, max ~1 card every `45–60s` — **NEVER stack 3–4 cards back-to-back!**). Keep **`60%–75%`** of runtime breathing with rich live-action/archival footage, real-voice splits, and person reveals.
13. **TRUE 3D Animated SaaS, Profile Cards & Outros (Chrome CDP + ZERO Card Text Overlap!):**
    - Render via GPU-accelerated `e:\SKILL\tools\v3_3d_engine\v3_cdp_render.mjs` (`perspective: 1450px`, `preserve-3d`, `omitBackground: true`, deterministic `window.__renderAt`, `30fps` exact integer frames) — zero static PNGs and zero empty pre-drawn boxes before data timestamps!
    - **CRITICAL CSS 3D GUARDRAIL:** NEVER put an opaque dark `background` on `#card3d::after` inside `preserve-3d` — always use transparent `#card3d::before` neon rim so foreground text stays 100% bright!
    - **ZERO Overlapping Text/Badges on Cards:** NEVER place `position: absolute` stamps/pills over quote or bullet regions (use dedicated non-overlapping flex/header slots), auto-fit long headings so they never wrap/collide, and run an **automated DOM bounding-box overlap check** inside Chrome CDP before rendering!
14. **Split-Frame Real-Voice + MANDATORY 100% 4-Corner Official Channel Logo Blur/Crop + Demucs (`COPYRIGHT MUST!`):**
    - Frame real-voice clips on Left ~60% (`16:9`) or Top ~52% (`9:16`) centered on speaker, feathered into cinema-black Right/Bottom vignette with HUGE synced live captions (`44–58px`, `0` blank gap frames).
    - During Stage-1 `1-FPS` indexing, explicitly inspect **ALL 4 CORNERS of EVERY clip** for official channel/broadcast/league logos (`F1`, `Sky`, `ESPN`, `BBC`, YouTube watermarks, org badges, mic flags). Crop OR pre-crop `boxblur` (`1920×1080`, radius `< min(w,h)/4`; **NEVER use `delogo` touching `y=0`/`x=0`**) **100% of visible official channel logos BEFORE scaling/vignetting**, and confirm `0%` unblurred logos on Stage-2 & Stage-3 QA sheets!
    - Keep archival excerpts short/transformative (`< 8s`) and strip copyrighted background/TV music via `e:\SKILL\tools\isolate_vocals.py` (`Demucs htdemucs`).
15. **Hero 3D (`forma-3d` / Blender / Three.js) & Visual Polish Tokens:**
    - Prefer `forma-3d.cmd` (BOM-free UTF-8 `.forma` on Windows) for watertight `.glb` hard-surface props + 4-view PNG pre-QA + `.svg` blueprints; Blender 5.3 for complex organic/sculpted scenes; `diagram-design` for editorial HTML+SVG diagrams; Twemoji PNGs ONLY when fitting style (`0%` on serious cinema or scenic travel).
16. **GPU-Accelerated Rendering by Default (ALL Projects — Zero Quality Loss, `SSIM >= 0.99`):**
    - Always import `e:\SKILL\tools\gpu_detect.py` (`from gpu_detect import get_profile; P = get_profile()`) for FFmpeg shot rendering (`NVIDIA h264_nvenc > AMD h264_amf > Intel h264_qsv -preset veryslow -global_quality 16 -pix_fmt nv12 > Apple h264_videotoolbox > CPU libx264 -preset fast -crf 15` fallback) while keeping `-profile:v high -level:v 4.1 -r 30 -video_track_timescale 15360` (or `30000`) identical across every shot for lossless concat and verifying `nb_read_packets == shot.nf`.
    - Always run Headless Chrome CDP renderers with hardware GPU ANGLE (`--use-gl=angle --use-angle=d3d11` on Windows / `metal` on macOS, `--enable-gpu-rasterization --enable-zero-copy --ignore-gpu-blocklist`; fallback `swiftshader` only on driver failure; keep `--alpha true` overlays as `-c:v png -pix_fmt rgba`).
    - Keep Whisper (`faster-whisper`) and Demucs (`htdemucs`) on CPU unless an NVIDIA CUDA GPU with CUDA PyTorch is available.
17. **Shot-Level Cache & Mandatory 3-Stage Decoded Visual + Direct Final-MP4 A/V Sync Proof QA:**
    - Render shots independently into `shots/` using the verified GPU profile, assert `nb_read_packets == shot.nf`, and losslessly concat (`-f concat -c copy -movflags +faststart`) for `< 0.02s` A/V drift.
    - **Stage 1:** Inspect **full-span `~1 fps` (6–8 frames/clip)** contact sheets of ALL B-roll & portraits (`tools/index_clips.py`), review `sync_audit.txt`, run automated `cropdetect`, AND pass `tools/storyboard_match_qa.py` (`< 8/10` hard rejection gate) BEFORE rendering.
    - **Stage 2:** Render & visually inspect 6–8 showcase shots (0% black bars, 0% unblurred official channel logos, 0% card text overlap, 0% text doubling, 0% unspoken/spoiler headings, crisp 4K/2.5K sharpness) BEFORE full render.
    - **Stage 3:** Verify `ffprobe` specs (`A/V drift < 0.02s`) & `ebur128` (`-14.5 LUFS`), inspect a **16–20 frame decoded contact sheet** (`.jpg`, `< 300 KB`) from the final MP4 (fix any corner speck in seconds via shot-level cache!), AND run **Direct Final-MP4 Multi-Landmark A/V Sync Proof** (extract BOTH decoded video frame `.jpg` at `T` AND compact `48kbps mono` `[T-1.5s .. T+2.5s]` `.mp3` audio `<= 40 KB` at 3–4 key landmarks + a silent heading pause straight from the final `.mp4`, visually inspect frames AND listen via `read_file` to prove `0.00s` sync!).

14. **Anti-Chat-Freeze Media Diet & Subagent Audit (MANDATORY — Prevents `31.457MB` HTTP 400 & `5m0s` Timeout Locks!):**
    - **NEVER `read_file` Full MP3/WAV Tracks:** Before listening to ANY music track, voiceover, or QA audio via `read_file`, transcode a **`10–12s` `48kbps mono` `.mp3` preview (`<= 80 KB`)** via FFmpeg (`-ac 1 -ar 22050 -b:a 48k`). Never load multi-MB `.mp3`/`.wav` files into chat context!
    - **NEVER `read_file` Heavy `.png` Sheets:** Always export contact sheets, clip indexes, and storyboard QA pages as compressed **`.jpg`** (`quality=72–78`, max `1400px` wide, **`< 300 KB`** each).
    - **Offload 4+ Media Files to `research` Subagent:** Delegate bulk contact-sheet (`4+` pages) or music-audition (`4+` clips) inspection to `invoke_subagent` (`research`) so only a concise text report returns to the main chat (`< 4 MB` cumulative binary media in main chat).
    - **Proactive `/compact`:** Recommend `/compact` right after Phase 1 or Sample Render QA while context is still light.

15. **CapCut Desktop Native Multi-Track Editable Draft Export (`tools/export_capcut_draft.py`):**
    - When requested alongside Final `.mp4`, generate a native CapCut Desktop (`9.5+`) draft directly inside `%LOCALAPPDATA%\CapCut\User Data\Projects\com.lveditor.draft\` (auto-backing up `root_meta_info.json` and snapping microsecond overlaps to `0`).
    - Keep tracks cleanly unburned & editable: Video Track 1 (clean shots) + Video Track 2+ (True-3D ProRes 4444 Alpha `.mov` via `v3_cdp_render.mjs --alpha-out` + `profile_cards[]` photo overlays) + Watermark PNG track + **Native Editable CapCut Text** (lower-thirds, titles, captions, Character Profile Name/Role — zero baked compound clips for 2D profiles!) + **3 Separate Audio Tracks** (`Dialogue`, `Music` with fades, and every individual `SFX` clip).
16. **Broadcast Audio Compression, Warm Micro-SFX, Zero-Overflow 3D Containment & Documentary Polish:**
    - Normalize & compress every music track (`-17` to `-20 LUFS` + `acompressor`) BEFORE `3.5s` crossfades, keep body music **`-16 to -19 dB` below voice** with warmth vocal-pocket EQ (`lowpass=f=5200`, `-4.5 dB @ 1.8–2.2 kHz`), ban ringing chimes & keyboard caption taps, warmth-EQ micro-SFX (`lowpass=f=3800`, `-20 LUFS`), and fade all ambient/engine SFX (`0.3–1.2s`).
    - Enforce parent-box containment (`minmax(0,1fr)`, `shrinkToFit()`, `childRect.right <= cardRect.right - 8`) inside `window.__checkOverlaps()`, zero blurred vertical sidebars, zero repeated photos/narration clips, optional `8.4px` static black horizontal scanline net (`10–14%` opacity) on TV/interview video clips ONLY (`0%` on photos/press cards), and Human Burstiness script auditing (`0` runs of 3+ same-length sentences, `0` LLM participial openers, exact WPM calibration).
