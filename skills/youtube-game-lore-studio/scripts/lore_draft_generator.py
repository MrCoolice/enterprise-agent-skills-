#!/usr/bin/env python3
"""
Master CapCut Draft Generator for Gece Lore
Clones and adapts proven, verified local CapCut template structure.
Binds valid account cloud identity, local media staging, and proper material graph.
"""

import os
import sys
import json
import uuid
import time
import shutil
import argparse
import subprocess

CAPCUT_DRAFT_ROOT = os.path.expandvars(r"%LOCALAPPDATA%\CapCut\User Data\Projects\com.lveditor.draft")
ROOT_META_PATH = os.path.join(CAPCUT_DRAFT_ROOT, "root_meta_info.json")

def find_template_dir():
    if not os.path.exists(CAPCUT_DRAFT_ROOT):
        return None
    for d in ["Bavulcan_Dalaman_Tatili", "Dalaman_Beyaz_Yakali_Kacamagi", "0925", "1126"]:
        full = os.path.join(CAPCUT_DRAFT_ROOT, d)
        if os.path.isdir(full) and os.path.exists(os.path.join(full, "draft_meta_info.json")) and os.path.exists(os.path.join(full, "draft_content.json")):
            return full
    return None

def build_lore_draft(project_name, scenes, voice_audio=None, bgm_audio=None, bgm_volume=0.25, ratio="16:9"):
    source_tmpl = find_template_dir()
    if not source_tmpl:
        raise RuntimeError("No valid CapCut template found in draft root.")

    target_dir = os.path.join(CAPCUT_DRAFT_ROOT, project_name)
    if os.path.exists(target_dir):
        shutil.rmtree(target_dir)

    shutil.copytree(source_tmpl, target_dir)

    is_shorts = (ratio == "9:16")
    width = 1080 if is_shorts else 1920
    height = 1920 if is_shorts else 1080

    # Pick image
    first_img_src = None
    if scenes:
        first_img_src = scenes[0].get("image")
    if not first_img_src or not os.path.exists(first_img_src):
        ep_dir = r"C:\Users\MrCoolice\Nextcloud\.Collectives\GECE LORE YouTube\03_BOLUMLER\EP01_ILK_BOLUM\assets"
        fallback = os.path.join(ep_dir, "warhammer_throne_shorts.jpg" if is_shorts else "warhammer_throne_main.jpg")
        first_img_src = fallback if os.path.exists(fallback) else None

    local_img = os.path.join(target_dir, "scene_1.jpg")
    local_cover = os.path.join(target_dir, "draft_cover.jpg")
    local_audio = os.path.join(target_dir, "narration.mp3")

    for f in os.listdir(target_dir):
        if f.startswith("scene_") and f != "scene_1.jpg":
            try: os.remove(os.path.join(target_dir, f))
            except Exception: pass

    if first_img_src and os.path.exists(first_img_src):
        shutil.copy2(first_img_src, local_img)
        shutil.copy2(first_img_src, local_cover)

    dur_us = 32_320_000
    if voice_audio and os.path.exists(voice_audio):
        shutil.copy2(voice_audio, local_audio)
        try:
            cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", local_audio]
            res = subprocess.run(cmd, stdout=subprocess.PIPE, text=True)
            dur_us = int(float(res.stdout.strip()) * 1_000_000)
        except Exception:
            pass

    mat_size_bytes = 0
    if os.path.exists(local_img): mat_size_bytes += os.path.getsize(local_img)
    if os.path.exists(local_audio): mat_size_bytes += os.path.getsize(local_audio)

    now_s = int(time.time())
    now_us = int(time.time() * 1_000_000)

    norm_target_dir = target_dir.replace('\\', '/')
    norm_audio = local_audio.replace('\\', '/')

    new_draft_id = str(uuid.uuid4()).upper()

    # draft_content.json
    c_path = os.path.join(target_dir, "draft_content.json")
    with open(c_path, 'r', encoding='utf-8') as f:
        c = json.load(f)

    c["id"] = str(uuid.uuid4()).upper()
    c["name"] = project_name
    c["duration"] = dur_us
    c["create_time"] = now_s
    c["update_time"] = now_s
    c["canvas_config"]["ratio"] = ratio
    c["canvas_config"]["width"] = width
    c["canvas_config"]["height"] = height

    v0 = c["materials"]["videos"][0]
    v0["width"] = width
    v0["height"] = height
    v0["material_name"] = "scene_1.jpg"
    v0["path"] = "##_draftpath_placeholder_0E685133-18CE-45ED-8CB8-2904A212EC80_##/scene_1.jpg"
    v_mat_id = v0["id"]
    c["materials"]["videos"] = [v0]

    a0 = c["materials"]["audios"][0]
    a0["duration"] = dur_us
    a0["name"] = "narration.mp3"
    a0["path"] = norm_audio
    a0["file_Path"] = norm_audio
    a0["type"] = "extract_music"
    a_mat_id = a0["id"]
    c["materials"]["audios"] = [a0]

    seg_v = c["tracks"][0]["segments"][0]
    seg_v["material_id"] = v_mat_id
    seg_v["source_timerange"] = {"start": 0, "duration": dur_us}
    seg_v["target_timerange"] = {"start": 0, "duration": dur_us}
    seg_v["render_timerange"] = {"start": 0, "duration": 0}
    c["tracks"][0]["segments"] = [seg_v]

    seg_a = c["tracks"][1]["segments"][0]
    seg_a["material_id"] = a_mat_id
    seg_a["source_timerange"] = {"start": 0, "duration": dur_us}
    seg_a["target_timerange"] = {"start": 0, "duration": dur_us}
    seg_a["render_timerange"] = {"start": 0, "duration": 0}
    c["tracks"][1]["segments"] = [seg_a]

    with open(c_path, 'w', encoding='utf-8') as f:
        json.dump(c, f, ensure_ascii=False, indent=2)

    c_bak = os.path.join(target_dir, "draft_content.json.bak")
    if os.path.exists(c_bak): shutil.copy2(c_path, c_bak)
    t_tmp = os.path.join(target_dir, "template-2.tmp")
    if os.path.exists(t_tmp): shutil.copy2(c_path, t_tmp)

    # draft_meta_info.json
    m_path = os.path.join(target_dir, "draft_meta_info.json")
    with open(m_path, 'r', encoding='utf-8') as f:
        m = json.load(f)

    m["draft_name"] = project_name
    m["draft_fold_path"] = norm_target_dir
    m["draft_id"] = new_draft_id
    m["tm_duration"] = dur_us
    m["tm_draft_create"] = now_us
    m["tm_draft_modified"] = now_us
    m["draft_timeline_materials_size_"] = mat_size_bytes
    m["tm_draft_cloud_space_id"] = 7615906264572888080
    m["tm_draft_cloud_user_id"] = 7615906836629832725
    m["tm_draft_cloud_entry_id"] = 7712489014321742356
    m["cloud_package_completed_time"] = "2026-11-26T14:36:22Z"

    m["draft_materials"][0]["value"] = [
        {
            "ai_group_type": "", "create_time": now_s, "duration": 5000000, "enter_from": 0,
            "extra_info": "scene_1.jpg", "file_Path": "./scene_1.jpg", "height": height,
            "id": str(uuid.uuid4()).lower(), "import_time": now_s, "import_time_ms": now_us,
            "item_source": 1, "material_color_tag": "", "md5": "", "metetype": "photo",
            "roughcut_time_range": {"duration": -1, "start": -1}, "sub_time_range": {"duration": -1, "start": -1},
            "type": 0, "width": width
        }
    ]
    m["draft_materials"][1]["value"] = [
        {
            "ai_group_type": "", "create_time": now_s, "duration": dur_us, "enter_from": 0,
            "extra_info": "narration.mp3", "file_Path": norm_audio, "height": 0,
            "id": str(uuid.uuid4()).upper(), "import_time": now_s, "import_time_ms": now_us,
            "item_source": 1, "material_color_tag": "", "md5": "", "metetype": "none",
            "roughcut_time_range": {"duration": -1, "start": -1}, "sub_time_range": {"duration": -1, "start": -1},
            "type": 1, "width": 0
        }
    ]

    with open(m_path, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)

    # root_meta_info.json
    if os.path.exists(ROOT_META_PATH):
        try:
            with open(ROOT_META_PATH, 'r', encoding='utf-8') as f:
                rm = json.load(f)

            existing_idx = None
            for idx, d in enumerate(rm.get("all_draft_store", [])):
                if d.get("draft_name") == project_name or d.get("draft_fold_path") == norm_target_dir:
                    existing_idx = idx
                    break

            entry = {
                "cloud_draft_cover": False, "cloud_draft_sync": False, "draft_cloud_last_action_download": False,
                "draft_cloud_purchase_info": "", "draft_cloud_template_id": "", "draft_cloud_tutorial_info": "",
                "draft_cloud_videocut_purchase_info": "",
                "draft_cover": os.path.join(target_dir, "draft_cover.jpg").replace('/', '\\'),
                "draft_fold_path": norm_target_dir, "draft_id": new_draft_id, "draft_is_ai_shorts": False,
                "draft_is_cloud_temp_draft": False, "draft_is_infinite_canvas_draft": False,
                "draft_is_invisible": False, "draft_is_pippit_draft": False, "draft_is_web_article_video": False,
                "draft_json_file": os.path.join(target_dir, "draft_content.json").replace('/', '\\'),
                "draft_name": project_name, "draft_new_version": "",
                "draft_root_path": CAPCUT_DRAFT_ROOT.replace('\\', '/'),
                "draft_timeline_materials_size": mat_size_bytes, "draft_type": "",
                "draft_web_article_video_enter_from": "", "pippit_avatar_url": "", "pippit_extra_info": "",
                "pippit_id": "", "pippit_user_name": "", "streaming_edit_draft_ready": True,
                "tm_draft_cloud_completed": "1795703781000", "tm_draft_cloud_entry_id": 7712489014321742356,
                "tm_draft_cloud_modified": now_us, "tm_draft_cloud_parent_entry_id": -1,
                "tm_draft_cloud_space_id": 7615906264572888080, "tm_draft_cloud_user_id": 7615906836629832725,
                "tm_draft_create": now_us, "tm_draft_modified": now_us, "tm_draft_removed": 0, "tm_duration": dur_us
            }

            if existing_idx is not None:
                rm["all_draft_store"][existing_idx] = entry
            else:
                rm.setdefault("all_draft_store", []).insert(0, entry)

            rm["draft_ids"] = len(rm["all_draft_store"])

            with open(ROOT_META_PATH, 'w', encoding='utf-8') as f:
                json.dump(rm, f, ensure_ascii=False, indent=2)
        except Exception:
            pass

    print(f"[✓] CapCut Projesi Hazir: {target_dir}")
    return target_dir

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Master CapCut Draft Generator for Gece Lore")
    parser.add_argument("--project-name", required=True, help="Draft project name")
    parser.add_argument("--scenes-json", required=True, help="Path to scenes.json")
    parser.add_argument("--voice", help="Path to voiceover audio")
    parser.add_argument("--bgm", help="Path to background music audio")
    parser.add_argument("--bgm-volume", type=float, default=0.25, help="Background music volume")
    parser.add_argument("--ratio", default="16:9", choices=["16:9", "9:16"], help="Aspect ratio")

    args = parser.parse_args()

    scenes_data = []
    if os.path.exists(args.scenes_json):
        with open(args.scenes_json, "r", encoding="utf-8") as f:
            scenes_data = json.load(f)

    build_lore_draft(
        project_name=args.project_name,
        scenes=scenes_data,
        voice_audio=args.voice,
        bgm_audio=args.bgm,
        bgm_volume=args.bgm_volume,
        ratio=args.ratio
    )
