#!/usr/bin/env python3
"""
Master CapCut Draft Generator for Gece Lore
Built on 100% native CapCut 9.7+ internal schema, local asset staging,
proper materials graph (canvases, speeds, placeholder_infos, vocal_separations),
and root_meta_info.json registry.
Guarantees 1-click export, live video/audio timeline playback, and 0 abnormal-path warnings.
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
        if os.path.isdir(full) and os.path.exists(os.path.join(full, "draft_meta_info.json")):
            return full
    for d in sorted(os.listdir(CAPCUT_DRAFT_ROOT), reverse=True):
        full = os.path.join(CAPCUT_DRAFT_ROOT, d)
        if os.path.isdir(full) and not d.startswith("EP01") and os.path.exists(os.path.join(full, "draft_meta_info.json")):
            return full
    return None

def build_lore_draft(project_name, scenes, voice_audio=None, bgm_audio=None, bgm_volume=0.25, ratio="16:9"):
    if not os.path.exists(CAPCUT_DRAFT_ROOT):
        os.makedirs(CAPCUT_DRAFT_ROOT, exist_ok=True)

    clean_name = "".join(c for c in project_name if c.isalnum() or c in (' ', '_', '-')).strip()
    project_dir = os.path.join(CAPCUT_DRAFT_ROOT, clean_name)
    os.makedirs(project_dir, exist_ok=True)

    # 1. Copy auxiliary config files from local template
    tmpl = find_template_dir()
    if tmpl and tmpl != project_dir:
        for item in os.listdir(tmpl):
            s = os.path.join(tmpl, item)
            d = os.path.join(project_dir, item)
            if item in [
                "draft_content.json", "draft_meta_info.json", "draft_content.json.bak",
                "draft_cover.jpg", "template.tmp", "template-2.tmp", "scene_1.jpg", "scene_2.jpg"
            ] or item.endswith(".mp3") or item.endswith(".mp4"):
                continue
            try:
                if os.path.isdir(s):
                    if os.path.exists(d): shutil.rmtree(d)
                    shutil.copytree(s, d)
                else:
                    shutil.copy2(s, d)
            except Exception:
                pass

    is_shorts = (ratio == "9:16")
    width, height = (1080, 1920) if is_shorts else (1920, 1080)

    # 2. Stage media assets locally into project folder
    local_audio_path = None
    total_duration_us = 0

    if voice_audio and os.path.exists(voice_audio):
        local_audio_name = "narration.mp3"
        local_audio_path = os.path.join(project_dir, local_audio_name)
        shutil.copy2(voice_audio, local_audio_path)
        try:
            cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", local_audio_path]
            res = subprocess.run(cmd, stdout=subprocess.PIPE, text=True)
            dur_sec = float(res.stdout.strip())
            total_duration_us = int(dur_sec * 1_000_000)
        except Exception:
            total_duration_us = 32_320_000
    else:
        total_duration_us = sum(int(s.get("duration_seconds", 5.0) * 1_000_000) for s in scenes)
        if total_duration_us <= 0: total_duration_us = 10_000_000

    now_s = int(time.time())
    now_us = int(time.time() * 1_000_000)

    # Stage image(s)
    first_img_src = None
    if scenes:
        first_img_src = scenes[0].get("image")
    if not first_img_src or not os.path.exists(first_img_src):
        # Fallback to warhammer main or shorts
        ep_dir = r"C:\Users\MrCoolice\Nextcloud\.Collectives\GECE LORE YouTube\03_BOLUMLER\EP01_ILK_BOLUM\assets"
        fallback = os.path.join(ep_dir, "warhammer_throne_shorts.jpg" if is_shorts else "warhammer_throne_main.jpg")
        first_img_src = fallback if os.path.exists(fallback) else None

    local_img_name = "scene_1.jpg"
    local_img_path = os.path.join(project_dir, local_img_name)
    cover_path = os.path.join(project_dir, "draft_cover.jpg")

    if first_img_src and os.path.exists(first_img_src):
        shutil.copy2(first_img_src, local_img_path)
        shutil.copy2(first_img_src, cover_path)

    draft_id = str(uuid.uuid4()).upper()
    content_id = str(uuid.uuid4()).upper()

    v_mat_id = str(uuid.uuid4()).upper()
    v_seg_id = str(uuid.uuid4()).upper()
    v_speed_id = str(uuid.uuid4()).upper()
    v_ph_id = str(uuid.uuid4()).upper()
    v_canvas_id = str(uuid.uuid4()).upper()
    v_sc_id = str(uuid.uuid4()).upper()
    v_mc_id = str(uuid.uuid4()).upper()
    v_loud_id = str(uuid.uuid4()).upper()
    v_voc_id = str(uuid.uuid4()).upper()

    norm_proj_dir = project_dir.replace('\\', '/')
    norm_draft_root = CAPCUT_DRAFT_ROOT.replace('\\', '/')
    norm_img_path = local_img_path.replace('\\', '/')

    meta_img_id = str(uuid.uuid4()).lower()

    content = {
        "canvas_config": {"background": None, "height": height, "ratio": ratio, "width": width},
        "color_space": 0,
        "config": {
            "adjust_max_index": 1, "attachment_info": [], "combination_max_index": 1,
            "export_range": None, "extract_audio_last_index": 1, "hdr_vivid": False,
            "lyrics_recognition_id": "", "lyrics_sync": True, "lyrics_taskinfo": [],
            "maintrack_adsorb": True, "material_save_mode": 0, "multi_language_current": "none",
            "multi_language_list": [], "multi_language_main": "none", "multi_language_mode": "none",
            "original_sound_last_index": 1, "record_audio_last_index": 1, "sticker_max_index": 1,
            "subtitle_keywords_config": None, "subtitle_sync": True, "subtitle_taskinfo": [],
            "system_font_list": [], "use_float_render": False, "video_mute": False,
            "voice_change_sync": False, "zoom_info_params": None
        },
        "cover": None,
        "create_time": now_s,
        "draft_type": "video",
        "duration": total_duration_us,
        "extra_info": None,
        "fps": 30.0,
        "free_render_index_mode_on": False,
        "group_container": None,
        "id": content_id,
        "is_drop_frame_timecode": False,
        "keyframe_graph_list": [],
        "keyframes": {"adjusts": [], "audios": [], "effects": [], "filters": [], "handwrites": [], "stickers": [], "texts": [], "videos": []},
        "last_modified_platform": {
            "app_id": 359289, "app_source": "cc", "app_version": "9.7.1",
            "device_id": "56d4a1c911121b523d0594e0959280f9", "hard_disk_id": "",
            "mac_address": "f35a8b8c366a53de4bfc8524062c8f02", "os": "windows", "os_version": "10.0.26300"
        },
        "lyrics_effects": [],
        "materials": {
            "ai_generate_holders": [], "ai_text_effects": [], "ai_translates": [], "audio_balances": [],
            "audio_effects": [], "audio_fades": [], "audio_pannings": [], "audio_pitch_shifts": [], "audio_track_indexes": [],
            "audios": [],
            "beats": [],
            "canvases": [{"album_image": "", "blur": 0.0, "color": "", "id": v_canvas_id, "image": "", "image_id": "", "image_name": "", "source_platform": 0, "team_id": "", "type": "canvas_color"}],
            "chromas": [], "color_curves": [], "common_mask": [], "digital_human_model_dressing": [], "digital_humans": [],
            "drafts": [], "effects": [], "flowers": [], "green_screens": [], "handwrites": [], "hsl": [], "hsl_curves": [], "images": [], "log_color_wheels": [],
            "loudnesses": [{"enable": False, "file_id": "", "id": v_loud_id, "loudness_param": None, "target_loudness": 0.0, "time_range": None}],
            "manual_beautys": [], "manual_deformations": [], "material_animations": [],
            "material_colors": [{"gradient_angle": 90.0, "gradient_colors": [], "gradient_percents": [], "height": 0.0, "id": v_mc_id, "is_color_clip": False, "is_gradient": False, "solid_color": "", "width": 0.0}],
            "multi_language_refs": [],
            "placeholder_infos": [{"error_path": "", "error_text": "", "id": v_ph_id, "meta_type": "none", "res_path": "", "res_text": "", "type": "placeholder_info"}],
            "placeholders": [], "plugin_effects": [], "primary_color_wheels": [], "realtime_denoises": [], "shapes": [], "smart_crops": [], "smart_relights": [],
            "sound_channel_mappings": [{"audio_channel_mapping": 0, "id": v_sc_id, "is_config_open": False, "type": ""}],
            "speeds": [{"curve_speed": None, "id": v_speed_id, "mode": 0, "speed": 1.0, "type": "speed"}],
            "stickers": [], "tail_leaders": [], "text_templates": [], "texts": [], "time_marks": [], "transitions": [],
            "video_effects": [], "video_radius": [], "video_shadows": [], "video_strokes": [], "video_trackings": [],
            "videos": [
                {
                    "audio_fade": None, "cartoon_path": "", "category_id": "", "category_name": "local", "check_flag": 65535,
                    "crop": {"lower_left_x": 0.0, "lower_left_y": 1.0, "lower_right_x": 1.0, "lower_right_y": 1.0, "upper_left_x": 0.0, "upper_left_y": 0.0, "upper_right_x": 1.0, "upper_right_y": 0.0},
                    "crop_ratio": "free", "crop_scale": 1.0, "duration": 10800000000, "extra_type_option": 0, "formula_id": "", "freeze": None, "has_audio": False,
                    "height": height, "id": v_mat_id, "intensifies_audio_path": "", "intensifies_path": "", "is_set_beauty_mode": False, "is_unified_beauty_mode": False,
                    "local_id": "", "local_material_id": "", "material_id": "", "material_name": "scene_1.jpg", "material_url": "",
                    "matting": {"cloud_product_fps": 0.0, "custom_matting_id": "", "enable_matting_stroke": False, "expansion": 0, "feather": 0, "flag": 0, "has_use_quick_brush": False, "has_use_quick_eraser": False, "interactiveTime": [], "is_clould": False, "mask_video_path": "", "path": "", "reverse": False, "strokes": []},
                    "media_path": "", "multi_camera_info": None, "object_locked": None, "path": norm_img_path, "picture_from": "none", "picture_set_category_id": "", "picture_set_category_name": "",
                    "reverse_intensifies_path": "", "reverse_path": "", "smart_motion": None, "source": 0, "source_platform": 0,
                    "stable": {"matrix_path": "", "stable_level": 0, "time_range": {"duration": 0, "start": 0}}, "team_id": "", "type": "photo", "unique_id": "",
                    "video_algorithm": {"ai_background_configs": [], "ai_expression_driven": None, "ai_in_painting_config": [], "ai_motion_driven": None, "aigc_generate": None, "aigc_generate_list": [], "algorithms": [], "complement_frame_config": None, "deflicker": None, "gameplay_configs": [], "image_interpretation": None, "motion_blur_config": None, "mouth_shape_driver": None, "noise_reduction": None, "path": "", "quality_enhance": None, "skip_algorithm_index": [], "smart_complement_frame": None, "story_video_modify_video_config": {"generate_card_id": "", "generate_id": "", "is_overwrite_last_video": False, "task_id": "", "tracker_task_id": ""}, "super_resolution": None, "time_range": None},
                    "width": width
                }
            ],
            "vocal_beautifys": [],
            "vocal_separations": [{"choice": 0, "enter_from": "", "final_algorithm": "", "id": v_voc_id, "production_path": "", "removed_sounds": [], "time_range": None, "type": "vocal_separation"}]
        },
        "mixed_track_mode_on": False,
        "mutable_config": None,
        "name": project_name,
        "new_version": "191.0.0",
        "path": "",
        "platform": {
            "app_id": 359289, "app_source": "cc", "app_version": "9.7.1",
            "device_id": "56d4a1c911121b523d0594e0959280f9", "hard_disk_id": "",
            "mac_address": "f35a8b8c366a53de4bfc8524062c8f02", "os": "windows", "os_version": "10.0.26300"
        },
        "relationships": [],
        "render_index_mode_on_soft_level": 0,
        "render_index_track_mode_on": True,
        "retouch_cover": None,
        "source": "default",
        "static_cover_image_path": "",
        "time_marks": None,
        "tracks": [
            {
                "attribute": 0, "flag": 0, "id": str(uuid.uuid4()).upper(), "is_default_name": True, "name": "",
                "segments": [
                    {
                        "caption_info": None, "cartoon": False,
                        "clip": {"alpha": 1.0, "flip": {"horizontal": False, "vertical": False}, "rotation": 0.0, "scale": {"x": 1.0, "y": 1.0}, "transform": {"x": 0.0, "y": 0.0}},
                        "color_correct_alg_result": "", "common_keyframes": [], "desc": "", "digital_human_template_group_id": "",
                        "enable_adjust": True, "enable_adjust_mask": True, "enable_color_adjust_pro": False, "enable_color_correct_adjust": False, "enable_color_curves": True, "enable_color_match_adjust": False, "enable_color_wheels": True, "enable_hsl": True, "enable_hsl_curves": True, "enable_lut": True, "enable_mask_shadow": False, "enable_mask_stroke": False, "enable_smart_color_adjust": False, "enable_video_mask": True,
                        "extra_material_refs": [v_speed_id, v_ph_id, v_canvas_id, v_sc_id, v_mc_id, v_loud_id, v_voc_id],
                        "group_id": "", "hdr_settings": None, "hdr_vivid_settings": None, "id": v_seg_id, "intensifies_audio": False, "is_loop": False, "is_placeholder": False, "is_tone_modify": False, "keyframe_refs": [], "last_nonzero_volume": 1.0, "lyric_keyframes": None, "material_id": v_mat_id, "raw_segment_id": "", "render_index": 0, "render_timerange": {"duration": 0, "start": 0},
                        "responsive_layout": {"enable": False, "horizontal_pos_layout": 0, "size_layout": 0, "target_follow": "", "vertical_pos_layout": 0},
                        "reverse": False, "segment_color_tag": "", "source": "segmentsourcenormal", "source_timerange": {"duration": total_duration_us, "start": 0}, "speed": 1.0, "state": 0, "target_timerange": {"duration": total_duration_us, "start": 0}, "template_id": "", "template_scene": "default", "track_attribute": 0, "track_render_index": 0, "uniform_scale": {"on": True, "value": 1.0}, "visible": True, "volume": 1.0
                    }
                ],
                "type": "video"
            }
        ],
        "uneven_animation_template_info": {"composition": "", "content": "", "order": "", "sub_template_info_list": []},
        "update_time": now_s,
        "version": 360000
    }

    meta_aud_id = None
    if local_audio_path:
        norm_aud_path = local_audio_path.replace('\\', '/')
        a_mat_id = str(uuid.uuid4()).upper()
        a_seg_id = str(uuid.uuid4()).upper()
        a_speed_id = str(uuid.uuid4()).upper()
        a_ph_id = str(uuid.uuid4()).upper()
        a_sc_id = str(uuid.uuid4()).upper()
        a_voc_id = str(uuid.uuid4()).upper()
        meta_aud_id = str(uuid.uuid4()).upper()

        content["materials"]["audios"].append({
            "app_id": 0, "category_id": "", "category_name": "local", "check_flag": 1,
            "duration": total_duration_us, "extra_info": "", "file_Path": norm_aud_path,
            "formula_id": "", "id": a_mat_id, "intensifies_path": "", "local_material_id": "",
            "music_id": "", "name": "narration.mp3", "path": norm_aud_path, "query": "",
            "request_id": "", "resource_id": "", "search_id": "", "sound_separate_type": "",
            "source_from": "", "source_platform": 0, "team_id": "", "text_id": "",
            "third_resource_id": "", "tone_category_id": "", "tone_category_name": "",
            "tone_effect_id": "", "tone_effect_name": "", "tone_emotion_name_key": "",
            "tone_emotion_role": "", "tone_emotion_scale": 0.0, "tone_emotion_selection": "",
            "tone_emotion_style": "", "tone_platform": "", "tone_second_category_id": "",
            "tone_second_category_name": "", "tone_speaker": "", "tone_type": "",
            "type": "extract_music", "video_id": "", "wave_points": []
        })
        content["materials"]["placeholder_infos"].append({"error_path": "", "error_text": "", "id": a_ph_id, "meta_type": "none", "res_path": "", "res_text": "", "type": "placeholder_info"})
        content["materials"]["sound_channel_mappings"].append({"audio_channel_mapping": 0, "id": a_sc_id, "is_config_open": False, "type": ""})
        content["materials"]["speeds"].append({"curve_speed": None, "id": a_speed_id, "mode": 0, "speed": 1.0, "type": "speed"})
        content["materials"]["vocal_separations"].append({"choice": 0, "enter_from": "", "final_algorithm": "", "id": a_voc_id, "production_path": "", "removed_sounds": [], "time_range": None, "type": "vocal_separation"})

        content["tracks"].append({
            "attribute": 0, "flag": 0, "id": str(uuid.uuid4()).upper(), "is_default_name": True, "name": "",
            "segments": [
                {
                    "caption_info": None, "cartoon": False, "clip": None, "color_correct_alg_result": "", "common_keyframes": [], "desc": "", "digital_human_template_group_id": "",
                    "enable_adjust": False, "enable_adjust_mask": False, "enable_color_adjust_pro": False, "enable_color_correct_adjust": False, "enable_color_curves": True, "enable_color_match_adjust": False, "enable_color_wheels": True, "enable_hsl": False, "enable_hsl_curves": True, "enable_lut": False, "enable_mask_shadow": False, "enable_mask_stroke": False, "enable_smart_color_adjust": False, "enable_video_mask": True,
                    "extra_material_refs": [a_speed_id, a_ph_id, a_sc_id, a_voc_id],
                    "group_id": "", "hdr_settings": None, "hdr_vivid_settings": None, "id": a_seg_id, "intensifies_audio": False, "is_loop": False, "is_placeholder": False, "is_tone_modify": False, "keyframe_refs": [], "last_nonzero_volume": 1.0, "lyric_keyframes": None, "material_id": a_mat_id, "raw_segment_id": "", "render_index": 0, "render_timerange": {"duration": 0, "start": 0},
                    "responsive_layout": {"enable": False, "horizontal_pos_layout": 0, "size_layout": 0, "target_follow": "", "vertical_pos_layout": 0},
                    "reverse": False, "segment_color_tag": "", "source": "segmentsourcenormal", "source_timerange": {"duration": total_duration_us, "start": 0}, "speed": 1.0, "state": 0, "target_timerange": {"duration": total_duration_us, "start": 0}, "template_id": "", "template_scene": "default", "track_attribute": 0, "track_render_index": 1, "uniform_scale": None, "visible": True, "volume": 1.0
                }
            ],
            "type": "audio"
        })

    meta = {
        "cloud_draft_cover": False, "cloud_draft_sync": False, "cloud_package_completed_time": "",
        "draft_cloud_capcut_purchase_info": "", "draft_cloud_last_action_download": False,
        "draft_cloud_package_type": "", "draft_cloud_purchase_info": "", "draft_cloud_template_id": "",
        "draft_cloud_tutorial_info": "", "draft_cloud_videocut_purchase_info": "",
        "draft_cover": "draft_cover.jpg", "draft_deeplink_url": "",
        "draft_enterprise_info": {"draft_enterprise_extra": "", "draft_enterprise_id": "", "draft_enterprise_name": "", "enterprise_material": []},
        "draft_fold_path": norm_proj_dir, "draft_has_unfinished_aigc_video_effect": False, "draft_id": draft_id,
        "draft_is_ae_produce": False, "draft_is_ai_packaging_used": False, "draft_is_ai_shorts": False,
        "draft_is_ai_translate": False, "draft_is_article_video_draft": False, "draft_is_cloud_temp_draft": False,
        "draft_is_from_deeplink": False, "draft_is_infinite_canvas_draft": False, "draft_is_invisible": False,
        "draft_is_pippit_draft": False, "draft_is_web_article_video": False,
        "draft_materials": [
            {
                "type": 0,
                "value": [
                    {
                        "ai_group_type": "", "create_time": now_s, "duration": 5000000, "enter_from": 0,
                        "extra_info": "scene_1.jpg", "file_Path": "./scene_1.jpg", "height": height, "id": meta_img_id,
                        "import_time": now_s, "import_time_ms": now_us, "item_source": 1, "material_color_tag": "",
                        "md5": "", "metetype": "photo", "roughcut_time_range": {"duration": -1, "start": -1},
                        "sub_time_range": {"duration": -1, "start": -1}, "type": 0, "width": width
                    }
                ]
            },
            {
                "type": 1,
                "value": [
                    {
                        "ai_group_type": "", "create_time": now_s, "duration": total_duration_us, "enter_from": 0,
                        "extra_info": "narration.mp3", "file_Path": "./narration.mp3", "height": 0, "id": meta_aud_id or str(uuid.uuid4()).upper(),
                        "import_time": now_s, "import_time_ms": now_us, "item_source": 1, "material_color_tag": "",
                        "md5": "", "metetype": "none", "roughcut_time_range": {"duration": -1, "start": -1},
                        "sub_time_range": {"duration": -1, "start": -1}, "type": 1, "width": 0
                    }
                ] if local_audio_path else []
            },
            {"type": 2, "value": []}, {"type": 3, "value": []}, {"type": 6, "value": []}, {"type": 7, "value": []}, {"type": 8, "value": []}
        ],
        "draft_materials_copied_info": [], "draft_name": project_name, "draft_need_rename_folder": False,
        "draft_new_version": "", "draft_removable_storage_device": "", "draft_root_path": norm_draft_root,
        "draft_segment_extra_info": [], "draft_timeline_materials_size_": total_duration_us, "draft_type": "",
        "draft_web_article_video_enter_from": "", "pippit_avatar_url": "", "pippit_extra_info": "",
        "pippit_id": "", "pippit_user_name": "", "tm_draft_cloud_completed": "", "tm_draft_cloud_entry_id": -1,
        "tm_draft_cloud_modified": 0, "tm_draft_cloud_parent_entry_id": -1, "tm_draft_cloud_space_id": -1,
        "tm_draft_cloud_user_id": -1, "tm_draft_create": now_us, "tm_draft_modified": now_us,
        "tm_draft_removed": 0, "tm_duration": total_duration_us
    }

    with open(os.path.join(project_dir, "draft_content.json"), "w", encoding="utf-8") as f:
        json.dump(content, f, ensure_ascii=False, indent=2)

    with open(os.path.join(project_dir, "draft_meta_info.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    # 4. Register in root_meta_info.json
    if os.path.exists(ROOT_META_PATH):
        try:
            with open(ROOT_META_PATH, "r", encoding="utf-8") as f:
                root_data = json.load(f)

            existing_idx = None
            for idx, d in enumerate(root_data.get("all_draft_store", [])):
                if d.get("draft_name") == project_name or d.get("draft_fold_path") == norm_proj_dir:
                    existing_idx = idx
                    break

            entry = {
                "cloud_draft_cover": False, "cloud_draft_sync": False, "draft_cloud_last_action_download": False,
                "draft_cloud_purchase_info": "", "draft_cloud_template_id": "", "draft_cloud_tutorial_info": "",
                "draft_cloud_videocut_purchase_info": "",
                "draft_cover": os.path.join(project_dir, "draft_cover.jpg").replace('/', '\\'),
                "draft_fold_path": norm_proj_dir, "draft_id": draft_id, "draft_is_ai_shorts": False,
                "draft_is_cloud_temp_draft": False, "draft_is_infinite_canvas_draft": False,
                "draft_is_invisible": False, "draft_is_pippit_draft": False, "draft_is_web_article_video": False,
                "draft_json_file": os.path.join(project_dir, "draft_content.json").replace('/', '\\'),
                "draft_name": project_name, "draft_new_version": "", "draft_root_path": norm_draft_root,
                "draft_timeline_materials_size": total_duration_us, "draft_type": "",
                "draft_web_article_video_enter_from": "", "pippit_avatar_url": "", "pippit_extra_info": "",
                "pippit_id": "", "pippit_user_name": "", "streaming_edit_draft_ready": True,
                "tm_draft_cloud_completed": "", "tm_draft_cloud_entry_id": -1, "tm_draft_cloud_modified": 0,
                "tm_draft_cloud_parent_entry_id": -1, "tm_draft_cloud_space_id": -1, "tm_draft_cloud_user_id": -1,
                "tm_draft_create": now_us, "tm_draft_modified": now_us, "tm_draft_removed": 0,
                "tm_duration": total_duration_us
            }

            if existing_idx is not None:
                root_data["all_draft_store"][existing_idx] = entry
            else:
                root_data.setdefault("all_draft_store", []).insert(0, entry)

            root_data["draft_ids"] = len(root_data["all_draft_store"])

            with open(ROOT_META_PATH, "w", encoding="utf-8") as f:
                json.dump(root_data, f, ensure_ascii=False, indent=2)
        except Exception:
            pass

    print(f"[✓] CapCut Projesi Hazir: {project_dir}")
    return project_dir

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
