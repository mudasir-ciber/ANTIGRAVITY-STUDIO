---
name: openmontage
description: End-to-end agentic video production studio (OpenMontage) with 12 YAML production pipelines (explainer, cinematic, documentary-montage, animation, character-animation, clip-factory, podcast-repurpose, screen-demo, talking-head, avatar-spokesperson, localization-dub, hybrid), stage director skills, Backlot live storyboard UI, reference video analyst, free offline Piper TTS, Remotion Composer, HyperFrames Composer, and FFmpeg tools. Use when the user asks to produce a complete video end-to-end through structured pipelines, analyze a reference video to create a similar one, or run OpenMontage workflows.
---

# OpenMontage (Local Installation)

- **Repository**: `E:/SKILL/openmontage` (`OpenMontageInc/OpenMontage`)
- **Python environment**: `E:/SKILL/openmontage/.venv/Scripts/python.exe`
- **Remotion Composer**: `E:/SKILL/openmontage/remotion-composer`
- **Operating contract**: Read `E:/SKILL/openmontage/AGENT_GUIDE.md` first (Rule Zero: all production goes through a YAML pipeline in `pipeline_defs/` and stage director skills in `skills/pipelines/<pipeline>/`).

## Quick Commands (run from `E:/SKILL/openmontage`)

### 1. Preflight / Discover Available Tools & Providers
```powershell
cd E:\SKILL\openmontage
.\.venv\Scripts\python.exe -c "from tools.tool_registry import registry; import json; registry.discover(); print(json.dumps(registry.provider_menu(), indent=2))"
```

### 2. Reference Video Workflow ("Make a video like this")
- Read `E:/SKILL/openmontage/skills/meta/video-reference-analyst.md`
- Analyze pacing, transcript, structure, and keyframes before pitching 2–3 concepts.

### 3. Available Pipelines (`E:/SKILL/openmontage/pipeline_defs/`)
- `explainer`, `cinematic`, `documentary-montage`, `animation`, `character-animation`, `clip-factory`, `podcast-repurpose`, `screen-demo`, `talking-head`, `avatar-spokesperson`, `localization-dub`, `hybrid`

### 4. Backlot Live Storyboard & HyperFrames Note
- Backlot local storyboard server lives in `E:/SKILL/openmontage/backlot/`.
- For HyperFrames compositions on this Windows machine, prepend `E:\SKILL\hyperframes-cli\.node\node-v22.23.5-win-x64` to `PATH` (system Node is 22.14.0 while HyperFrames requires `>=22.19`).
- Optional cloud API keys (Veo, ElevenLabs, OpenAI, fal.ai, etc.) can be added to `E:/SKILL/openmontage/.env`.
