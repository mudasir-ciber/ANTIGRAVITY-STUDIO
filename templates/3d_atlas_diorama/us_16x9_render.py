import json, pathlib, re, subprocess

PROJ = pathlib.Path(r"e:\SKILL\projects\map_sample_1997_nj_la")
SILENT_MP4 = PROJ / "map_1997_nj_la_v3_atlas_silent.mp4"
RAW_WAV = PROJ / "map_v3_sfx_raw.wav"
MASTER_WAV = PROJ / "map_v3_sfx_master.wav"
FINAL_MP4 = PROJ / "Map_Sample_1997_NJ_to_LA_V3_ATLAS_DIORAMA.mp4"
QA_SHEET = PROJ / "v3_qa_6frames.jpg"

print("[0/3] Re-baking seamless feathered Atlas albedo...", flush=True)
subprocess.run(["python", str(PROJ / "build_us_atlas_v3.py")], check=True)

print("[1/3] Rendering 180 exact GPU frames (1920x1080 @ 30fps, V3 Atlas Diorama)...", flush=True)
subprocess.run([
    "node", r"e:\SKILL\tools\v3_3d_engine\cdp_three_render.mjs",
    "--url", "/projects/map_sample_1997_nj_la/map_1997_nj_la_v3_atlas.html",
    "--frames", "180",
    "--fps", "30",
    "--out", str(SILENT_MP4),
], check=True)

print("[2/3] Mixing luxury cinema Atlas documentary SFX (synced to 0.65s takeoff & 3.95s red pin landing)...", flush=True)
sfx_depart_whoosh = r"E:\SKILL\SFX\epidemic\05_smooth_whooshes\designed_whoosh_soft_airy_073cf1.wav"
sfx_nj_lock       = r"E:\SKILL\SFX\epidemic\01_saas_ui_clicks\mechanical_click_button_small_plastic_04_a45c1f.wav"
sfx_flight_pass   = r"E:\SKILL\SFX\epidemic\06_cinema_impacts_subhits\swooshes_whoosh_classic_airy_cinematic_5ee53a.wav"
sfx_la_impact     = r"E:\SKILL\SFX\epidemic\06_cinema_impacts_subhits\designed_impact_cinematic_hit_impact_thud_thin_reverb_866b9c.wav"
sfx_la_click      = r"E:\SKILL\SFX\epidemic\01_saas_ui_clicks\user_interface_click_tech_button_05_3fae9d.wav"

fc = (
    "[0:a]aformat=sample_rates=48000:channel_layouts=stereo[base];"
    "[1:a]aformat=sample_rates=48000:channel_layouts=stereo,lowpass=f=3800,volume=0.52,adelay=400|400[s1];"
    "[2:a]aformat=sample_rates=48000:channel_layouts=stereo,lowpass=f=3400,volume=0.40,adelay=500|500[s2];"
    "[3:a]aformat=sample_rates=48000:channel_layouts=stereo,lowpass=f=3600,afade=t=in:st=0:d=0.40,volume=0.40,adelay=1050|1050[s3];"
    "[4:a]aformat=sample_rates=48000:channel_layouts=stereo,lowpass=f=4200,volume=0.74,adelay=3950|3950[s4];"
    "[5:a]aformat=sample_rates=48000:channel_layouts=stereo,lowpass=f=3600,volume=0.48,adelay=3980|3980[s5];"
    "[base][s1][s2][s3][s4][s5]amix=inputs=6:duration=first:normalize=0,"
    "afade=t=out:st=5.55:d=0.45,alimiter=limit=0.92[out]"
)
subprocess.run([
    "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
    "-f", "lavfi", "-t", "6.000", "-i", "anullsrc=r=48000:cl=stereo",
    "-i", sfx_depart_whoosh,
    "-i", sfx_nj_lock,
    "-i", sfx_flight_pass,
    "-i", sfx_la_impact,
    "-i", sfx_la_click,
    "-filter_complex", fc, "-map", "[out]", "-ar", "48000", "-c:a", "pcm_s24le", str(RAW_WAV),
], check=True)

p1 = subprocess.run([
    "ffmpeg", "-hide_banner", "-i", str(RAW_WAV),
    "-af", "loudnorm=I=-16.0:TP=-1.0:LRA=11:print_format=json", "-f", "null", "-"
], capture_output=True, text=True, errors="replace")
m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p1.stderr, re.S)
st = json.loads(m.group(0))
ln2 = (
    f"loudnorm=I=-16.0:TP=-1.0:LRA=11:measured_I={st['input_i']}:"
    f"measured_TP={st['input_tp']}:measured_LRA={st['input_lra']}:"
    f"measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true"
)
subprocess.run([
    "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
    "-i", str(RAW_WAV), "-af", ln2, "-ar", "48000", "-c:a", "pcm_s24le", str(MASTER_WAV),
], check=True)

print("[3/3] Muxing final V3 Atlas Diorama MP4 + generating 6-frame decoded QA contact sheet...", flush=True)
subprocess.run([
    "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
    "-i", str(SILENT_MP4), "-i", str(MASTER_WAV),
    "-map", "0:v:0", "-map", "1:a:0",
    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
    "-movflags", "+faststart", "-shortest", str(FINAL_MP4),
], check=True)

subprocess.run([
    "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
    "-i", str(FINAL_MP4),
    "-vf", "select='eq(n,18)+eq(n,48)+eq(n,82)+eq(n,112)+eq(n,132)+eq(n,172)',scale=640:360,tile=3x2",
    "-frames:v", "1", "-q:v", "4", str(QA_SHEET),
], check=True)

pr = subprocess.run([
    "ffprobe", "-v", "error",
    "-show_entries", "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate,nb_frames",
    "-of", "json", str(FINAL_MP4),
], capture_output=True, text=True)
print("[FINAL PROBE]", pr.stdout.strip())
print(f"[QA SHEET] {QA_SHEET} ({QA_SHEET.stat().st_size//1024} KB)")
print(f"[FINAL MP4] {FINAL_MP4} ({FINAL_MP4.stat().st_size/1024/1024:.2f} MB)")
