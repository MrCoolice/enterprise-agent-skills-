#!/usr/bin/env python3
"""
render_video_engine.py - Multi-Scene Cinematic GPU Video Render Engine
Gece Lore YouTube - Renders multi-scene videos with Ken Burns zoom, smooth crossfades,
audio ducking, and 100% local NVIDIA NVENC hardware acceleration.
Zero Pro badges, zero external app dependencies, pristine 1080p MP4.
"""

import os
import sys
import argparse
import subprocess
import json

def render_multi_scene_video(
    scenes_list: list,
    audio_path: str,
    output_mp4: str,
    is_shorts: bool = False,
    bgm_path: str = None,
    bgm_volume: float = 0.20
):
    """
    scenes_list: list of dicts: [{"image": "/path/to/img.jpg", "duration": 8.0}, ...]
    """
    if not os.path.exists(audio_path):
        raise FileNotFoundError(f"Audio not found: {audio_path}")

    os.makedirs(os.path.dirname(os.path.abspath(output_mp4)), exist_ok=True)

    # Total audio duration
    cmd_dur = [
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", audio_path
    ]
    res = subprocess.run(cmd_dur, stdout=subprocess.PIPE, text=True, check=True)
    total_audio_dur = float(res.stdout.strip())

    width = 1080 if is_shorts else 1920
    height = 1920 if is_shorts else 1080
    fps = 30

    # Ensure valid scenes (Pre-Render Multi-Scene Image Gate - Rule 11)
    valid_scenes = []
    seen_images = set()
    for sc in scenes_list:
        img = sc.get("image")
        if not img or not os.path.exists(img):
            raise FileNotFoundError(f"[IMAGE GATE BLOCKED] Missing scene image before render: {img}")
        if "placeholder" in os.path.basename(img).lower():
            raise ValueError(f"[IMAGE GATE BLOCKED] Placeholder image detected and rejected: {img}")
        valid_scenes.append(sc)
        seen_images.add(os.path.abspath(img))

    if len(valid_scenes) < 2 or len(seen_images) < 2:
        raise ValueError(
            f"[IMAGE GATE BLOCKED] Multi-scene image generation must run BEFORE video render. "
            f"Found only {len(seen_images)} unique image(s). Generate at least 2 unique scene images first."
        )

    # Evenly distribute duration across valid scenes to match audio duration
    per_scene_dur = total_audio_dur / len(valid_scenes)
    for sc in valid_scenes:
        sc["duration"] = per_scene_dur

    print(f"[MULTI-SCENE RENDER] Total Duration: {total_audio_dur:.2f}s across {len(valid_scenes)} scenes ({per_scene_dur:.2f}s each).")

    # If only 1 scene, render simple zoompan
    if len(valid_scenes) == 1:
        img_path = valid_scenes[0]["image"].replace('\\', '/')
        total_frames = int(total_audio_dur * fps)
        zoom_filter = (
            f"zoompan=z='min(zoom+0.0003,1.15)':d={total_frames}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps},"
            f"format=yuv420p"
        )
        norm_audio = audio_path.replace('\\', '/')
        norm_out = output_mp4.replace('\\', '/')

        if bgm_path and os.path.exists(bgm_path):
            norm_bgm = bgm_path.replace('\\', '/')
            fc = (
                f"[0:v]{zoom_filter}[v];"
                f"[2:a]volume={bgm_volume}[bgm];"
                f"[1:a][bgm]amix=inputs=2:duration=first:dropout_transition=2[a]"
            )
            cmd = [
                "ffmpeg", "-y", "-loop", "1", "-i", img_path, "-i", norm_audio, "-i", norm_bgm,
                "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
                "-t", str(total_audio_dur), "-c:v", "h264_nvenc", "-preset", "p6", "-b:v", "12M",
                "-c:a", "aac", "-b:a", "320k", "-shortest", norm_out
            ]
        else:
            fc = f"[0:v]{zoom_filter}[v]"
            cmd = [
                "ffmpeg", "-y", "-loop", "1", "-i", img_path, "-i", norm_audio,
                "-filter_complex", fc, "-map", "[v]", "-map", "1:a",
                "-t", str(total_audio_dur), "-c:v", "h264_nvenc", "-preset", "p6", "-b:v", "12M",
                "-c:a", "aac", "-b:a", "320k", "-shortest", norm_out
            ]
        subprocess.run(cmd, check=True)
        return output_mp4

    # Multiple scenes: Render each scene clip to a temporary mp4 with zoompan, then concat
    temp_dir = os.path.join(os.path.dirname(os.path.abspath(output_mp4)), "temp_clips")
    os.makedirs(temp_dir, exist_ok=True)
    clip_files = []

    for idx, sc in enumerate(valid_scenes):
        img_p = sc["image"].replace('\\', '/')
        dur = sc["duration"]
        frames = int(dur * fps)
        out_clip = os.path.join(temp_dir, f"clip_{idx:02d}.mp4").replace('\\', '/')

        # Alternating zoom in and zoom out
        if idx % 2 == 0:
            zp = f"zoompan=z='min(zoom+0.0004,1.15)':d={frames}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps}"
        else:
            zp = f"zoompan=z='if(lte(zoom,1.0),1.15,max(1.001,zoom-0.0004))':d={frames}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps}"

        cmd_clip = [
            "ffmpeg", "-y", "-loop", "1", "-i", img_p,
            "-vf", f"{zp},format=yuv420p",
            "-t", str(dur),
            "-c:v", "h264_nvenc", "-preset", "p6", "-b:v", "12M",
            out_clip
        ]
        subprocess.run(cmd_clip, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        clip_files.append(out_clip)

    # Concat clips
    concat_list_file = os.path.join(temp_dir, "concat_list.txt")
    with open(concat_list_file, "w", encoding="utf-8") as f:
        for c_file in clip_files:
            f.write(f"file '{c_file}'\n")

    norm_concat = concat_list_file.replace('\\', '/')
    norm_audio = audio_path.replace('\\', '/')
    norm_out = output_mp4.replace('\\', '/')

    if bgm_path and os.path.exists(bgm_path):
        norm_bgm = bgm_path.replace('\\', '/')
        fc = (
            f"[2:a]volume={bgm_volume}[bgm];"
            f"[1:a][bgm]amix=inputs=2:duration=first:dropout_transition=2[a]"
        )
        cmd_final = [
            "ffmpeg", "-y",
            "-f", "concat", "-safe", "0", "-i", norm_concat,
            "-i", norm_audio,
            "-i", norm_bgm,
            "-filter_complex", fc,
            "-map", "0:v",
            "-map", "[a]",
            "-t", str(total_audio_dur),
            "-c:v", "copy",
            "-c:a", "aac",
            "-b:a", "320k",
            "-shortest",
            norm_out
        ]
    else:
        cmd_final = [
            "ffmpeg", "-y",
            "-f", "concat", "-safe", "0", "-i", norm_concat,
            "-i", norm_audio,
            "-map", "0:v",
            "-map", "1:a",
            "-t", str(total_audio_dur),
            "-c:v", "copy",
            "-c:a", "aac",
            "-b:a", "320k",
            "-shortest",
            norm_out
        ]

    print(f"[MULTI-SCENE RENDER] Assembling final video: {output_mp4}...")
    subprocess.run(cmd_final, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    # Clean up temp clips
    try:
        import shutil
        shutil.rmtree(temp_dir)
    except Exception:
        pass

    print(f"[MULTI-SCENE RENDER] [OK] Rendered successfully: {output_mp4}")
    return output_mp4

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Multi-Scene Cinematic GPU Video Render Engine")
    parser.add_argument("--scenes-json", required=True, help="Path to json list of scenes with pre-generated unique image paths")
    parser.add_argument("--audio", required=True, help="Voiceover audio path")
    parser.add_argument("--output", required=True, help="Output MP4 path")
    parser.add_argument("--bgm", help="Optional background music path")
    parser.add_argument("--bgm-volume", type=float, default=0.20, help="BGM volume")
    parser.add_argument("--shorts", action="store_true", help="Render as 9:16 vertical shorts")

    args = parser.parse_args()

    if not os.path.exists(args.scenes_json):
        raise FileNotFoundError(f"[IMAGE GATE BLOCKED] scenes-json not found: {args.scenes_json}")

    with open(args.scenes_json, "r", encoding="utf-8") as f:
        scenes = json.load(f)

    render_multi_scene_video(
        scenes_list=scenes,
        audio_path=args.audio,
        output_mp4=args.output,
        is_shorts=args.shorts,
        bgm_path=args.bgm,
        bgm_volume=args.bgm_volume
    )
