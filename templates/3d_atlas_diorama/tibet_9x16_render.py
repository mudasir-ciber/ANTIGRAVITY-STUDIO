import json, pathlib, re, subprocess

PROJ = pathlib.Path(r"e:\SKILL\projects\tibet_nofly_9x16")
SILENT_MP4 = PROJ / "tibet_9x16_silent.mp4"
VO_WAV = PROJ / "voiceover_master.wav"
MUS_SRC = pathlib.Path(r"E:\SKILL\MUSIC\youtube_audio_library_no_claim\01_dark_investigative_tension\faultlines_asher_fulero_ytal.mp3")
MUS_NORM = PROJ / "music_norm.wav"
MIX_RAW = PROJ / "audio_mix_raw.wav"
MIX_MASTER = PROJ / "audio_mix_master.wav"
FINAL_MP4 = PROJ / "Why_No_Plane_Flies_Over_Tibet_9x16_FINAL.mp4"
QA_SHEET = PROJ / "final_qa_6frames.jpg"

# Exact duration & integer frame count from voiceover_master.wav
pr_vo = subprocess.run([
    "ffprobe", "-v", "error", "-show_entries", "format=duration",
    "-of", "default=nw=1:nk=1", str(VO_WAV)
], capture_output=True, text=True, check=True)
DUR = float(pr_vo.stdout.strip())
TOTAL_FRAMES = int(round(DUR * 30.0))
print(f"[PLAN] 9:16 Vertical (1080x1920 @ 30fps) | {DUR:.3f}s | {TOTAL_FRAMES} exact frames", flush=True)

# 1. Render all 932 GPU frames (1080x1920 @ 30fps, Intel d3d11 + h264_qsv!)
print(f"[1/4] Rendering {TOTAL_FRAMES} exact 1080x1920 GPU frames...", flush=True)
subprocess.run([
    "node", r"e:\SKILL\tools\v3_3d_engine\cdp_three_render.mjs",
    "--url", "/projects/tibet_nofly_9x16/tibet_nofly_9x16.html",
    "--width", "1080", "--height", "1920",
    "--frames", str(TOTAL_FRAMES), "--fps", "30",
    "--out", str(SILENT_MP4),
], check=True)

# 2. Prepare compressed & vocal-pocket-EQ'd Zero-Claim tension music bed (-18 dB under voice!)
print("[2/4] Preparing compressed & vocal-pocket-EQ'd zero-claim documentary score...", flush=True)
subprocess.run([
    "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
    "-ss", "8.0", "-t", f"{DUR:.3f}", "-i", str(MUS_SRC),
    "-af", (
        "aformat=sample_rates=48000:channel_layouts=stereo,"
        "acompressor=threshold=-20dB:ratio=3:attack=20:release=250,"
        "loudnorm=I=-19.0:TP=-2.0:LRA=9,"
        "lowpass=f=5000,equalizer=f=2000:t=q:w=1.2:g=-4.5,"
        f"afade=t=in:st=0:d=1.0,afade=t=out:st={DUR-1.6:.3f}:d=1.6"
    ),
    "-ar", "48000", "-c:a", "pcm_s24le", str(MUS_NORM),
], check=True)

# 3. Mix Voiceover + Ducked Music (-17.5 dB gap) + Word-Synced Documentary SFX Hits + 2-Pass -14.5 LUFS Master!
print("[3/4] Mixing Voiceover + Tension Score + Word-Synced Cinema SFX + 2-pass -14.5 LUFS...", flush=True)
sfx_whoosh_soft  = r"E:\SKILL\SFX\epidemic\05_smooth_whooshes\designed_whoosh_soft_airy_073cf1.wav"
sfx_tibet_ign    = r"E:\SKILL\SFX\epidemic\06_cinema_impacts_subhits\designed_impact_cinematic_hit_impact_thud_thin_reverb_866b9c.wav"
sfx_everest_pin  = r"E:\SKILL\SFX\epidemic\06_cinema_impacts_subhits\designed_impact_cinematic_hit_impact_thud_thin_reverb_866b9c.wav"
sfx_ui_tick      = r"E:\SKILL\SFX\epidemic\01_saas_ui_clicks\mechanical_click_button_small_plastic_04_a45c1f.wav"
sfx_air_pass     = r"E:\SKILL\SFX\epidemic\06_cinema_impacts_subhits\swooshes_whoosh_classic_airy_cinematic_5ee53a.wav"
sfx_alert_click  = r"E:\SKILL\SFX\epidemic\01_saas_ui_clicks\user_interface_click_tech_button_05_3fae9d.wav"

