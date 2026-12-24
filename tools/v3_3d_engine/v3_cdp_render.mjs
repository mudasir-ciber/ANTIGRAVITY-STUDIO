/**
 * Zero-Dependency Headless Chrome CDP -> FFmpeg Direct 3D Alpha Compositor
 * Renders deterministic 1920x1080 @ 30fps CSS3D/SVG/Canvas HTML motion graphics
 * frame-by-frame via window.__renderAt(t, frame, totalFrames) with omitBackground=true,
 * piping transparent RGBA PNGs directly into FFmpeg to composite over blurred/clean F1 footage!
 *
 * Usage:
 *   node v3_cdp_render.mjs --html <path> --config <jsonPath> --frames <nf> --out <out.mp4>
 *        --bg <bg.mp4> [--ss 0] [--bg-mode blur|clean|outro] [--blur-rects "x,y,w,h;..."]
 *        [--vig <vignette.png>] [--fade-out 0.8] [--port 9222]
 */
import { spawn } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
function loadGpuProfile() {
  const p = path.resolve(__dirname, "..", "gpu_profile.json");
  try {
    if (fs.existsSync(p)) return JSON.parse(fs.readFileSync(p, "utf-8"));
  } catch {}
  return {
    vendor: "cpu",
    encoder: "libx264",
    ffmpeg_video_args: ["-c:v", "libx264", "-preset", "fast", "-crf", "15", "-pix_fmt", "yuv420p"],
    chrome_gl: "d3d11",
  };
}
const GPU_PROFILE = loadGpuProfile();

function parseArgs(argv) {
  const out = {};
  for (let i = 2; i < argv.length; i++) {
    const k = argv[i];
    if (k.startsWith("--")) {
      const key = k.slice(2);
      const val = (i + 1 < argv.length && !argv[i + 1].startsWith("--")) ? argv[++i] : "true";
      out[key] = val;
    }
  }
  return out;
}

const args = parseArgs(process.argv);
const HTML_PATH = path.resolve(args.html);
const CFG_PATH = args.config ? path.resolve(args.config) : null;
const TOTAL_FRAMES = parseInt(args.frames, 10);
const FPS = parseInt(args.fps || "30", 10);
const OUT_MP4 = path.resolve(args.out);
const ALPHA_ONLY = args["alpha-only"] === "true" || args.alpha === "true" || (!args.bg && OUT_MP4.toLowerCase().endsWith(".mov"));
const ALPHA_OUT = args["alpha-out"] ? path.resolve(args["alpha-out"]) : null;
const BG_PATH = args.bg ? path.resolve(args.bg) : null;
const BG_SS = parseFloat(args.ss || "0");
const BG_MODE = args["bg-mode"] || "blur"; // blur | clean | outro
const VIG_PATH = args.vig ? path.resolve(args.vig) : null;
const FADE_OUT = parseFloat(args["fade-out"] || "0");
const FADE_IN = parseFloat(args["fade-in"] || "0");
const BLUR_RECTS = (args["blur-rects"] || "").split(";").filter(Boolean).map(s => s.split(",").map(Number));
const PORT = parseInt(args.port || String(9220 + Math.floor(Math.random() * 500)), 10);
const TIMESCALE = String(args.timescale || "30000");
const GL_MODE = (args.gl || process.env.AGY_GL || GPU_PROFILE.chrome_gl || "d3d11").toLowerCase();
const ENC_MODE = (args.encoder || process.env.AGY_ENCODER || "auto").toLowerCase();
const CHROME_EXE = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe";

const userDataDir = fs.mkdtempSync(path.join(os.tmpdir(), "cdp3d_"));

async function sleep(ms) {
  return new Promise(r => setTimeout(r, ms));
}

async function waitForCDP(port, timeoutMs = 15000) {
  const t0 = Date.now();
  while (Date.now() - t0 < timeoutMs) {
    try {
      const res = await fetch(`http://127.0.0.1:${port}/json/list`);
      if (res.ok) {
        const list = await res.json();
        const page = list.find(t => t.type === "page" && t.webSocketDebuggerUrl);
        if (page) return page.webSocketDebuggerUrl;
      }
    } catch {}
    await sleep(120);
  }
  throw new Error(`Timed out waiting for Chrome CDP on port ${port}`);
}

