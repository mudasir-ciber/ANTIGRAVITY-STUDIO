---
name: viral-animation-styles
description: Studio-grade dialogue-driven motion graphics & 3D animation direction library (10 viral YouTube styles, 100 frame-by-frame motion blueprints: Maps, Vox Documentary, Diagram Explainers, Apple Style, 3D Documentary, 2D Storytelling, Premium SaaS, Iman Gadzhi Style, Kinetic Text, Widgets & Pop-Ups). Use during Phase 2 planning and Phase 3 production whenever a video's spoken dialogue calls for a map route, flight path, historical document/timeline, mechanism diagram, SaaS dashboard, strategic metaphor, kinetic typography, or floating UI widget — so Antigravity builds bespoke, dialogue-synced studio animations locally instead of plain/generic visuals.
---

# Viral Animation Styles — Dialogue-Driven Motion Direction Library

This skill gives you **100 frame-by-frame viral YouTube animation blueprints** split into **10 lightweight style playbooks** inside `references/`.

## Core Philosophy: Dialogue-First Custom Creation (NEVER Blind Copying!)
- **NEVER copy example topics, cities, or text** from the reference playbooks.
- **ALWAYS read ONLY the 1 style playbook matching the current spoken beat** (saves context & credits!).
- Study that playbook's **camera choreography, lighting, texture depth, cast shadows, layer separation, 30fps timing beats, and easing curves** as your craft benchmark — then **custom-build the animation 100% around the current video's exact spoken dialogue** (exact cities, flight/road routes, dates, numbers, names, Whisper-locked duration, and the project's `REFERENCE_BIBLE.md` color palette!).
- **Respect True Chameleon Rule:** Only trigger motion-graphic hero shots when they genuinely fit the video's niche & reference style (do NOT force dark overlays/widgets onto a clean bright scenic travel film unless the user explicitly asks!).

## Style Router (Read ONLY the 1 Matching File!)

| Dialogue / Visual Need | Style Playbook to Read | Typical Documentary / Explainer Triggers |
| :--- | :--- | :--- |
| **Maps, Routes, Flights, Borders, Cities, Geopolitics** | [05_maps.md](references/05_maps.md) | *"flying from New Jersey to Los Angeles"*, *"crossed the border into..."*, *"three countries rejected..."*, road/flight/radar arcs, city pins, camera banking over dark topographic maps |
| **Historical Papers, Archives, Money, Timelines, News** | [01_vox_documentary.md](references/01_vox_documentary.md) | Newspaper/document drops on graph paper, rolling coins, highlighted strips, handwritten ink reveals, overhead desk camera |
| **Mechanisms, Processes, Blueprints, Anatomy, Workflows** | [02_diagram_explainers.md](references/02_diagram_explainers.md) | *"how the rule works"*, *"from script to screen"*, annotated notebook spreads, step-by-step callouts |
| **Clean Sleek Product UI, Timers, Switches, Glass Controls** | [03_apple_style.md](references/03_apple_style.md) | Mode switches, countdown timers, tactile spring glass lenses, sleek minimal UI reveals |
| **Dramatic 3D Scenes, Physical Objects, Mystery Props** | [04_3d_documentary.md](references/04_3d_documentary.md) | Dramatic hero 3D object reveals, atmospheric depth, moody spotlighting |
| **Illustrated Atmospheric Scenes & Parallax Stories** | [06_2d_storytelling.md](references/06_2d_storytelling.md) | Stylized 2D layered parallax scenes, rain/night moods, storybook transitions |
| **Metrics, Dashboards, Growth Charts, Telemetry, Tech** | [07_premium_saas.md](references/07_premium_saas.md) | Obsidian-glass dashboards, live animated charts, pipelines, KPI cards, cursor clicks |
| **Strategy, Psychology, Chess, Mindset, High-Contrast** | [08_iman_gadzhi.md](references/08_iman_gadzhi.md) | Strategic moves, attention/focus metaphors, moody dark-luxury symbolic visuals |
| **Punchline Quotes, Rhythm Callouts, Hook Typography** | [09_kinetic_text.md](references/09_kinetic_text.md) | Punchy word-by-word reveals synced to spoken emphasis, dynamic kinetic type |
| **Floating Cards, App Pop-Ups, Trackers, Notifications** | [10_widgets_popups.md](references/10_widgets_popups.md) | Streaming/platform pop-ups, trackers, rounded-corner glass widget overlays |

## Mandatory Cinema Quality Floor (ZERO Flat/Plastic 3D!)
Never render flat untextured polygons, primitive paper-dart planes, or cluttered blue sci-fi HUD boxes! Every bespoke animation MUST meet all 5 cinema pillars before encoding full frames:
1. **Real Satellite + Sculpted DEM Terrain & Continuous Context Geography (Maps & 3D Scenes):**
   - **NEVER** render a floating country cutout in an empty black void or rely on monochrome mud textures!
   - For any **Map / Flight / Geopolitics** shot, combine **3 free zero-key data layers**:
     1. **Real Elevation DEM (`AWS Terrarium`):** `https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png` (`480×270`+ displaced mesh + multi-angle AO + micro-grain normal map).
     2. **Real High-Res Satellite Color (`Esri World Imagery`):** `https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}` (or **NASA VIIRS Black Marble** for night-city-lights maps!) — keep surrounding context countries (e.g. Canada/Mexico) visible at dimmed `~36%` contrast with seamless feathered edges into midnight backdrop, deep royal-sapphire wind-rippled ocean + turquoise coastal shelves!
     3. **Razor-Sharp 3D Vector Borders (`TopoJSON` → `TubeGeometry` / `LineSegments`):** Drape true vector borders onto the 3D terrain elevation (**NEVER** rasterized emissive edge masks that stretch into pixelated teeth!).
2. **Studio HDRI Reflections (`RoomEnvironment` + `PMREMGenerator`) & Sculpted 3D Props:**
   - ALWAYS attach a real Studio Softbox IBL (`RoomEnvironment` via `PMREMGenerator`) so clearcoat lacquered red-and-brass 3D pins, brushed-metal commercial airliners (with crimson livery, cockpit glass, swept-back wings, turbofans), and glossy ocean shelves gleam physically — while dialing `terrainMat.envMapIntensity = 0.24` so the map stays velvety and rich!
   - Add **moving soft ground shadows** tracking directly below flying aircraft + subtle drifting translucent **3D high-altitude cloud wisps** for true aerial scale!
3. **Real Cinema Optical Post-Processing (`EffectComposer`):**
   - ALWAYS wire Three.js `EffectComposer`: `RenderPass` → **High-Threshold HDR `UnrealBloomPass` (`threshold >= 1.25`)** so ONLY true emissive gold arcs bloom (NEVER blowing out white aircraft paint!) → custom **Macro Tilt-Shift Depth-of-Field Bokeh + Museum Corner Vignette + 35mm Film Grain `ShaderPass`** → `OutputPass` (`ACESFilmicToneMapping`).
4. **3D World-Space Cartographic Typography + Gallery Restraint (ZERO Cheesy HUD Boxes!):**
   - Place city/country names as **crisp HiDPI 3D world-space planes hovering cleanly on the landscape** in true 3D perspective (exact Atlas/Netflix documentary look!) plus a restrained top-center editorial header flanked by thin gold rules — ZERO cluttered sci-fi boxes!
5. **Mandatory 3-Frame Hero Still Gate BEFORE Full 180-Frame Render:**
   - ALWAYS render 3 test frames (`--test-frame` early, mid, hero-end), convert to compact `.jpg` (`< 300 KB`), and visually inspect ALL 3 via `read_file` to catch aircraft exposure blowout, ocean seam lines, border clipping, or edge crops BEFORE rendering the full shot!

## Local Rendering Engine Priority (ZERO Paid AI Video!)
Render every bespoke animation **100% locally** at exact `30fps` integer frame counts (`nb_read_packets == shot.nf`) in the user's chosen aspect ratio (`16:9` `1920×1080`, `9:16` `1080×1920`, etc.):
1. **Maps, Vox Paper/Timeline Cutouts, Premium SaaS, Apple UI, Kinetic Text, Widgets, Diagrams:**
   - Use **Headless Chrome CDP (`e:\SKILL\tools\v3_3d_engine\cdp_three_render.mjs` / `v3_cdp_render.mjs` with GPU `--gl d3d11`) + Three.js (`e:\SKILL\three.js`, full `EffectComposer` + PBR + Bloom + Tilt-Shift DoF)** OR **`givemotion`** — cinema-grade, fast (`~20–35s` per 6s shot on Intel UHD 620!), zero flicker, deterministic `window.__renderAt(t, frame, totalFrames)`!
   - When the user enabled **CapCut Desktop Editable Draft Export**, pass `--alpha-out <card_alpha.mov>` to simultaneously emit a transparent **ProRes 4444 Alpha `.mov`** for CapCut Overlay Track 2!
2. **True Sculpted / Physical 3D Hero Stills or Heavy Raytraced Assets:**
   - Use local **Blender 5.3** (`BLENDER_EEVEE` / `CYCLES` — benchmark 1 frame first on integrated GPUs; ideal for baking 4K hero plates/textures or short hero turns!) + `forma-3d` for hard-surface `.glb` props.
3. **Custom Plate / Illustrated Artwork (If Needed):**
   - Use built-in `image-generator` (Nano Banana) ONLY when a stylized illustration/plate texture is explicitly needed for a Vox/2D/3D scene — **NEVER** launch paid hosted AI video jobs!
4. **Sync & QA:**
   - Bind every reveal, pin drop, spline arrival, and text wipe to exact Whisper word timestamps (`±0.08s`), add matching subtle warm Vault SFX (`whoosh`, `paper`, `marker`, `dry click`), and inspect a compact `.jpg` (`< 300 KB`) decoded QA contact sheet before final assembly!
