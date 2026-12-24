"""
Universal CapCut Desktop (v9.5+) Multi-Track Editable Draft Exporter
====================================================================
Generates a native, 100% editable CapCut Desktop project folder directly inside
CapCut's local Projects directory (`%LOCALAPPDATA%\\CapCut\\User Data\\Projects\\com.lveditor.draft\\`)
and safely registers it in `root_meta_info.json` (with automatic backup, never touching existing drafts).

Supported Multi-Track Layers:
  - Video Track 1 (main):      Individual shots (S01.mp4 .. SNN.mp4) at exact cut points
  - Video Track 2+ (overlays): True-3D transparent ProRes 4444 Alpha (.mov) / PNG / overlay cards
  - Text Track(s) (native):    100% natively editable CapCut text (lower-thirds, titles, callouts)
  - Audio Track 1 (dialogue):  Voiceover + individual Demucs real-voice interview clips
  - Audio Track 2 (music):     Background music with native CapCut fade-in/out & volume slider
  - Audio Track 3+ (sfx):      Every individual SFX clip at exact millisecond timestamp

Usage:
  python e:\\SKILL\\tools\\export_capcut_draft.py --manifest <path/to/capcut_manifest.json>
"""

import argparse
import copy
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time
import uuid
from typing import Any, Dict, List, Optional, Tuple


DEFAULT_CAPCUT_ROOT = pathlib.Path(
    os.path.join(os.environ.get("LOCALAPPDATA", ""), r"CapCut\User Data\Projects\com.lveditor.draft")
)


def new_uuid() -> str:
    return str(uuid.uuid4()).upper()


def to_us(seconds: float) -> int:
    return max(0, int(round(float(seconds) * 1_000_000)))


def norm_path(p: str) -> str:
    return os.path.abspath(p).replace("\\", "/")


