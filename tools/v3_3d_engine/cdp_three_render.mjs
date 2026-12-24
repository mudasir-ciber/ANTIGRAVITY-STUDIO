/**
 * Zero-Dependency Local HTTP + Headless Chrome CDP -> FFmpeg Three.js/CSS3D Renderer
 * Serves E:/SKILL over 127.0.0.1 (so Three.js ES modules + fonts load with ZERO CORS issues!),
 * drives window.__renderAt(t, frame, totalFrames) deterministically at exact 30fps,
 * and encodes 1920x1080 crf 15 MP4 (or transparent alpha MOV/PNGs when --alpha is set).
 */
import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import { spawn } from "node:child_process";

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
const ROOT = "e:\\SKILL";
const REL_URL = args.url; // e.g. /projects/f1_trailer/3d/f1_wheel_3d.html
const TOTAL_FRAMES = parseInt(args.frames || "75", 10);
const FPS = parseInt(args.fps || "30", 10);
const WIDTH = parseInt(args.width || "1920", 10);
const HEIGHT = parseInt(args.height || "1080", 10);
const OUT_PATH = path.resolve(args.out);
const TEST_FRAME = args["test-frame"] !== undefined ? parseInt(args["test-frame"], 10) : null;
const TEST_FRAMES = args["test-frames"] ? args["test-frames"].split(",").map(s => parseInt(s.trim(), 10)) : null;
const ALPHA = args.alpha === "true";
const CONFIG_JSON = args.config ? fs.readFileSync(path.resolve(args.config), "utf-8") : "{}";
const CDP_PORT = parseInt(args.port || String(9310 + Math.floor(Math.random() * 400)), 10);
const CHROME_EXE = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe";
function loadGpuProfile() {
  const p = path.join(ROOT, "tools", "gpu_profile.json");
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
// GPU mode: --gl d3d11 (Intel/AMD/NVIDIA GPU via ANGLE) | --gl swiftshader (CPU fallback). Env AGY_GL also honored.
const GL_MODE = (args.gl || process.env.AGY_GL || GPU_PROFILE.chrome_gl || "d3d11").toLowerCase();
const ENC_MODE = (args.encoder || process.env.AGY_ENCODER || "auto").toLowerCase();

const MIME = {
  ".html": "text/html; charset=utf-8",
  ".js": "application/javascript; charset=utf-8",
  ".mjs": "application/javascript; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".ttf": "font/ttf",
  ".woff2": "font/woff2",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".svg": "image/svg+xml",
};

function startServer() {
  return new Promise((resolve) => {
    const srv = http.createServer((req, res) => {
      const urlPath = decodeURIComponent((req.url || "/").split("?")[0]);
      const full = path.join(ROOT, urlPath.replace(/^\/+/, ""));
      if (!full.startsWith(ROOT) || !fs.existsSync(full) || fs.statSync(full).isDirectory()) {
        console.error("HTTP 404:", urlPath, "->", full);
        res.writeHead(404);
        res.end("Not found");
        return;
      }
      const ext = path.extname(full).toLowerCase();
      res.writeHead(200, { "Content-Type": MIME[ext] || "application/octet-stream" });
      fs.createReadStream(full).pipe(res);
    });
    srv.listen(0, "127.0.0.1", () => resolve({ srv, port: srv.address().port }));
  });
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function waitForCDP(port, timeoutMs = 20000) {
  const t0 = Date.now();
  while (Date.now() - t0 < timeoutMs) {
    try {
      const r = await fetch(`http://127.0.0.1:${port}/json/list`);
      if (r.ok) {
        const list = await r.json();
        const p = list.find((x) => x.type === "page" && x.webSocketDebuggerUrl);
        if (p) return p.webSocketDebuggerUrl;
      }
    } catch {}
    await sleep(120);
  }
  throw new Error("Timed out waiting for Chrome CDP");
}

class CDP {
  constructor(wsUrl) {
    this.ws = new WebSocket(wsUrl);
    this.id = 0;
    this.pending = new Map();
    this.ready = new Promise((res, rej) => {
      this.ws.addEventListener("open", res);
      this.ws.addEventListener("error", rej);
    });
    this.ws.addEventListener("message", (ev) => {
      const m = JSON.parse(ev.data);
      if (m.id && this.pending.has(m.id)) {
        const { res, rej } = this.pending.get(m.id);
        this.pending.delete(m.id);
        if (m.error) rej(new Error(m.error.message || JSON.stringify(m.error)));
        else res(m.result);
      }
    });
  }
  send(method, params = {}) {
    const id = ++this.id;
    return new Promise((res, rej) => {
      this.pending.set(id, { res, rej });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }
  close() { try { this.ws.close(); } catch {} }
}

async function main() {
  fs.mkdirSync(path.dirname(OUT_PATH), { recursive: true });
  const { srv, port: httpPort } = await startServer();
  const userDataDir = fs.mkdtempSync(path.join(os.tmpdir(), "cdp_three_"));

  const chrome = spawn(CHROME_EXE, [
    "--headless=new",
    `--remote-debugging-port=${CDP_PORT}`,
    `--user-data-dir=${userDataDir}`,
    `--window-size=${WIDTH},${HEIGHT}`,
    "--force-device-scale-factor=1",
    "--hide-scrollbars",
    "--use-gl=angle",
    ...(GL_MODE === "swiftshader"
      ? ["--use-angle=swiftshader", "--enable-unsafe-swiftshader"]
      : ["--use-angle=d3d11", "--enable-gpu-rasterization", "--enable-zero-copy"]),
    "--ignore-gpu-blocklist",
    "--disable-background-timer-throttling",
    "--no-first-run",
    "--no-default-browser-check",
    "about:blank",
  ], { stdio: "ignore" });

  let cdp = null;
  let ff = null;
  try {
    const wsUrl = await waitForCDP(CDP_PORT);
    cdp = new CDP(wsUrl);
    await cdp.ready;
    await cdp.send("Page.enable");
    await cdp.send("Runtime.enable");
    await cdp.send("Emulation.setDeviceMetricsOverride", {
      width: WIDTH, height: HEIGHT, deviceScaleFactor: 1, mobile: false,
    });
    if (ALPHA) {
      await cdp.send("Emulation.setDefaultBackgroundColorOverride", {
        color: { r: 0, g: 0, b: 0, a: 0 },
      });
    }

    // Capture browser JS errors for instant diagnosis
    const pageErrors = [];
    cdp.ws.addEventListener("message", (ev) => {
      try {
        const msg = JSON.parse(ev.data);
        if (msg.method === "Runtime.exceptionThrown") {
          pageErrors.push(msg.params?.exceptionDetails?.exception?.description || msg.params?.exceptionDetails?.text || "JS exception");
        } else if (msg.method === "Runtime.consoleAPICalled" && msg.params?.type === "error") {
          pageErrors.push((msg.params.args || []).map(a => a.value || a.description).join(" "));
        }
      } catch {}
    });

    const url = `http://127.0.0.1:${httpPort}${REL_URL}`;
    await cdp.send("Page.navigate", { url });

    // Wait for window.__ready === true (up to 35s for heavy DEM textures)
    let ready = false;
    for (let i = 0; i < 350; i++) {
      const r = await cdp.send("Runtime.evaluate", {
        expression: "window.__ready === true && typeof window.__renderAt === 'function'",
        returnByValue: true,
      });
      if (r.result && r.result.value === true) { ready = true; break; }
      if (pageErrors.length > 0) break;
      await sleep(100);
    }
    if (!ready) {
      const err = await cdp.send("Runtime.evaluate", { expression: "window.__err || 'not ready'", returnByValue: true });
      throw new Error(`Page did not become ready: ${err.result?.value} | console: ${pageErrors.join(" ; ")}`);
    }

    // Apply config if window.__setConfig exists
    await cdp.send("Runtime.evaluate", {
      expression: `if (typeof window.__setConfig === 'function') window.__setConfig(${CONFIG_JSON});`,
    });

    if (TEST_FRAMES && TEST_FRAMES.length > 0) {
      const outDir = path.dirname(OUT_PATH);
      for (const fIdx of TEST_FRAMES) {
        const t = fIdx / FPS;
        await cdp.send("Runtime.evaluate", {
          expression: `window.__renderAt(${t.toFixed(6)}, ${fIdx}, ${TOTAL_FRAMES})`,
          awaitPromise: true,
        });
        const shot = await cdp.send("Page.captureScreenshot", { format: "png", omitBackground: ALPHA });
        const fp = path.join(outDir, `hero_f${fIdx}.png`);
        fs.writeFileSync(fp, Buffer.from(shot.data, "base64"));
        console.log(`TEST FRAME -> ${fp}`);
      }
      return;
    }

    if (TEST_FRAME !== null) {
      const t = TEST_FRAME / FPS;
      await cdp.send("Runtime.evaluate", {
        expression: `window.__renderAt(${t.toFixed(6)}, ${TEST_FRAME}, ${TOTAL_FRAMES})`,
        awaitPromise: true,
      });
      const shot = await cdp.send("Page.captureScreenshot", { format: "png", omitBackground: ALPHA });
      fs.writeFileSync(OUT_PATH, Buffer.from(shot.data, "base64"));
      console.log(`TEST FRAME -> ${OUT_PATH}`);
      return;
    }

    const ffArgs = [
      "-y", "-hide_banner", "-loglevel", "error",
      "-f", "image2pipe", "-vcodec", "png", "-r", String(FPS), "-i", "pipe:0",
    ];
    if (ALPHA) {
      ffArgs.push("-c:v", "png", "-pix_fmt", "rgba", "-r", String(FPS), OUT_PATH);
    } else {
      const encArgs = (ENC_MODE === "cpu" || !Array.isArray(GPU_PROFILE.ffmpeg_video_args))
        ? ["-c:v", "libx264", "-preset", "fast", "-crf", "15", "-pix_fmt", "yuv420p"]
        : GPU_PROFILE.ffmpeg_video_args;
      ffArgs.push(
        ...encArgs,
        "-profile:v", "high", "-level:v", "4.1",
        "-r", String(FPS),
        "-video_track_timescale", "15360",
        "-movflags", "+faststart", OUT_PATH
      );
    }
    ff = spawn("ffmpeg", ffArgs, { stdio: ["pipe", "inherit", "inherit"] });
    const ffDone = new Promise((res, rej) => {
      ff.on("exit", (code) => (code === 0 ? res() : rej(new Error(`ffmpeg exited ${code}`))));
    });

    const t0 = Date.now();
    for (let f = 0; f < TOTAL_FRAMES; f++) {
      const t = f / FPS;
      await cdp.send("Runtime.evaluate", {
        expression: `window.__renderAt(${t.toFixed(6)}, ${f}, ${TOTAL_FRAMES})`,
        awaitPromise: true,
      });
      const shot = await cdp.send("Page.captureScreenshot", { format: "png", omitBackground: ALPHA });
      const buf = Buffer.from(shot.data, "base64");
      if (!ff.stdin.write(buf)) {
        await new Promise((r) => ff.stdin.once("drain", r));
      }
      if ((f + 1) % 30 === 0 || f === TOTAL_FRAMES - 1) {
        console.log(`  [${f + 1}/${TOTAL_FRAMES}] elapsed=${((Date.now() - t0) / 1000).toFixed(1)}s`);
      }
    }
    ff.stdin.end();
    await ffDone;
    console.log(`RENDERED -> ${OUT_PATH} (${TOTAL_FRAMES}f @ ${FPS}fps, gl=${GL_MODE}, enc=${ALPHA ? "png-rgba" : (ENC_MODE === "cpu" ? "libx264" : GPU_PROFILE.encoder)})`);
  } finally {
    if (cdp) cdp.close();
    try { chrome.kill(); } catch {}
    srv.close();
    try { fs.rmSync(userDataDir, { recursive: true, force: true }); } catch {}
  }
}

main().catch((e) => {
  console.error("FATAL:", e);
  process.exit(1);
});
