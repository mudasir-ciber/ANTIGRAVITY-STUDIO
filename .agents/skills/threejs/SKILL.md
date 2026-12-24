---
name: threejs
description: Build 3D scenes, animations, camera choreography, PBR materials, lighting, shaders (GLSL/TSL), 3D typography, particle systems, and post-processing effects using the locally installed Three.js (v0.187.0) library in E:/SKILL/three.js. Use when creating 3D video scenes, product renders, motion graphics, architectural/data visualizations, or 3D film styles (including with Lemo-Opuscar).
---

# Three.js (Local Installation)

Three.js (`mrdoob/three.js` v0.187.0) is installed locally at `E:/SKILL/three.js`.

## Key Local Paths
- **Core ES module**: `E:/SKILL/three.js/build/three.module.js`
- **WebGPU / TSL builds**: `E:/SKILL/three.js/build/three.webgpu.js`, `E:/SKILL/three.js/build/three.tsl.js`
- **CommonJS build**: `E:/SKILL/three.js/build/three.cjs`
- **Official addons (`examples/jsm`)**: `E:/SKILL/three.js/examples/jsm/`
  - Loaders: `loaders/GLTFLoader.js`, `loaders/RGBELoader.js`, `loaders/FontLoader.js`, `loaders/SVGLoader.js`
  - Post-processing: `postprocessing/EffectComposer.js`, `RenderPass.js`, `UnrealBloomPass.js`, `BokehPass.js`, `ShaderPass.js`, `OutputPass.js`
  - Geometries: `geometries/TextGeometry.js`, `geometries/RoundedBoxGeometry.js`
  - Environments & Controls: `environments/RoomEnvironment.js`, `controls/OrbitControls.js`
- **3D Fonts**: `E:/SKILL/three.js/examples/fonts/` (Helvetiker, Optimer, Gentilis, Droid)
- **Docs & TSL reference**: `E:/SKILL/three.js/docs/`, `E:/SKILL/three.js/tsl/`

## Video Creation Guidelines
1. **Deterministic frame rendering**: Always drive every camera path, object transform, shader uniform, and particle position strictly from frame time `t` (never `Date.now()`, `performance.now()`, or unseeded `Math.random()`).
2. **Cinema-grade lighting & tone mapping**: Use `ACESFilmicToneMapping`, HDRI or `RoomEnvironment` IBL reflections, physically based `MeshStandardMaterial` / `MeshPhysicalMaterial`, and soft shadows.
3. **Post-processing**: Use `EffectComposer` with `UnrealBloomPass`, subtle depth-of-field, and `OutputPass` (or Lemo-Opuscar's `core/three/post.js` when working inside a Lemo-Opuscar film).
4. **Headless rendering**: Render frame-by-frame via Playwright Chromium (`preserveDrawingBuffer: true` if capturing canvas directly, or full-page screenshot capture) and encode with FFmpeg.
