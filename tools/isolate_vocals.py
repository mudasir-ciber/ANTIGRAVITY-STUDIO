"""
Reusable Copyright-Safe AI Vocal Isolator powered by Meta Research Demucs (htdemucs, CPU).
Strips copyrighted TV/background music from any real-voice video or audio clip, outputting
clean isolated human vocals ready for mixing over licensed Epidemic Sound music!

Usage:
  e:\SKILL\demucs\.venv\Scripts\python.exe e:\SKILL\tools\isolate_vocals.py \
      --in clip.mp4 --out clip_vocals.wav [--ss 12.5 --t 8.0] [--model htdemucs]
"""
import argparse, pathlib, shutil, subprocess, sys, tempfile
import soundfile as sf
import torch
from demucs.pretrained import get_model
from demucs.apply import apply_model
import numpy as np

DEMUCS_PY = pathlib.Path(r"e:\SKILL\demucs\.venv\Scripts\python.exe")


def isolate_vocals(in_path: pathlib.Path, out_path: pathlib.Path, ss: float = None, dur: float = None, model_name: str = "htdemucs"):
    assert in_path.exists(), f"Input not found: {in_path}"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="demucs_iso_") as tmpdir:
        tmp_wav = pathlib.Path(tmpdir) / "input_44k.wav"
        cmd = ["ffmpeg", "-y", "-v", "error"]
        if ss is not None:
            cmd += ["-ss", f"{ss:.3f}"]
        cmd += ["-i", str(in_path)]
        if dur is not None:
            cmd += ["-t", f"{dur:.3f}"]
        cmd += ["-vn", "-ac", "2", "-ar", "44100", "-c:a", "pcm_f32le", str(tmp_wav)]
        subprocess.run(cmd, check=True)

        # Load via soundfile directly (avoids torchaudio/torchcodec backend breakage on Windows!)
        audio_np, sr = sf.read(str(tmp_wav), dtype="float32", always_2d=True)
        # Shape: (channels, samples)
        wav = torch.from_numpy(audio_np.T).unsqueeze(0)  # (1, 2, N)

        model = get_model(model_name)
        model.cpu()
        model.eval()

        # Normalize for optimal Demucs separation
        ref = wav.mean(dim=1, keepdim=True)
        mean = ref.mean(dim=-1, keepdim=True)
        std = ref.std(dim=-1, keepdim=True).clamp(min=1e-6)
        wav_norm = (wav - mean) / std

        with torch.no_grad():
            sources = apply_model(model, wav_norm, device="cpu", split=True, overlap=0.25, progress=False)
        sources = sources * std.unsqueeze(1) + mean.unsqueeze(1)

        voc_idx = model.sources.index("vocals")
        vocals = sources[0, voc_idx].cpu().numpy().T  # (N, 2)
        vocals = np.clip(vocals, -0.99, 0.99)

        sf.write(str(out_path), vocals, sr, subtype="PCM_16")
        print(f"[DEMUCS OK] Isolated clean vocals ({len(vocals)/sr:.2f}s) -> {out_path}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="in_file", required=True)
    ap.add_argument("--out", dest="out_file", required=True)
    ap.add_argument("--ss", type=float, default=None)
    ap.add_argument("--t", type=float, default=None)
    ap.add_argument("--model", default="htdemucs")
    args = ap.parse_args()
    isolate_vocals(pathlib.Path(args.in_file), pathlib.Path(args.out_file), args.ss, args.t, args.model)


if __name__ == "__main__":
    main()