class CDPClient {
  constructor(wsUrl) {
    this.ws = new WebSocket(wsUrl);
    this.id = 0;
    this.pending = new Map();
    this.ready = new Promise((resolve, reject) => {
      this.ws.addEventListener("open", resolve);
      this.ws.addEventListener("error", reject);
    });
    this.ws.addEventListener("message", ev => {
      const msg = JSON.parse(ev.data);
      if (msg.id && this.pending.has(msg.id)) {
        const { resolve, reject } = this.pending.get(msg.id);
        this.pending.delete(msg.id);
        if (msg.error) reject(new Error(msg.error.message || JSON.stringify(msg.error)));
        else resolve(msg.result);
      }
    });
  }
  send(method, params = {}) {
    const id = ++this.id;
    return new Promise((resolve, reject) => {
      this.pending.set(id, { resolve, reject });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }
  close() {
    try { this.ws.close(); } catch {}
  }
}

function buildLogoBlurs(fcParts, inLbl, rects) {
  let cur = inLbl;
  rects.forEach((r, idx) => {
    let [x, y, w, h] = r.map(v => Math.round(v));
    x = Math.max(0, Math.min(1912, x));
    y = Math.max(0, Math.min(1072, y));
    w = Math.max(8, Math.min(1920 - x, w));
    h = Math.max(8, Math.min(1080 - y, h));
    const rad = Math.max(2, Math.min(22, Math.floor(Math.min(w, h) / 4) - 1));
    fcParts.push(`[${cur}]split=2[lm${idx}][lb${idx}]`);
    fcParts.push(`[lb${idx}]crop=${w}:${h}:${x}:${y},boxblur=${rad}:2[lbl${idx}]`);
    fcParts.push(`[lm${idx}][lbl${idx}]overlay=${x}:${y}[lo${idx}]`);
    cur = `lo${idx}`;
  });
  return cur;
}

async function main() {
  const dur = TOTAL_FRAMES / FPS;
  const chrome = spawn(CHROME_EXE, [
    "--headless=new",
    `--remote-debugging-port=${PORT}`,
    `--user-data-dir=${userDataDir}`,
    "--window-size=1920,1080",
    "--force-device-scale-factor=1",
    "--hide-scrollbars",
    "--use-gl=angle",
    ...(GL_MODE === "swiftshader"
      ? ["--use-angle=swiftshader", "--enable-unsafe-swiftshader"]
      : ["--use-angle=d3d11", "--enable-gpu-rasterization", "--enable-zero-copy"]),
    "--ignore-gpu-blocklist",
    "--disable-background-timer-throttling",
    "--disable-renderer-backgrounding",
    "--allow-file-access-from-files",
    "--no-first-run",
    "--no-default-browser-check",
    "about:blank",
  ], { stdio: "ignore" });

  let cdp = null;
  let ff = null;
  try {
    const wsUrl = await waitForCDP(PORT);
    cdp = new CDPClient(wsUrl);
    await cdp.ready;

    await cdp.send("Page.enable");
    await cdp.send("Runtime.enable");
    await cdp.send("Emulation.setDeviceMetricsOverride", {
      width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false,
    });
    await cdp.send("Emulation.setDefaultBackgroundColorOverride", {
      color: { r: 0, g: 0, b: 0, a: 0 },
    });

    const fileUrl = "file:///" + HTML_PATH.replace(/\\/g, "/");
    await cdp.send("Page.navigate", { url: fileUrl });

    // Wait until document & fonts & images are fully ready
    for (let i = 0; i < 100; i++) {
      const r = await cdp.send("Runtime.evaluate", {
        expression: "document.readyState === 'complete' && typeof window.__renderAt === 'function'",
        returnByValue: true,
      });
      if (r.result && r.result.value === true) break;
      await sleep(50);
    }

    // Pass scene configuration JSON if provided
    if (CFG_PATH) {
      const cfgJson = fs.readFileSync(CFG_PATH, "utf-8");
      await cdp.send("Runtime.evaluate", {
        expression: `(async () => { if (window.__initScene) await window.__initScene(${cfgJson}); await document.fonts.ready; return true; })()`,
        awaitPromise: true,
        returnByValue: true,
      });
    } else {
      await cdp.send("Runtime.evaluate", {
        expression: "(async () => { await document.fonts.ready; return true; })()",
        awaitPromise: true,
        returnByValue: true,
      });
    }

    // Start FFmpeg process(es): either standalone True-3D Transparent ProRes 4444 Alpha .mov,
    // or composited MP4 (optionally tee-ing a simultaneous True-3D Alpha .mov for CapCut Track 2!).
    let ffAlpha = null;
    let ffAlphaDone = Promise.resolve();
    const spawnAlphaFF = (alphaPath) => {
      const aArgs = [
        "-y", "-v", "error",
        "-f", "image2pipe", "-vcodec", "png", "-framerate", String(FPS), "-i", "pipe:0",
        "-frames:v", String(TOTAL_FRAMES),
        "-r", String(FPS),
        "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le",
        "-vendor", "apl0", "-an",
        alphaPath,
      ];
      const proc = spawn("ffmpeg", aArgs, { stdio: ["pipe", "inherit", "inherit"] });
      const done = new Promise((resolve, reject) => {
        proc.on("exit", code => code === 0 ? resolve() : reject(new Error(`FFmpeg alpha exited ${code}`)));
        proc.on("error", reject);
      });
      return { proc, done };
    };

    let ffDone = Promise.resolve();
    if (ALPHA_ONLY) {
      const a = spawnAlphaFF(OUT_MP4);
      ff = a.proc;
      ffDone = a.done;
    } else {
      const ffInputs = [
        "-stream_loop", "-1", "-ss", BG_SS.toFixed(2), "-i", BG_PATH,
        "-f", "image2pipe", "-vcodec", "png", "-framerate", String(FPS), "-i", "pipe:0",
      ];
      let nextIn = 2;
      if (VIG_PATH) {
        ffInputs.push("-loop", "1", "-t", (dur + 0.6).toFixed(2), "-i", VIG_PATH);
      }

      const fc = [
        `[0:v]scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,fps=${FPS},tpad=stop_mode=clone:stop_duration=3[b0]`
      ];
      let cur = buildLogoBlurs(fc, "b0", BLUR_RECTS);

      if (BG_MODE === "blur") {
        fc.push(`[${cur}]gblur=sigma=16,eq=brightness=-0.24:saturation=0.72[bg_st]`);
        cur = "bg_st";
      } else if (BG_MODE === "outro") {
        fc.push(`[${cur}]gblur=sigma=20,eq=brightness=-0.20:saturation=0.80[bg_st]`);
        cur = "bg_st";
      }

      if (VIG_PATH) {
        fc.push(`[${cur}][${nextIn}:v]overlay=0:0[bg_v]`);
        cur = "bg_v";
      }

      if (FADE_IN > 0) {
        fc.push(`[${cur}]fade=t=in:st=0.0:d=${FADE_IN.toFixed(2)}[bg_fi]`);
        cur = "bg_fi";
      }

      fc.push(`[${cur}][1:v]overlay=0:0:shortest=0[comp]`);
      cur = "comp";

      if (FADE_OUT > 0) {
        const foSt = Math.max(0.5, dur - FADE_OUT);
        fc.push(`[${cur}]fade=t=out:st=${foSt.toFixed(2)}:d=${FADE_OUT.toFixed(2)}[vout]`);
        cur = "vout";
      }

      const encArgs = (ENC_MODE === "cpu" || !Array.isArray(GPU_PROFILE.ffmpeg_video_args))
        ? ["-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p"]
        : GPU_PROFILE.ffmpeg_video_args;

      const ffArgs = [
        "-y", "-v", "error",
        ...ffInputs,
        "-filter_complex", fc.join(";"),
        "-map", `[${cur}]`,
        "-frames:v", String(TOTAL_FRAMES),
        "-r", String(FPS),
        "-video_track_timescale", TIMESCALE,
        ...encArgs,
        "-profile:v", "high", "-level:v", "4.1",
        "-an",
        OUT_MP4,
      ];
      ff = spawn("ffmpeg", ffArgs, { stdio: ["pipe", "inherit", "inherit"] });
      ffDone = new Promise((resolve, reject) => {
        ff.on("exit", code => code === 0 ? resolve() : reject(new Error(`FFmpeg exited ${code}`)));
        ff.on("error", reject);
      });
      if (ALPHA_OUT) {
        const a = spawnAlphaFF(ALPHA_OUT);
        ffAlpha = a.proc;
        ffAlphaDone = a.done;
      }
    }

    // Step through every exact integer frame deterministically!
    for (let f = 0; f < TOTAL_FRAMES; f++) {
      const t = f / FPS;
      await cdp.send("Runtime.evaluate", {
        expression: `window.__renderAt(${t.toFixed(6)}, ${f}, ${TOTAL_FRAMES})`,
        returnByValue: true,
      });
      const shot = await cdp.send("Page.captureScreenshot", {
        format: "png",
        omitBackground: true,
        fromSurface: true,
      });
      const buf = Buffer.from(shot.data, "base64");
      if (!ff.stdin.write(buf)) {
        await new Promise(r => ff.stdin.once("drain", r));
      }
      if (ffAlpha && !ffAlpha.stdin.write(buf)) {
        await new Promise(r => ffAlpha.stdin.once("drain", r));
      }
    }
    ff.stdin.end();
    if (ffAlpha) ffAlpha.stdin.end();
    await Promise.all([ffDone, ffAlphaDone]);
    console.log(`[CDP3D] OK ${path.basename(OUT_MP4)}${ALPHA_OUT ? " + " + path.basename(ALPHA_OUT) : ""} (${TOTAL_FRAMES} exact frames @ ${FPS}fps, gl=${GL_MODE}, alpha=${ALPHA_ONLY || !!ALPHA_OUT})`);
  } finally {
    if (cdp) cdp.close();
    try { chrome.kill(); } catch {}
    await sleep(150);
    try { fs.rmSync(userDataDir, { recursive: true, force: true }); } catch {}
  }
}

main().catch(err => {
  console.error("[CDP3D ERROR]", err);
  process.exit(1);
});
