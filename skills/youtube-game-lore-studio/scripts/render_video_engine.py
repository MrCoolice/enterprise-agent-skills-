#!/usr/bin/env python3
"""
render_video_engine.py - Autonomous Local GPU Video Render Engine
Gece Lore YouTube - Produces ready-to-upload MP4 files using local NVIDIA NVENC.
No GUI editor dependencies, no CapCut reverse engineering, 100% stable.
Supports Ken Burns cinematic slow pan/zoom, audio mixing, and 16:9 / 9:16 outputs.
"""

import os
import sys
import argparse
import subprocess
import json

def render_lore_video(
    image_path: str,
    audio_path: str,
    output_mp4: str,
    is_shorts: bool = False,
    bgm_path: str = None,
    bgm_volume: float = 0.20
):
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")
    if not os.path.exists(audio_path):
        raise FileNotFoundError(f"Audio not found: {audio_path}")

    os.makedirs(os.path.dirname(os.path.abspath(output_mp4)), exist_ok=True)

    # 1. Get audio duration
    cmd_dur = [
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", audio_path
    ]
    res = subprocess.run(cmd_dur, stdout=subprocess.PIPE, text=True, check=True)
    duration = float(res.stdout.strip())
    fps = 30
    total_frames = int(duration * fps)

    width = 1080 if is_shorts else 1920
    height = 1920 if is_shorts else 1080

    # 2. Build FFmpeg command with Ken Burns zoom & audio mixing
    # Zoompan: zoom from 1.0 to 1.15 over the duration
    # scale & pad ensure perfect framing without distortion
    zoom_filter = (
        f"zoompan=z='min(zoom+0.0003,1.15)':d={total_frames}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps},"
        f"format=yuv420p"
    )

    norm_img = image_path.replace('\\', '/')
    norm_audio = audio_path.replace('\\', '/')
    norm_out = output_mp4.replace('\\', '/')

    if bgm_path and os.path.exists(bgm_path):
        norm_bgm = bgm_path.replace('\\', '/')
        # Audio ducking: voice on [1:a], bgm on [2:a]
        filter_complex = (
            f"[0:v]{zoom_filter}[v];"
            f"[2:a]volume={bgm_volume}[bgm];"
            f"[1:a][bgm]amix=inputs=2:duration=first:dropout_transition=2[a]"
        )
        cmd = [
            "ffmpeg", "-y",
            "-loop", "1", "-i", norm_img,
            "-i", norm_audio,
            "-i", norm_bgm,
            "-filter_complex", filter_complex,
            "-map", "[v]",
            "-map", "[a]",
            "-t", str(duration),
            "-c:v", "h264_nvenc",
            "-preset", "p6",
            "-b:v", "12M",
            "-c:a", "aac",
            "-b:a", "320k",
            "-shortest",
            norm_out
        ]
    else:
        filter_complex = f"[0:v]{zoom_filter}[v]"
        cmd = [
            "ffmpeg", "-y",
            "-loop", "1", "-i", norm_img,
            "-i", norm_audio,
            "-filter_complex", filter_complex,
            "-map", "[v]",
            "-map", "1:a",
            "-t", str(duration),
            "-c:v", "h264_nvenc",
            "-preset", "p6",
            "-b:v", "12M",
            "-c:a", "aac",
            "-b:a", "320k",
            "-shortest",
            norm_out
        ]

    print(f"[RENDER ENGINE] Rendering {output_mp4} ({width}x{height}, {duration:.2f}s) via NVIDIA NVENC...")
    try:
        subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        print(f"[RENDER ENGINE] [OK] Rendered successfully: {output_mp4}")
        return output_mp4
    except subprocess.CalledProcessError as e:
        print(f"[RENDER ENGINE] NVENC failed, falling back to libx264...")
        # Fallback to libx264 if NVENC gives issues
        cmd[cmd.index("h264_nvenc")] = "libx264"
        cmd[cmd.index("-preset")] = "-preset"
        cmd[cmd.index("p6")] = "medium"
        subprocess.run(cmd, check=True)
        return output_mp4

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Autonomous Local GPU Video Render Engine")
    parser.add_argument("--image", required=True, help="Image file path")
    parser.add_argument("--audio", required=True, help="Voiceover audio path")
    parser.add_argument("--output", required=True, help="Output MP4 path")
    parser.add_argument("--bgm", help="Optional background music path")
    parser.add_argument("--bgm-volume", type=float, default=0.20, help="BGM volume")
    parser.add_argument("--shorts", action="store_true", help="Render as 9:16 vertical shorts")

    args = parser.parse_args()
    render_lore_video(
        image_path=args.image,
        audio_path=args.audio,
        output_mp4=args.output,
        is_shorts=args.shorts,
        bgm_path=args.bgm,
        bgm_volume=args.bgm_volume
    )
