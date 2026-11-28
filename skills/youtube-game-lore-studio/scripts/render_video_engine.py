#!/usr/bin/env python3
"""
render_video_engine.py - Gece Lore Cinematic Multi-Scene GPU Video Render Engine (v2)
Renders multi-scene videos with:
- Mandatory Pre-Render Multi-Scene Image Gate (Rule 11, zero placeholders)
- Smooth alternating Ken Burns zoom (oversampled to eliminate micro-jitter)
- Smooth crossfade dissolves (xfade) between scenes
- Procedural drifting golden embers / cathedral dust motes overlay (zero external pip deps)
- Subtle cinematic vignette + fade-in/fade-out
- 100% local NVIDIA RTX NVENC hardware acceleration (zero CapCut Pro dependencies)
"""

import os
import sys
import math
import json
import random
import shutil
import argparse
import subprocess


def generate_embers_loop(
    out_mp4: str,
    width: int,
    height: int,
    fps: int = 30,
    loop_sec: float = 8.0,
    num_particles: int = 48,
):
    """
    Generate a seamlessly looping dark video with gently drifting golden embers / dust motes
    using pure Python stdlib piped to FFmpeg (zero third-party library dependencies).
    Rendered at 1/3 resolution and upscaled with soft Gaussian blur for natural bokeh.
    """
    pw = max(240, (width // 3) & ~1)
    ph = max(240, (height // 3) & ~1)
    total_frames = int(loop_sec * fps)

    rng = random.Random(40000)
    particles = []
    for _ in range(num_particles):
        x0 = rng.uniform(0.0, pw)
        y0 = rng.uniform(0.0, ph)
        # Integer vertical cycles per loop_sec so it loops seamlessly
        v_cycles = rng.choice([1, 1, 1, 2])
        sway_amp = rng.uniform(3.0, 12.0)
        sway_cycles = rng.choice([1, 2])
        sway_phase = rng.uniform(0.0, 2.0 * math.pi)
        twinkle_phase = rng.uniform(0.0, 2.0 * math.pi)
        twinkle_cycles = rng.choice([1, 2, 3])
        radius = rng.uniform(1.2, 2.8)
        # Warm antique gold / amber ember RGB
        r = rng.randint(215, 255)
        g = rng.randint(155, 205)
        b = rng.randint(60, 105)
        base_alpha = rng.uniform(0.35, 0.85)
        particles.append(
            (x0, y0, v_cycles, sway_amp, sway_cycles, sway_phase,
             twinkle_phase, twinkle_cycles, radius, r, g, b, base_alpha)
        )

    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo",
        "-pix_fmt", "rgb24",
        "-s", f"{pw}x{ph}",
        "-r", str(fps),
        "-i", "pipe:0",
        "-vf", f"scale={width}:{height}:flags=bicubic,gblur=sigma=1.5,format=yuv420p",
        "-c:v", "h264_nvenc", "-preset", "p5", "-b:v", "4M",
        out_mp4,
    ]
    proc = subprocess.Popen(
        cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE
    )

    frame_size = pw * ph * 3
    for f_idx in range(total_frames):
        t = f_idx / total_frames  # 0.0 .. 1.0 seamless cycle
        buf = bytearray(frame_size)

        for (x0, y0, v_cyc, s_amp, s_cyc, s_ph,
             tw_ph, tw_cyc, rad, cr, cg, cb, b_alpha) in particles:
            # Upward drift with seamless modulo wrap
            y = (y0 - t * v_cyc * ph) % ph
            x = (x0 + math.sin(2.0 * math.pi * s_cyc * t + s_ph) * s_amp) % pw
            twinkle = 0.55 + 0.45 * math.sin(2.0 * math.pi * tw_cyc * t + tw_ph)
            intensity = b_alpha * twinkle

            r_int = int(math.ceil(rad))
            ix = int(x)
            iy = int(y)
            rad_sq = rad * rad

            for dy in range(-r_int, r_int + 1):
                py = iy + dy
                if py < 0 or py >= ph:
                    continue
                row_off = py * pw
                for dx in range(-r_int, r_int + 1):
                    px = ix + dx
                    if px < 0 or px >= pw:
                        continue
                    d_sq = dx * dx + dy * dy
                    if d_sq <= rad_sq:
                        falloff = (1.0 - d_sq / rad_sq)
                        w = falloff * falloff * intensity
                        idx = (row_off + px) * 3
                        nr = buf[idx] + int(cr * w)
                        ng = buf[idx + 1] + int(cg * w)
                        nb = buf[idx + 2] + int(cb * w)
                        buf[idx] = 255 if nr > 255 else nr
                        buf[idx + 1] = 255 if ng > 255 else ng
                        buf[idx + 2] = 255 if nb > 255 else nb

        proc.stdin.write(buf)

    proc.stdin.close()
    _, err = proc.communicate()
    if proc.returncode != 0:
        raise RuntimeError(f"Embers loop generation failed: {err.decode('utf-8', errors='ignore')}")


def render_multi_scene_video(
    scenes_list: list,
    audio_path: str,
    output_mp4: str,
    is_shorts: bool = False,
    bgm_path: str = None,
    bgm_volume: float = 0.20,
    crossfade_sec: float = 1.0,
    enable_embers: bool = True,
    embers_opacity: float = 0.42,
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
    # Oversample resolution for jitter-free Ken Burns zoompan
    up_w = 1620 if is_shorts else 2560
    up_h = 2880 if is_shorts else 1440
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
        valid_scenes.append(dict(sc))
        seen_images.add(os.path.abspath(img))

    if len(valid_scenes) < 2 or len(seen_images) < 2:
        raise ValueError(
            f"[IMAGE GATE BLOCKED] Multi-scene image generation must run BEFORE video render. "
            f"Found only {len(seen_images)} unique image(s). Generate at least 2 unique scene images first."
        )

    n = len(valid_scenes)
    # Clamp crossfade so it never exceeds 30% of any scene duration
    base_per_scene = total_audio_dur / n
    xfade = min(crossfade_sec, max(0.3, base_per_scene * 0.25))

    # Each clip needs extra overlap time so that after (n-1) crossfades of length `xfade`,
    # total timeline duration equals `total_audio_dur`
    clip_dur = (total_audio_dur + (n - 1) * xfade) / n

    print(
        f"[GECE LORE RENDER v2] Duration: {total_audio_dur:.2f}s | Scenes: {n} | "
        f"Clip: {clip_dur:.2f}s | Crossfade: {xfade:.2f}s | Embers: {enable_embers}"
    )

    temp_dir = os.path.join(os.path.dirname(os.path.abspath(output_mp4)), "temp_clips_v2")
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir)
    os.makedirs(temp_dir, exist_ok=True)

    clip_files = []
    for idx, sc in enumerate(valid_scenes):
        img_p = sc["image"].replace("\\", "/")
        frames = int(math.ceil(clip_dur * fps))
        out_clip = os.path.join(temp_dir, f"clip_{idx:02d}.mp4").replace("\\", "/")

        # Smooth alternating zoom-in (1.0 -> 1.12) and zoom-out (1.12 -> 1.0)
        zoom_step = 0.12 / max(1, frames)
        if idx % 2 == 0:
            zp = (
                f"scale={up_w}:{up_h}:force_original_aspect_ratio=increase,"
                f"crop={up_w}:{up_h},"
                f"zoompan=z='min(1.0+{zoom_step:.6f}*on,1.12)':d={frames}:"
                f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps}"
            )
        else:
            zp = (
                f"scale={up_w}:{up_h}:force_original_aspect_ratio=increase,"
                f"crop={up_w}:{up_h},"
                f"zoompan=z='max(1.0,1.12-{zoom_step:.6f}*on)':d={frames}:"
                f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps}"
            )

        vf = f"{zp},vignette=PI/4.5,eq=contrast=1.03:saturation=1.04,format=yuv420p"
        cmd_clip = [
            "ffmpeg", "-y", "-i", img_p,
            "-vf", vf,
            "-t", f"{clip_dur:.4f}",
            "-r", str(fps),
            "-c:v", "h264_nvenc", "-preset", "p6", "-b:v", "12M",
            out_clip
        ]
        subprocess.run(cmd_clip, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        clip_files.append(out_clip)
        print(f"  [clip {idx + 1}/{n}] Rendered: {os.path.basename(sc['image'])}")

    # Generate procedural golden embers overlay if enabled
    embers_mp4 = None
    if enable_embers:
        embers_mp4 = os.path.join(temp_dir, "embers_loop.mp4").replace("\\", "/")
        print("[GECE LORE RENDER v2] Generating procedural golden embers / dust overlay...")
        generate_embers_loop(embers_mp4, width, height, fps=fps, loop_sec=8.0, num_particles=48)

    # Assemble crossfaded master video + embers overlay + fade-in/out + audio
    cmd_final = ["ffmpeg", "-y"]
    for cf in clip_files:
        cmd_final.extend(["-i", cf])

    audio_idx = len(clip_files)
    cmd_final.extend(["-i", audio_path.replace("\\", "/")])

    next_idx = audio_idx + 1
    embers_idx = None
    if embers_mp4:
        embers_idx = next_idx
        cmd_final.extend(["-stream_loop", "-1", "-i", embers_mp4])
        next_idx += 1

    bgm_idx = None
    if bgm_path and os.path.exists(bgm_path):
        bgm_idx = next_idx
        cmd_final.extend(["-stream_loop", "-1", "-i", bgm_path.replace("\\", "/")])
        next_idx += 1

    # Build xfade filter chain
    fc_parts = []
    # Normalize timebase/fps on each clip input for xfade reliability
    for i in range(n):
        fc_parts.append(f"[{i}:v]settb=AVTB,fps={fps},format=yuv420p[v{i}]")

    prev_label = "v0"
    for i in range(1, n):
        offset = i * (clip_dur - xfade)
        out_label = f"xf{i}"
        fc_parts.append(
            f"[{prev_label}][v{i}]xfade=transition=fade:duration={xfade:.4f}:offset={offset:.4f}[{out_label}]"
        )
        prev_label = out_label

    # Blend drifting embers overlay if enabled
    if embers_idx is not None:
        fc_parts.append(f"[{embers_idx}:v]settb=AVTB,fps={fps},format=yuv420p[emb]")
        fc_parts.append(
            f"[{prev_label}][emb]blend=all_mode=screen:all_opacity={embers_opacity:.2f}:shortest=1[v_emb]"
        )
        prev_label = "v_emb"

    # Cinematic fade-in from black (1.2s) and fade-out to black (1.5s)
    fade_out_start = max(0.0, total_audio_dur - 1.5)
    fc_parts.append(
        f"[{prev_label}]fade=t=in:st=0:d=1.2,fade=t=out:st={fade_out_start:.3f}:d=1.5,format=yuv420p[v_final]"
    )

    # Audio chain
    if bgm_idx is not None:
        fc_parts.append(f"[{bgm_idx}:a]volume={bgm_volume:.3f}[bgm]")
        fc_parts.append(f"[{audio_idx}:a][bgm]amix=inputs=2:duration=first:dropout_transition=2[a_final]")
        audio_map = "[a_final]"
    else:
        audio_map = f"{audio_idx}:a"

    fc_str = ";".join(fc_parts)
    norm_out = output_mp4.replace("\\", "/")

    cmd_final.extend([
        "-filter_complex", fc_str,
        "-map", "[v_final]",
        "-map", audio_map,
        "-t", f"{total_audio_dur:.4f}",
        "-c:v", "h264_nvenc", "-preset", "p6", "-b:v", "12M",
        "-c:a", "aac", "-b:a", "320k",
        "-movflags", "+faststart",
        norm_out
    ])

    print(f"[GECE LORE RENDER v2] Assembling cinematic master: {output_mp4}...")
    proc = subprocess.run(cmd_final, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if proc.returncode != 0:
        raise RuntimeError(
            f"Final assembly failed:\n{proc.stderr.decode('utf-8', errors='ignore')[-2000:]}"
        )

    # Clean up temp clips
    try:
        shutil.rmtree(temp_dir)
    except Exception:
        pass

    print(f"[GECE LORE RENDER v2] [OK] Rendered successfully: {output_mp4}")
    return output_mp4


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gece Lore Cinematic Multi-Scene GPU Video Render Engine v2")
    parser.add_argument("--scenes-json", required=True, help="Path to json list of scenes with pre-generated unique image paths")
    parser.add_argument("--audio", required=True, help="Voiceover audio path")
    parser.add_argument("--output", required=True, help="Output MP4 path")
    parser.add_argument("--bgm", help="Optional background music path")
    parser.add_argument("--bgm-volume", type=float, default=0.20, help="BGM volume")
    parser.add_argument("--crossfade", type=float, default=1.0, help="Crossfade duration in seconds")
    parser.add_argument("--no-embers", action="store_true", help="Disable procedural golden embers overlay")
    parser.add_argument("--embers-opacity", type=float, default=0.42, help="Embers overlay opacity (0.0-1.0)")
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
        bgm_volume=args.bgm_volume,
        crossfade_sec=args.crossfade,
        enable_embers=not args.no_embers,
        embers_opacity=args.embers_opacity,
    )