# Exact Whisper-locked SFX cues (ms):
#  3550ms -> "none" (Tibet crimson perimeter ignites)
#  8600ms -> "15,000 feet" (Mount Everest red 3D pin impact!)
# 11250ms -> "New Delhi to Beijing" (Jet launch whoosh + pad click)
# 12950ms -> "cabin pressure drops" (alert tick + tense whoosh)
# 16100ms -> "ten thousand feet" (10,000 FT cyan glass ceiling descends)
# 22950ms -> "commercial jet detours" (Golden South & North detour sweep!)
# 29750ms -> "gravity." (Final subtle cinematic sub-thud lock)
fc = (
    "[0:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=1.0[vo];"
    "[1:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=0.19[mus];"
    "[2:a]aformat=sample_rates=48000:channel_layouts=stereo,lowpass=f=3600,volume=0.38,adelay=3550|3550[s_tibet];"
    "[3:a]aformat=sample_rates=48000:channel_layouts=stereo,lowpass=f=4000,volume=0.52,adelay=8600|8600[s_ev];"
    "[4:a]aformat=sample_rates=48000:channel_layouts=stereo,lowpass=f=3400,volume=0.36,adelay=11250|11250[s_pad];"
    "[5:a]aformat=sample_rates=48000:channel_layouts=stereo,lowpass=f=3600,volume=0.34,adelay=11350|11350[s_launch];"
    "[6:a]aformat=sample_rates=48000:channel_layouts=stereo,lowpass=f=3400,volume=0.38,adelay=12950|12950[s_alrt];"
    "[7:a]aformat=sample_rates=48000:channel_layouts=stereo,lowpass=f=3800,volume=0.36,adelay=16100|16100[s_ceil];"
    "[8:a]aformat=sample_rates=48000:channel_layouts=stereo,lowpass=f=3800,volume=0.40,adelay=23000|23000[s_detour];"
    "[9:a]aformat=sample_rates=48000:channel_layouts=stereo,lowpass=f=2800,volume=0.46,adelay=29700|29700[s_grav];"
    "[vo][mus][s_tibet][s_ev][s_pad][s_launch][s_alrt][s_ceil][s_detour][s_grav]"
    "amix=inputs=10:duration=first:normalize=0,alimiter=limit=0.92[out]"
)
subprocess.run([
    "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
    "-i", str(VO_WAV),
    "-i", str(MUS_NORM),
    "-i", sfx_tibet_ign,
    "-i", sfx_everest_pin,
    "-i", sfx_ui_tick,
    "-i", sfx_whoosh_soft,
    "-i", sfx_alert_click,
    "-i", sfx_whoosh_soft,
    "-i", sfx_air_pass,
    "-i", sfx_tibet_ign,
    "-filter_complex", fc, "-map", "[out]", "-ar", "48000", "-c:a", "pcm_s24le", str(MIX_RAW),
], check=True)

p1 = subprocess.run([
    "ffmpeg", "-hide_banner", "-i", str(MIX_RAW),
    "-af", "loudnorm=I=-14.5:TP=-1.0:LRA=9:print_format=json", "-f", "null", "-"
], capture_output=True, text=True, errors="replace")
m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p1.stderr, re.S)
st = json.loads(m.group(0))
ln2 = (
    f"loudnorm=I=-14.5:TP=-1.0:LRA=9:measured_I={st['input_i']}:"
    f"measured_TP={st['input_tp']}:measured_LRA={st['input_lra']}:"
    f"measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true"
)
subprocess.run([
    "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
    "-i", str(MIX_RAW), "-af", ln2, "-ar", "48000", "-c:a", "pcm_s24le", str(MIX_MASTER),
], check=True)

# 4. Lossless Mux + Stage 3 Decoded QA Sheet & Compact 12s Final Audio Proof!
print("[4/4] Muxing Final 9:16 MP4 + running Stage 3 decoded Visual & Audio QA...", flush=True)
subprocess.run([
    "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
    "-i", str(SILENT_MP4), "-i", str(MIX_MASTER),
    "-map", "0:v:0", "-map", "1:a:0",
    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
    "-movflags", "+faststart", "-shortest", str(FINAL_MP4),
], check=True)

# Decoded 6-frame final MP4 contact sheet (compact < 250 KB JPG)
subprocess.run([
    "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
    "-i", str(FINAL_MP4),
    "-vf", "select='eq(n,55)+eq(n,150)+eq(n,275)+eq(n,375)+eq(n,590)+eq(n,890)',scale=360:640,tile=3x2",
    "-frames:v", "1", "-q:v", "4", str(QA_SHEET),
], check=True)

# Compact 12s 48kbps mono audio proof extracted directly from FINAL MP4 (Rule #13!)
subprocess.run([
    "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
    "-ss", "14", "-t", "12", "-i", str(FINAL_MP4),
    "-ac", "1", "-ar", "22050", "-b:a", "48k", str(PROJ / "final_audio_qa_12s.mp3"),
], check=True)

pr = subprocess.run([
    "ffprobe", "-v", "error",
    "-show_entries", "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate,nb_frames",
    "-of", "json", str(FINAL_MP4),
], capture_output=True, text=True)
print("[FINAL PROBE]", pr.stdout.strip())
print(f"[QA SHEET] {QA_SHEET} ({QA_SHEET.stat().st_size//1024} KB)")
print(f"[FINAL MP4] {FINAL_MP4} ({FINAL_MP4.stat().st_size/1024/1024:.2f} MB)")