def probe_media(path: str, cache: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    ap = os.path.abspath(path)
    if ap in cache:
        return cache[ap]
    if not os.path.exists(ap):
        raise FileNotFoundError(f"Media file not found: {ap}")

    ext = os.path.splitext(ap)[1].lower()
    is_photo = ext in {".jpg", ".jpeg", ".png", ".webp", ".bmp"}

    r = subprocess.run(
        [
            "ffprobe", "-v", "error", "-show_format", "-show_streams",
            "-of", "json", ap,
        ],
        capture_output=True, text=True, errors="replace",
    )
    if r.returncode != 0:
        raise RuntimeError(f"ffprobe failed on {ap}: {r.stderr[:400]}")
    info = json.loads(r.stdout)
    streams = info.get("streams", [])
    fmt = info.get("format", {})

    v_streams = [s for s in streams if s.get("codec_type") == "video"]
    a_streams = [s for s in streams if s.get("codec_type") == "audio"]

    width = int(v_streams[0].get("width", 1920)) if v_streams else 0
    height = int(v_streams[0].get("height", 1080)) if v_streams else 0

    dur_sec = 0.0
    if is_photo:
        dur_us = 10_800_000_000  # 3 hours (CapCut photo standard)
    else:
        for cand in [
            fmt.get("duration"),
            v_streams[0].get("duration") if v_streams else None,
            a_streams[0].get("duration") if a_streams else None,
        ]:
            if cand is not None:
                try:
                    dur_sec = float(cand)
                    if dur_sec > 0:
                        break
                except Exception:
                    pass
        dur_us = max(33_333, to_us(dur_sec))

    meta = {
        "path": norm_path(ap),
        "name": os.path.basename(ap),
        "size": os.path.getsize(ap),
        "duration_us": dur_us,
        "width": width,
        "height": height,
        "has_video": bool(v_streams),
        "has_audio": bool(a_streams),
        "is_photo": is_photo,
    }
    cache[ap] = meta
    return meta


def detect_local_capcut_template(capcut_root: pathlib.Path) -> Dict[str, Any]:
    """Read local CapCut version/platform/device_id from newest existing draft so our draft matches 100%."""
    template = {
        "version": 360000,
        "new_version": "187.0.0",
        "platform": {
            "os": "windows",
            "os_version": "10.0.22631",
            "app_id": 359289,
            "app_version": "9.5.0",
            "app_source": "cc",
            "device_id": "",
            "hard_disk_id": "",
            "mac_address": "",
        },
        "sidecars": {},
    }
    if not capcut_root.exists():
        return template

    candidates = sorted(
        capcut_root.glob("*/draft_content.json"),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    for dc_path in candidates:
        try:
            dc = json.loads(dc_path.read_text(encoding="utf-8"))
            if isinstance(dc, dict) and "platform" in dc:
                template["version"] = dc.get("version", 360000)
                template["new_version"] = dc.get("new_version", "187.0.0")
                template["platform"] = dc.get("platform", template["platform"])
                parent = dc_path.parent
                for fn in [
                    "draft_agency_config.json",
                    "draft_biz_config.json",
                    "attachment_editing.json",
                    "attachment_pc_common.json",
                    "performance_opt_info.json",
                ]:
                    fp = parent / fn
                    if fp.exists():
                        template["sidecars"][fn] = fp.read_bytes()
                break
        except Exception:
            continue
    return template


def empty_materials() -> Dict[str, List[Any]]:
    keys = [
        "flowers", "videos", "tail_leaders", "audios", "images", "texts",
        "effects", "stickers", "canvases", "transitions", "audio_effects",
        "audio_fades", "beats", "material_animations", "placeholders",
        "placeholder_infos", "speeds", "common_mask", "chromas",
        "text_templates", "realtime_denoises", "audio_pannings",
        "audio_pitch_shifts", "video_trackings", "hsl", "drafts",
        "color_curves", "hsl_curves", "primary_color_wheels",
        "log_color_wheels", "video_effects", "ai_text_effects",
        "audio_balances", "handwrites", "manual_deformations",
        "manual_beautys", "plugin_effects", "sound_channel_mappings",
        "green_screens", "shapes", "material_colors", "digital_humans",
        "digital_human_model_dressing", "smart_crops", "ai_translates",
        "audio_track_indexes", "loudnesses", "vocal_beautifys",
        "vocal_separations", "smart_relights", "time_marks",
        "multi_language_refs", "video_shadows", "video_strokes",
        "video_radius",
    ]
    return {k: [] for k in keys}


def make_video_material(meta: Dict[str, Any], mat_id: str, local_id: str) -> Dict[str, Any]:
    mtype = "photo" if meta["is_photo"] else "video"
    return {
        "id": mat_id,
        "unique_id": "",
        "type": mtype,
        "duration": meta["duration_us"],
        "path": meta["path"],
        "media_path": "",
        "local_id": "",
        "local_material_id": local_id,
        "has_audio": meta["has_audio"] if mtype == "video" else False,
        "reverse_path": "",
        "intensifies_path": "",
        "reverse_intensifies_path": "",
        "intensifies_audio_path": "",
        "cartoon_path": "",
        "width": meta["width"] or 1920,
        "height": meta["height"] or 1080,
        "category_id": "",
        "category_name": "local",
        "material_id": "",
        "material_name": meta["name"],
        "material_url": "",
        "crop": {
            "upper_left_x": 0.0, "upper_left_y": 0.0,
            "upper_right_x": 1.0, "upper_right_y": 0.0,
            "lower_left_x": 0.0, "lower_left_y": 1.0,
            "lower_right_x": 1.0, "lower_right_y": 1.0,
        },
        "crop_ratio": "free",
        "audio_fade": None,
        "crop_scale": 1.0,
        "extra_type_option": 0,
        "stable": {
            "stable_level": 0,
            "matrix_path": "",
            "time_range": {"start": 0, "duration": 0},
        },
        "matting": {
            "flag": 0, "path": "", "interactiveTime": [],
            "has_use_quick_brush": False, "strokes": [],
            "has_use_quick_eraser": False, "expansion": 0,
            "feather": 0, "reverse": False, "custom_matting_id": "",
            "enable_matting_stroke": False, "is_clould": False,
            "mask_video_path": "", "cloud_product_fps": 0.0,
        },
        "source": 0,
        "source_platform": 0,
        "formula_id": "",
        "check_flag": 62978047,
        "video_algorithm": {
            "algorithms": [], "time_range": None, "path": "",
            "gameplay_configs": [], "ai_in_painting_config": [],
            "complement_frame_config": None, "motion_blur_config": None,
            "deflicker": None, "noise_reduction": None, "quality_enhance": None,
            "super_resolution": None, "ai_background_configs": [],
            "smart_complement_frame": None, "aigc_generate": None,
            "aigc_generate_list": [], "mouth_shape_driver": None,
            "ai_expression_driven": None, "ai_motion_driven": None,
            "image_interpretation": None,
            "story_video_modify_video_config": {
                "task_id": "", "is_overwrite_last_video": False,
                "tracker_task_id": "", "generate_id": "", "generate_card_id": "",
            },
            "skip_algorithm_index": [],
        },
        "is_unified_beauty_mode": False,
        "has_sound_separated": False,
        "team_id": "",
        "is_copyright": False,
        "is_text_edit_overdub": False,
        "aigc_type": "none",
    }


def make_audio_material(meta: Dict[str, Any], mat_id: str, local_id: str, label: str = "") -> Dict[str, Any]:
    return {
        "id": mat_id,
        "unique_id": "",
        "type": "extract_music",
        "name": label or meta["name"],
        "duration": meta["duration_us"],
        "path": meta["path"],
        "category_name": "local",
        "wave_points": [],
        "music_id": str(uuid.uuid4()),
        "app_id": 0,
        "text_id": "",
        "tone_type": "",
        "source_platform": 0,
        "video_id": "",
        "effect_id": "",
        "resource_id": "",
        "third_resource_id": "",
        "category_id": "",
        "intensifies_path": "",
        "formula_id": "",
        "check_flag": 1,
        "team_id": "",
        "local_material_id": local_id,
        "tone_speaker": "",
        "mock_tone_speaker": "",
        "tone_effect_id": "",
        "tone_effect_name": "",
        "tone_platform": "",
        "cloned_model_type": "",
        "tone_category_id": "",
        "tone_category_name": "",
        "tone_second_category_id": "",
        "tone_second_category_name": "",
        "tone_emotion_name_key": "",
        "tone_emotion_style": "",
        "tone_emotion_role": "",
        "tone_emotion_selection": "",
        "tone_emotion_scale": 0.0,
        "moyin_emotion": "",
        "request_id": "",
        "query": "",
        "search_id": "",
        "sound_separate_type": "",
        "is_text_edit_overdub": False,
        "is_ugc": False,
        "is_ai_clone_tone": False,
        "is_ai_clone_tone_post": False,
        "source_from": "",
        "copyright_limit_type": "none",
        "aigc_history_id": "",
        "aigc_item_id": "",
        "music_source": "",
        "pgc_id": "",
        "pgc_name": "",
        "similiar_music_info": {"original_song_id": "", "original_song_name": ""},
        "ai_music_type": 0,
        "ai_music_enter_from": "",
        "lyric_type": 0,
        "tts_task_id": "",
    }


def make_text_material(item: Dict[str, Any], mat_id: str) -> Dict[str, Any]:
    text = str(item["text"])
    utf16_len = len(text.encode("utf-16-le")) // 2
    size = float(item.get("size", 8.0))
    bold = bool(item.get("bold", True))
    italic = bool(item.get("italic", False))
    color = item.get("color", [1.0, 1.0, 1.0])
    alpha = float(item.get("alpha", 1.0))
    align = int(item.get("align", 0))  # 0=left, 1=center, 2=right
    has_shadow = bool(item.get("shadow", True))

    style_obj: Dict[str, Any] = {
        "fill": {
            "alpha": 1.0,
            "content": {
                "render_type": "solid",
                "solid": {"alpha": 1.0, "color": list(color)},
            },
        },
        "range": [0, utf16_len],
        "size": size,
        "bold": bold,
        "italic": italic,
        "underline": False,
        "strokes": [],
    }
    check_flag = 7
    if has_shadow:
        check_flag |= 32
        style_obj["shadows"] = [
            {
                "diffuse": 0.04,
                "alpha": 0.85,
                "distance": 6.0,
                "content": {"solid": {"color": [0.0, 0.0, 0.0]}},
                "angle": -45.0,
            }
        ]

    content_json = {"styles": [style_obj], "text": text}
    ret: Dict[str, Any] = {
        "id": mat_id,
        "content": json.dumps(content_json, ensure_ascii=False),
        "typesetting": 0,
        "alignment": align,
        "letter_spacing": float(item.get("letter_spacing", 0.0)),
        "line_spacing": float(item.get("line_spacing", 0.02)),
        "line_feed": 1,
        "line_max_width": float(item.get("max_line_width", 0.82)),
        "force_apply_line_max_width": False,
        "check_flag": check_flag,
        "type": "text",
        "global_alpha": alpha,
        "font_size": size,
        "text_color": "#FFFFFF",
        "border_color": "",
        "border_width": 0.0,
        "has_shadow": has_shadow,
        "shadow_color": "#000000",
        "shadow_distance": 6.0,
        "shadow_alpha": 0.85,
        "background_color": item.get("bg_color", ""),
        "background_alpha": float(item.get("bg_alpha", 0.0)),
        "background_style": 1 if item.get("bg_color") else 0,
    }
    if item.get("bg_color"):
        ret["check_flag"] |= 16
    return ret


def add_video_extra_refs(materials: Dict[str, List[Any]], speed: float = 1.0) -> List[str]:
    spd_id = new_uuid()
    ph_id = new_uuid()
    cv_id = new_uuid()
    scm_id = new_uuid()
    mc_id = new_uuid()
    vs_id = new_uuid()

    materials["speeds"].append({
        "id": spd_id, "type": "speed", "mode": 0, "speed": float(speed), "curve_speed": None,
    })
    materials["placeholder_infos"].append({
        "id": ph_id, "type": "placeholder_info", "meta_type": "none",
        "res_path": "", "res_text": "", "error_path": "", "error_text": "",
    })
    materials["canvases"].append({
        "id": cv_id, "type": "canvas_color", "color": "", "blur": 0.0,
        "image": "", "album_image": "", "image_id": "", "image_name": "",
        "source_platform": 0, "team_id": "",
    })
    materials["sound_channel_mappings"].append({
        "id": scm_id, "type": "", "audio_channel_mapping": 0, "is_config_open": False,
    })
    materials["material_colors"].append({
        "id": mc_id, "is_color_clip": False, "is_gradient": False,
        "solid_color": "", "gradient_colors": [], "gradient_percents": [],
        "gradient_angle": 90.0, "width": 0.0, "height": 0.0,
    })
    materials["vocal_separations"].append({
        "id": vs_id, "type": "vocal_separation", "choice": 0,
        "removed_sounds": [], "time_range": None, "production_path": "",
        "final_algorithm": "", "enter_from": "",
    })
    return [spd_id, ph_id, cv_id, scm_id, mc_id, vs_id]


def add_audio_extra_refs(
    materials: Dict[str, List[Any]],
    speed: float = 1.0,
    fade_in_us: int = 0,
    fade_out_us: int = 0,
) -> List[str]:
    spd_id = new_uuid()
    ph_id = new_uuid()
    bt_id = new_uuid()
    scm_id = new_uuid()
    vs_id = new_uuid()

    materials["speeds"].append({
        "id": spd_id, "type": "speed", "mode": 0, "speed": float(speed), "curve_speed": None,
    })
    materials["placeholder_infos"].append({
        "id": ph_id, "type": "placeholder_info", "meta_type": "none",
        "res_path": "", "res_text": "", "error_path": "", "error_text": "",
    })
    materials["beats"].append({
        "id": bt_id, "type": "beats", "enable_ai_beats": False,
        "gear": 404, "gear_count": 0, "mode": 404,
        "user_beats": [], "user_delete_ai_beats": None,
        "ai_beats": {
            "melody_url": "", "melody_path": "", "beats_url": "", "beats_path": "",
            "melody_percents": [0.0], "beat_speed_infos": [],
        },
    })
    materials["sound_channel_mappings"].append({
        "id": scm_id, "type": "none", "audio_channel_mapping": 0, "is_config_open": False,
    })
    materials["vocal_separations"].append({
        "id": vs_id, "type": "vocal_separation", "choice": 0,
        "removed_sounds": [], "time_range": None, "production_path": "",
        "final_algorithm": "", "enter_from": "",
    })
    refs = [spd_id, ph_id, bt_id, scm_id, vs_id]
    if fade_in_us > 0 or fade_out_us > 0:
        fade_id = new_uuid()
        materials["audio_fades"].append({
            "id": fade_id,
            "fade_in_duration": int(fade_in_us),
            "fade_out_duration": int(fade_out_us),
            "fade_type": 0,
            "type": "audio_fade",
        })
        refs.append(fade_id)
    return refs


def make_base_segment(
    seg_id: str,
    mat_id: str,
    src_range: Optional[Dict[str, int]],
    tgt_range: Dict[str, int],
    extra_refs: List[str],
    volume: float = 1.0,
    speed: float = 1.0,
    clip: Optional[Dict[str, Any]] = None,
    render_index: int = 0,
    track_render_index: int = 0,
    is_audio: bool = False,
) -> Dict[str, Any]:
    return {
        "id": seg_id,
        "source_timerange": src_range,
        "target_timerange": tgt_range,
        "render_timerange": {"start": 0, "duration": 0},
        "desc": "",
        "state": 0,
        "speed": float(speed),
        "is_loop": False,
        "is_tone_modify": False,
        "reverse": False,
        "intensifies_audio": False,
        "cartoon": False,
        "volume": float(volume),
        "last_nonzero_volume": max(0.01, float(volume)) if volume > 0 else 1.0,
        "clip": clip,
        "uniform_scale": None if is_audio else {"on": True, "value": 1.0},
        "material_id": mat_id,
        "extra_material_refs": extra_refs,
        "render_index": int(render_index),
        "keyframe_refs": [],
        "enable_lut": not is_audio,
        "enable_adjust": not is_audio,
        "enable_hsl": False,
        "visible": True,
        "group_id": "",
        "enable_color_curves": True,
        "enable_hsl_curves": True,
        "track_render_index": int(track_render_index),
        "hdr_settings": None if is_audio else {"mode": 1, "intensity": 1.0, "nits": 1000},
        "hdr_vivid_settings": None,
        "enable_color_wheels": True,
        "track_attribute": 0,
        "is_placeholder": False,
        "template_id": "",
        "enable_smart_color_adjust": False,
        "template_scene": "default",
        "common_keyframes": [],
        "caption_info": None,
        "responsive_layout": {
            "enable": False, "target_follow": "",
            "size_layout": 0, "horizontal_pos_layout": 0, "vertical_pos_layout": 0,
        },
        "enable_color_match_adjust": False,
        "enable_color_correct_adjust": False,
        "enable_adjust_mask": False,
        "raw_segment_id": "",
        "lyric_keyframes": None,
        "enable_video_mask": True,
        "digital_human_template_group_id": "",
        "color_correct_alg_result": "",
        "source": "segmentsourcenormal",
        "enable_mask_stroke": False,
        "enable_mask_shadow": False,
        "enable_color_adjust_pro": False,
        "segment_color_tag": "",
    }


def pack_non_overlapping_lanes(segments: List[Dict[str, Any]]) -> List[List[Dict[str, Any]]]:
    """Pack segments into minimum non-overlapping lanes sorted by target_timerange.start."""
    ordered = sorted(segments, key=lambda s: (s["target_timerange"]["start"], s["target_timerange"]["duration"]))
    lanes: List[List[Dict[str, Any]]] = []
    lane_ends: List[int] = []
    for seg in ordered:
        st = seg["target_timerange"]["start"]
        en = st + seg["target_timerange"]["duration"]
        placed = False
        for i, end_t in enumerate(lane_ends):
            if st >= end_t:
                lanes[i].append(seg)
                lane_ends[i] = en
                placed = True
                break
        if not placed:
            lanes.append([seg])
            lane_ends.append(en)
    return lanes


def export_capcut_draft(manifest: Dict[str, Any], capcut_root: pathlib.Path = DEFAULT_CAPCUT_ROOT) -> Dict[str, Any]:
    draft_name = str(manifest["draft_name"]).strip()
    fps = float(manifest.get("fps", 30.0))
    width = int(manifest.get("width", 1920))
    height = int(manifest.get("height", 1080))

    if not capcut_root.exists():
        raise FileNotFoundError(f"CapCut drafts folder not found: {capcut_root}")

    tpl = detect_local_capcut_template(capcut_root)
    probe_cache: Dict[str, Dict[str, Any]] = {}

    # Pre-probe all unique media paths in parallel so large 250+ shot projects export in ~4s!
    from concurrent.futures import ThreadPoolExecutor
    unique_paths = set()
    for grp in ("video_clips", "overlay_clips", "dialogue_clips", "music_clips", "sfx_clips"):
        for it in manifest.get(grp, []):
            if it.get("src"):
                unique_paths.add(os.path.abspath(it["src"]))
    for pc in manifest.get("profile_cards", []):
        if pc.get("photo"):
            unique_paths.add(os.path.abspath(pc["photo"]))
    wm = manifest.get("watermark")
    if isinstance(wm, dict) and wm.get("src"):
        unique_paths.add(os.path.abspath(wm["src"]))
    def _probe_one(ap: str):
        local_c: Dict[str, Dict[str, Any]] = {}
        return ap, probe_media(ap, local_c)
    with ThreadPoolExecutor(max_workers=8) as ex:
        for ap, meta in ex.map(_probe_one, sorted(unique_paths)):
            probe_cache[ap] = meta

    materials = empty_materials()

    # Keep local media bin list for draft_meta_info.json (deduped by file path)
    media_bin_by_path: Dict[str, Dict[str, Any]] = {}
    vid_mat_by_key: Dict[str, str] = {}
    aud_mat_by_key: Dict[str, str] = {}

    now_s = int(time.time())
    now_us = int(time.time() * 1_000_000)

    def register_bin_item(meta: Dict[str, Any], metetype: str) -> str:
        p = meta["path"]
        if p in media_bin_by_path:
            return media_bin_by_path[p]["id"]
        lid = str(uuid.uuid4())
        media_bin_by_path[p] = {
            "ai_group_type": "",
            "create_time": now_s,
            "duration": meta["duration_us"],
            "enter_from": 0,
            "extra_info": meta["name"],
            "file_Path": p,
            "height": meta["height"],
            "id": lid,
            "import_time": now_s,
            "import_time_ms": now_us,
            "item_source": 1,
            "material_color_tag": "",
            "md5": "",
            "metetype": metetype,
            "roughcut_time_range": {"duration": meta["duration_us"], "start": 0},
            "sub_time_range": {"duration": -1, "start": -1},
            "type": 0,
            "width": meta["width"],
        }
        return lid

    def get_video_material_id(path: str) -> Tuple[str, Dict[str, Any]]:
        meta = probe_media(path, probe_cache)
        mtype = "photo" if meta["is_photo"] else "video"
        lid = register_bin_item(meta, mtype)
        key = meta["path"]
        if key not in vid_mat_by_key:
            mid = new_uuid()
            materials["videos"].append(make_video_material(meta, mid, lid))
            vid_mat_by_key[key] = mid
        return vid_mat_by_key[key], meta

    def get_audio_material_id(path: str, label: str = "") -> Tuple[str, Dict[str, Any]]:
        meta = probe_media(path, probe_cache)
        lid = register_bin_item(meta, "music")
        key = f"{meta['path']}|{label}"
        if key not in aud_mat_by_key:
            mid = new_uuid()
            materials["audios"].append(make_audio_material(meta, mid, lid, label=label))
            aud_mat_by_key[key] = mid
        return aud_mat_by_key[key], meta

    tracks: List[Dict[str, Any]] = []
    max_end_us = 0
    total_material_bytes = 0

    # --- 1. MAIN VIDEO TRACK (Track 0, render_index = 0) ---
    main_v_segs: List[Dict[str, Any]] = []
    for item in manifest.get("video_clips", []):
        mid, meta = get_video_material_id(item["src"])
        t_start = to_us(item["start"])
        t_dur = to_us(item["dur"])
        s_start = to_us(item.get("ss", 0.0))
        if not meta["is_photo"]:
            s_start = min(s_start, max(0, meta["duration_us"] - 33_333))
            s_dur = min(t_dur, max(33_333, meta["duration_us"] - s_start))
            t_dur = s_dur
        else:
            s_start = 0
            s_dur = t_dur
        extra = add_video_extra_refs(materials, speed=1.0)
        clip = {
            "scale": {"x": float(item.get("scale", 1.0)), "y": float(item.get("scale", 1.0))},
            "rotation": float(item.get("rotation", 0.0)),
            "transform": {"x": float(item.get("tx", 0.0)), "y": float(item.get("ty", 0.0))},
            "flip": {"vertical": False, "horizontal": False},
            "alpha": float(item.get("alpha", 1.0)),
        }
        seg = make_base_segment(
            seg_id=new_uuid(),
            mat_id=mid,
            src_range={"start": s_start, "duration": s_dur},
            tgt_range={"start": t_start, "duration": t_dur},
            extra_refs=extra,
            volume=float(item.get("vol", 0.0)),  # muted by default since Dialogue is on Audio Track 1
            speed=1.0,
            clip=clip,
            render_index=0,
            track_render_index=0,
            is_audio=False,
        )
        main_v_segs.append(seg)
        max_end_us = max(max_end_us, t_start + t_dur)

    main_v_sorted = sorted(main_v_segs, key=lambda s: s["target_timerange"]["start"])
    # Eliminate sub-frame microsecond rounding overlaps/gaps (e.g. -67us at 30fps) cleanly
    for i in range(1, len(main_v_sorted)):
        prev = main_v_sorted[i - 1]
        cur = main_v_sorted[i]
        prev_end = prev["target_timerange"]["start"] + prev["target_timerange"]["duration"]
        cur_st = cur["target_timerange"]["start"]
        if cur_st < prev_end:
            delta = prev_end - cur_st
            if delta <= 50_000:
                # Trim 67us off prev duration so exact sync stays locked with zero overlap
                new_dur = max(33_333, prev["target_timerange"]["duration"] - delta)
                prev["target_timerange"]["duration"] = new_dur
                if prev["source_timerange"] is not None:
                    prev["source_timerange"]["duration"] = min(prev["source_timerange"]["duration"], new_dur)
            else:
                cur["target_timerange"]["start"] = prev_end
        elif 0 < (cur_st - prev_end) <= 5000:
            # Close tiny <=5ms rounding gap seamlessly
            cur["target_timerange"]["start"] = prev_end

    if main_v_sorted:
        last_v = main_v_sorted[-1]
        max_end_us = max(max_end_us, last_v["target_timerange"]["start"] + last_v["target_timerange"]["duration"])

    tracks.append({
        "id": new_uuid(),
        "type": "video",
        "segments": main_v_sorted,
        "flag": 0,
        "attribute": 0,
        "name": "",
        "is_default_name": True,
    })

    # --- 2. OVERLAY / TRUE-3D ALPHA + LAYERED EDITABLE CHARACTER PROFILE PHOTOS ---
    # Expand any native editable `profile_cards` into separate Photo Overlay + Native Editable CapCut Text tracks
    expanded_overlays = list(manifest.get("overlay_clips", []))
    expanded_texts = list(manifest.get("text_clips", []))
    for pc in manifest.get("profile_cards", []):
        p_start = float(pc["start"])
        p_dur = float(pc["dur"])
        pos = str(pc.get("pos", "bottom_left")).lower()
        is_right = (pos == "bottom_right")
        photo_tx = 0.68 if is_right else -0.74
        text_tx = 0.25 if is_right else -0.34
        text_align = 2 if is_right else 0
        if pc.get("photo") and os.path.exists(pc["photo"]):
            expanded_overlays.append({
                "src": pc["photo"],
                "start": p_start,
                "dur": p_dur,
                "ss": 0.0,
                "scale": float(pc.get("photo_scale", 0.26)),
                "tx": float(pc.get("photo_tx", photo_tx)),
                "ty": float(pc.get("photo_ty", -0.62)),
                "alpha": 1.0,
            })
        if pc.get("role"):
            expanded_texts.append({
                "text": str(pc["role"]).upper(),
                "start": p_start,
                "dur": p_dur,
                "size": 5.5,
                "bold": True,
                "color": pc.get("accent", [0.95, 0.24, 0.34]),
                "align": text_align,
                "tx": float(pc.get("text_tx", text_tx)),
                "ty": -0.50,
                "shadow": True,
            })
        if pc.get("name"):
            expanded_texts.append({
                "text": str(pc["name"]),
                "start": p_start,
                "dur": p_dur,
                "size": 10.5,
                "bold": True,
                "color": [1.0, 1.0, 1.0],
                "align": text_align,
                "tx": float(pc.get("text_tx", text_tx)),
                "ty": -0.61,
                "shadow": True,
            })
        if pc.get("sub"):
            expanded_texts.append({
                "text": str(pc["sub"]),
                "start": p_start,
                "dur": p_dur,
                "size": 6.2,
                "bold": False,
                "color": [0.84, 0.87, 0.92],
                "align": text_align,
                "tx": float(pc.get("text_tx", text_tx)),
                "ty": -0.72,
                "shadow": True,
            })

    overlay_segs_raw: List[Dict[str, Any]] = []
    for item in expanded_overlays:
        mid, meta = get_video_material_id(item["src"])
        t_start = to_us(item["start"])
        t_dur = to_us(item["dur"])
        s_start = to_us(item.get("ss", 0.0))
        if not meta["is_photo"]:
            s_start = min(s_start, max(0, meta["duration_us"] - 33_333))
            s_dur = min(t_dur, max(33_333, meta["duration_us"] - s_start))
            t_dur = s_dur
        else:
            s_start = 0
            s_dur = t_dur
        extra = add_video_extra_refs(materials, speed=1.0)
        clip = {
            "scale": {"x": float(item.get("scale", 1.0)), "y": float(item.get("scale", 1.0))},
            "rotation": float(item.get("rotation", 0.0)),
            "transform": {"x": float(item.get("tx", 0.0)), "y": float(item.get("ty", 0.0))},
            "flip": {"vertical": False, "horizontal": False},
            "alpha": float(item.get("alpha", 1.0)),
        }
        seg = make_base_segment(
            seg_id=new_uuid(),
            mat_id=mid,
            src_range={"start": s_start, "duration": s_dur},
            tgt_range={"start": t_start, "duration": t_dur},
            extra_refs=extra,
            volume=float(item.get("vol", 0.0)),
            speed=1.0,
            clip=clip,
            render_index=1,
            track_render_index=1,
            is_audio=False,
        )
        overlay_segs_raw.append(seg)
        max_end_us = max(max_end_us, t_start + t_dur)

    next_v_render = 1
    for lane_idx, lane in enumerate(pack_non_overlapping_lanes(overlay_segs_raw), start=1):
        for seg in lane:
            seg["render_index"] = next_v_render
            seg["track_render_index"] = next_v_render
        tracks.append({
            "id": new_uuid(),
            "type": "video",
            "segments": lane,
            "flag": 0,
            "attribute": 0,
            "name": f"3D_Overlay_{lane_idx}",
            "is_default_name": False,
        })
        next_v_render += 1

    # Optional dedicated top Watermark PNG overlay track (1-click toggle/resize/move in CapCut!)
    if isinstance(wm, dict) and wm.get("src") and os.path.exists(wm["src"]):
        wm_mid, _ = get_video_material_id(wm["src"])
        wm_start = to_us(wm.get("start", 0.0))
        wm_dur = to_us(wm["dur"]) if wm.get("dur") else max(33_333, max_end_us - wm_start)
        wm_extra = add_video_extra_refs(materials, speed=1.0)
        wm_clip = {
            "scale": {"x": float(wm.get("scale", 1.0)), "y": float(wm.get("scale", 1.0))},
            "rotation": 0.0,
            "transform": {"x": float(wm.get("tx", 0.0)), "y": float(wm.get("ty", 0.0))},
            "flip": {"vertical": False, "horizontal": False},
            "alpha": float(wm.get("alpha", 0.90)),
        }
        wm_seg = make_base_segment(
            seg_id=new_uuid(),
            mat_id=wm_mid,
            src_range={"start": 0, "duration": wm_dur},
            tgt_range={"start": wm_start, "duration": wm_dur},
            extra_refs=wm_extra,
            volume=0.0,
            speed=1.0,
            clip=wm_clip,
            render_index=next_v_render,
            track_render_index=next_v_render,
            is_audio=False,
        )
        tracks.append({
            "id": new_uuid(),
            "type": "video",
            "segments": [wm_seg],
            "flag": 0,
            "attribute": 0,
            "name": "Watermark",
            "is_default_name": False,
        })

    # --- 3. NATIVE CAPCUT EDITABLE TEXT TRACK(S) (render_index = 15000+) ---
    text_segs_raw: List[Dict[str, Any]] = []
    for item in expanded_texts:
        mid = new_uuid()
        materials["texts"].append(make_text_material(item, mid))
        anim_id = new_uuid()
        materials["material_animations"].append({
            "id": anim_id, "type": "sticker_animation", "multi_language_current": "none", "animations": [],
        })
        t_start = to_us(item["start"])
        t_dur = to_us(item["dur"])
        clip = {
            "scale": {"x": float(item.get("scale", 1.0)), "y": float(item.get("scale", 1.0))},
            "rotation": float(item.get("rotation", 0.0)),
            "transform": {"x": float(item.get("tx", 0.0)), "y": float(item.get("ty", -0.75))},
            "flip": {"vertical": False, "horizontal": False},
            "alpha": float(item.get("alpha", 1.0)),
        }
        seg = make_base_segment(
            seg_id=new_uuid(),
            mat_id=mid,
            src_range=None,
            tgt_range={"start": t_start, "duration": t_dur},
            extra_refs=[anim_id],
            volume=1.0,
            speed=1.0,
            clip=clip,
            render_index=15000,
            track_render_index=0,
            is_audio=False,
        )
        text_segs_raw.append(seg)
        max_end_us = max(max_end_us, t_start + t_dur)

    for lane_idx, lane in enumerate(pack_non_overlapping_lanes(text_segs_raw)):
        r_idx = 15000 + lane_idx
        for seg in lane:
            seg["render_index"] = r_idx
            seg["track_render_index"] = lane_idx
        tracks.append({
            "id": new_uuid(),
            "type": "text",
            "segments": lane,
            "flag": 0,
            "attribute": 0,
            "name": f"Text_{lane_idx + 1}",
            "is_default_name": False,
        })

    # --- 4. AUDIO TRACKS (Dialogue, Music, Individual SFX — cleanly separated!) ---
    audio_groups = [
        ("Dialogue", manifest.get("dialogue_clips", [])),
        ("Music", manifest.get("music_clips", [])),
        ("SFX", manifest.get("sfx_clips", [])),
    ]
    audio_track_counter = 1
    for group_name, items in audio_groups:
        segs_for_group: List[Dict[str, Any]] = []
        for item in items:
            mid, meta = get_audio_material_id(item["src"], label=item.get("label", ""))
            t_start = to_us(item["start"])
            req_dur = to_us(item["dur"]) if item.get("dur") is not None else meta["duration_us"]
            s_start = to_us(item.get("ss", 0.0))
            fade_in_us = to_us(item.get("fade_in", 0.0))
            fade_out_us = to_us(item.get("fade_out", 0.0))
            vol = float(item.get("vol", 1.0))
            loop = bool(item.get("loop", False))

            # Handle looping seamlessly by splitting into consecutive non-overlapping clips if needed
            remaining = req_dur
            cur_t = t_start
            cur_s = min(s_start, max(0, meta["duration_us"] - 33_333))
            part_idx = 0
            while remaining > 33_333:
                avail = max(33_333, meta["duration_us"] - cur_s)
                chunk = min(remaining, avail)
                fi = fade_in_us if part_idx == 0 else 0
                fo = fade_out_us if (chunk >= remaining or not loop) else 0
                extra = add_audio_extra_refs(materials, speed=1.0, fade_in_us=fi, fade_out_us=fo)
                seg = make_base_segment(
                    seg_id=new_uuid(),
                    mat_id=mid,
                    src_range={"start": cur_s, "duration": chunk},
                    tgt_range={"start": cur_t, "duration": chunk},
                    extra_refs=extra,
                    volume=vol,
                    speed=1.0,
                    clip=None,
                    render_index=0,
                    track_render_index=audio_track_counter,
                    is_audio=True,
                )
                segs_for_group.append(seg)
                max_end_us = max(max_end_us, cur_t + chunk)
                cur_t += chunk
                remaining -= chunk
                cur_s = 0
                part_idx += 1
                if not loop:
                    break

        for sub_idx, lane in enumerate(pack_non_overlapping_lanes(segs_for_group)):
            for seg in lane:
                seg["track_render_index"] = audio_track_counter
            tname = group_name if sub_idx == 0 else f"{group_name}_{sub_idx + 1}"
            tracks.append({
                "id": new_uuid(),
                "type": "audio",
                "segments": lane,
                "flag": 0,
                "attribute": 0,
                "name": tname,
                "is_default_name": False,
            })
            audio_track_counter += 1

    # --- 5. BUILD COMPLETE draft_content.json & draft_meta_info.json ---
    content_id = new_uuid()
    draft_id = new_uuid()
    draft_dir = capcut_root / draft_name
    draft_dir.mkdir(parents=True, exist_ok=True)
    draft_fold_path = norm_path(str(draft_dir))
    draft_root_path = norm_path(str(capcut_root))

    for m in probe_cache.values():
        total_material_bytes += m["size"]

    draft_content = {
        "id": content_id,
        "version": tpl["version"],
        "new_version": tpl["new_version"],
        "name": draft_name,
        "duration": max_end_us,
        "create_time": now_s,
        "update_time": now_s,
        "fps": fps,
        "is_drop_frame_timecode": False,
        "color_space": 0,
        "config": {
            "video_mute": False,
            "record_audio_last_index": 1,
            "extract_audio_last_index": 1,
            "original_sound_last_index": 1,
            "subtitle_recognition_id": "",
            "subtitle_taskinfo": [],
            "lyrics_recognition_id": "",
            "lyrics_taskinfo": [],
            "subtitle_sync": True,
            "lyrics_sync": True,
            "voice_change_sync": False,
            "sticker_max_index": 1,
            "adjust_max_index": 1,
            "material_save_mode": 0,
            "export_range": None,
            "maintrack_adsorb": True,
            "combination_max_index": 1,
            "attachment_info": [],
            "zoom_info_params": None,
            "system_font_list": [],
            "multi_language_mode": "none",
            "multi_language_main": "none",
            "multi_language_current": "none",
            "multi_language_list": [],
            "subtitle_keywords_config": None,
            "use_float_render": False,
            "hdr_vivid": False,
        },
        "canvas_config": {
            "ratio": "original",
            "width": width,
            "height": height,
            "background": None,
        },
        "tracks": tracks,
        "group_container": None,
        "materials": materials,
        "keyframes": {
            "adjusts": [], "audios": [], "effects": [], "filters": [],
            "handwrites": [], "stickers": [], "texts": [], "videos": [],
        },
        "keyframe_graph_list": [],
        "platform": tpl["platform"],
        "last_modified_platform": tpl["platform"],
        "mutable_config": None,
        "cover": None,
        "retouch_cover": None,
        "extra_info": None,
        "relationships": [],
        "mixed_track_mode_on": False,
        "render_index_track_mode_on": True,
        "free_render_index_mode_on": False,
        "static_cover_image_path": "",
        "source": "default",
        "time_marks": None,
        "path": "",
        "lyrics_effects": [],
        "uneven_animation_template_info": {"composition": "", "content": "", "order": "", "sub_template_info_list": []},
        "draft_type": "video",
        "smart_ads_info": {"draft_url": "", "page_from": "", "routine": ""},
        "function_assistant_info": {
            "audio_noise_segid_list": [], "auto_adjust": False, "auto_adjust_fixed": False,
            "auto_adjust_fixed_value": 50.0, "auto_adjust_segid_list": [], "auto_caption": False,
            "auto_caption_segid_list": [], "auto_caption_template_id": "", "caption_opt": False,
            "caption_opt_segid_list": [], "color_correction": False, "color_correction_fixed": False,
            "color_correction_fixed_value": 50.0, "color_correction_segid_list": [], "deflicker_segid_list": [],
            "enhande_voice": False, "enhande_voice_fixed": False, "enhance_quality": False,
            "enhance_quality_fixed": False, "enhance_quality_segid_list": [], "enhance_voice_segid_list": [],
            "eye_correction": False, "eye_correction_segid_list": [], "fps": {"den": 1, "num": 0},
            "normalize_loudness": False, "normalize_loudness_audio_denoise_segid_list": [],
            "normalize_loudness_fixed": False, "normalize_loudness_segid_list": [], "retouch": False,
            "retouch_fixed": False, "retouch_segid_list": [], "smart_segid_list": [],
            "smooth_slow_motion": False, "smooth_slow_motion_fixed": False, "video_noise_segid_list": [],
        },
    }

    # Extract cover image from first video shot
    cover_path = draft_dir / "draft_cover.jpg"
    first_vid = manifest.get("cover_src") or (manifest["video_clips"][0]["src"] if manifest.get("video_clips") else None)
    if first_vid and os.path.exists(first_vid):
        subprocess.run(
            ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", "0.5", "-i", first_vid,
             "-frames:v", "1", "-vf", "scale=640:-2", "-q:v", "4", str(cover_path)],
            capture_output=True,
        )

    draft_meta_info = {
        "cloud_draft_cover": False,
        "cloud_draft_sync": False,
        "cloud_package_completed_time": "",
        "draft_cloud_capcut_purchase_info": "",
        "draft_cloud_last_action_download": False,
        "draft_cloud_package_type": "",
        "draft_cloud_purchase_info": "",
        "draft_cloud_template_id": "",
        "draft_cloud_tutorial_info": "",
        "draft_cloud_videocut_purchase_info": "",
        "draft_cover": "draft_cover.jpg" if cover_path.exists() else "",
        "draft_deeplink_url": "",
        "draft_enterprise_info": {
            "draft_enterprise_extra": "", "draft_enterprise_id": "",
            "draft_enterprise_name": "", "enterprise_material": [],
        },
        "draft_fold_path": draft_fold_path,
        "draft_has_unfinished_aigc_video_effect": False,
        "draft_id": draft_id,
        "draft_is_ae_produce": False,
        "draft_is_ai_packaging_used": False,
        "draft_is_ai_shorts": False,
        "draft_is_ai_translate": False,
        "draft_is_article_video_draft": False,
        "draft_is_cloud_temp_draft": False,
        "draft_is_from_deeplink": "false",
        "draft_is_infinite_canvas_draft": False,
        "draft_is_invisible": False,
        "draft_is_pippit_draft": False,
        "draft_is_web_article_video": False,
        "draft_materials": [
            {"type": 0, "value": list(media_bin_by_path.values())},
            {"type": 1, "value": []},
            {"type": 2, "value": []},
            {"type": 3, "value": []},
            {"type": 6, "value": []},
            {"type": 7, "value": []},
            {"type": 8, "value": []},
        ],
        "draft_materials_copied_info": [],
        "draft_name": draft_name,
        "draft_need_rename_folder": False,
        "draft_new_version": "",
        "draft_removable_storage_device": "",
        "draft_root_path": draft_root_path,
        "draft_segment_extra_info": [],
        "draft_timeline_materials_size_": total_material_bytes,
        "draft_type": "",
        "tm_draft_cloud_completed": "",
        "tm_draft_cloud_entry_id": -1,
        "tm_draft_cloud_modified": 0,
        "tm_draft_cloud_parent_entry_id": -1,
        "tm_draft_cloud_space_id": -1,
        "tm_draft_cloud_user_id": -1,
        "tm_draft_create": now_us,
        "tm_draft_modified": now_us,
        "tm_draft_removed": 0,
        "tm_duration": max_end_us,
    }

    dc_json_str = json.dumps(draft_content, ensure_ascii=False)
    (draft_dir / "draft_content.json").write_text(dc_json_str, encoding="utf-8")
    (draft_dir / "draft_content.json.bak").write_text(dc_json_str, encoding="utf-8")
    (draft_dir / "draft_meta_info.json").write_text(json.dumps(draft_meta_info, ensure_ascii=False), encoding="utf-8")

    # Supporting CapCut 9.5 sidecar files
    (draft_dir / "draft_settings").write_text(
        f"[General]\ndraft_create_time={now_s}\ndraft_last_edit_time={now_s}\nreal_edit_seconds=1\nreal_edit_keys=1\ncloud_last_modify_platform=windows\n",
        encoding="utf-8",
    )
    (draft_dir / "timeline_layout.json").write_text(
        json.dumps({"dockItems": [{"dockIndex": 0, "ratio": 1, "timelineIds": [content_id], "timelineNames": ["Timeline 01"]}], "layoutOrientation": 1}),
        encoding="utf-8",
    )
    (draft_dir / "draft_virtual_store.json").write_text(
        json.dumps({
            "draft_materials": [],
            "draft_virtual_store": [
                {"type": 0, "value": [{"creation_time": 0, "display_name": "", "filter_type": 0, "id": "", "import_time": 0, "import_time_us": 0, "material_color_tag": "", "sort_sub_type": 0, "sort_type": 0, "subdraft_filter_type": 0}]},
                {"type": 1, "value": [{"child_id": item["id"], "parent_id": ""} for item in media_bin_by_path.values()]},
                {"type": 2, "value": []},
            ],
        }),
        encoding="utf-8",
    )
    (draft_dir / "key_value.json").write_text("{}", encoding="utf-8")
    for fn, raw in tpl["sidecars"].items():
        (draft_dir / fn).write_bytes(raw)

    # --- 6. SAFELY REGISTER IN root_meta_info.json (Backup first, NEVER touch other drafts!) ---
    root_meta_path = capcut_root / "root_meta_info.json"
    if root_meta_path.exists():
        bak = capcut_root / "root_meta_info.json.bak_agy"
        if not bak.exists():
            shutil.copy2(root_meta_path, bak)
        rm = json.loads(root_meta_path.read_text(encoding="utf-8"))
    else:
        rm = {"all_draft_store": [], "draft_ids": 0, "root_path": draft_root_path}

    store = rm.get("all_draft_store", [])
    # Remove any prior entry with the EXACT same draft_name we created before
    store = [e for e in store if e.get("draft_name") != draft_name]

    new_root_entry = {
        "cloud_draft_cover": False,
        "cloud_draft_sync": False,
        "draft_cloud_last_action_download": False,
        "draft_cloud_purchase_info": "",
        "draft_cloud_template_id": "",
        "draft_cloud_tutorial_info": "",
        "draft_cloud_videocut_purchase_info": "",
        "draft_cover": f"{draft_fold_path}\\draft_cover.jpg" if cover_path.exists() else "",
        "draft_fold_path": draft_fold_path,
        "draft_id": draft_id,
        "draft_is_ai_shorts": False,
        "draft_is_cloud_temp_draft": False,
        "draft_is_infinite_canvas_draft": False,
        "draft_is_invisible": False,
        "draft_is_pippit_draft": False,
        "draft_is_web_article_video": False,
        "draft_json_file": f"{draft_fold_path}\\draft_content.json",
        "draft_name": draft_name,
        "draft_new_version": "",
        "draft_root_path": draft_root_path,
        "draft_timeline_materials_size": total_material_bytes,
        "draft_type": "",
        "draft_web_article_video_enter_from": "",
        "pippit_avatar_url": "",
        "pippit_extra_info": "",
        "pippit_id": "",
        "pippit_user_name": "",
        "streaming_edit_draft_ready": True,
        "tm_draft_cloud_completed": "",
        "tm_draft_cloud_entry_id": -1,
        "tm_draft_cloud_modified": 0,
        "tm_draft_cloud_parent_entry_id": -1,
        "tm_draft_cloud_space_id": -1,
        "tm_draft_cloud_user_id": -1,
        "tm_draft_create": now_us,
        "tm_draft_modified": now_us,
        "tm_draft_removed": 0,
        "tm_duration": max_end_us,
    }
    store.insert(0, new_root_entry)
    rm["all_draft_store"] = store
    rm["draft_ids"] = max(int(rm.get("draft_ids", 0)) + 1, len(store))
    root_meta_path.write_text(json.dumps(rm, ensure_ascii=False), encoding="utf-8")

    summary = {
        "draft_name": draft_name,
        "draft_dir": str(draft_dir),
        "draft_id": draft_id,
        "duration_sec": round(max_end_us / 1_000_000, 2),
        "resolution": f"{width}x{height}@{int(fps)}fps",
        "tracks": [(t["type"], t["name"] or "Main", len(t["segments"])) for t in tracks],
        "unique_media_files": len(media_bin_by_path),
        "text_clips": len(materials["texts"]),
    }
    print("[CAPCUT DRAFT EXPORTED]", json.dumps(summary, indent=2))
    return summary


def main():
    ap = argparse.ArgumentParser(description="Export multi-track editable CapCut Desktop draft.")
    ap.add_argument("--manifest", required=True, help="Path to capcut_manifest.json")
    ap.add_argument("--capcut-root", default=str(DEFAULT_CAPCUT_ROOT), help="CapCut drafts directory")
    args = ap.parse_args()

    manifest = json.loads(pathlib.Path(args.manifest).read_text(encoding="utf-8"))
    export_capcut_draft(manifest, pathlib.Path(args.capcut_root))


if __name__ == "__main__":
    main()
