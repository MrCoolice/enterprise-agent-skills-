#!/usr/bin/env python3
"""
render_video_engine.py - Gece Lore Cinematic Multi-Scene GPU Video Render Engine (v3)
Upgrades over v2:
- Weighted per-scene durations (honors duration_sec / duration_seconds scaled to exact voice duration)
- Hybrid media timeline: seamlessly combines static images (oversampled Ken Burns) AND
  Wan 2.2 / Blender 2.5D .mp4/.mov clips in the same xfade render!
- Resolves both `image` and `asset_file` keys (relative to scenes.json directory)
- Fixes FFmpeg `amix` -6 dB vocal loss via `normalize=0`
- Mandatory Pre-Render Multi-Scene Image Gate (Rule 11, zero placeholders)
- Procedural drifting golden embers / dust motes overlay + NVIDIA RTX NVENC hardware encode
"""

import os
import sys
import math
import json
import random
import shutil
import argparse
import subprocess

VIDEO_EXTS = (".mp4", ".mov", ".mkv", ".webm")


def generate_embers_loop(
    out_mp4: str,
    width: int,
    height: int,
    fps: int = 30,
    loop_sec: float = 8.0,
    num_particles: int = 48,
):
    pw = max(240, (width // 3) & ~1)
    ph = max(240, (height // 3) & ~1)
    total_frames = int(loop_sec * fps)

    rng = random.Random(40000)
    particles = []
    for _ in range(num_particles):
        x0 = rng.uniform(0.0, pw)
        y0 = rng.uniform(0.0, ph)
        v_cycles = rng.choice([1, 1, 1, 2])
        sway_amp = rng.uniform(3.0, 12.0)
        sway_cycles = rng.choice([1, 2])
        sway_phase = rng.uniform(0.0, 2.0 * math.pi)
        twinkle_phase = rng.uniform(0.0, 2.0 * math.pi)
        twinkle_cycles = rng.choice([1, 2, 3])
        radius = rng.uniform(1.2, 2.8)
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
        t = f_idx / total_frames
        buf = bytearray(frame_size)

        for (x0, y0, v_cyc, s_amp, s_cyc, s_ph,
             tw_ph, tw_cyc, rad, cr, cg, cb, b_alpha) in particles:
            y = (y0 - t * v_cyc * ph) % ph
            x = (x0 + math.sin(2.0 * math.pi * s_cyc * t + s_ph) * s_amp) % pw
            twinkle = 0.55 + 0.45 * math.sin(2.0 * math.pi * tw_cyc * t + tw_ph)
            intensity = b_alpha * twinkle

            r_int = int(math.ceil(rad))
            cx, cy = int(x), int(y)
            rad_sq = rad * rad
            for dy in range(-r_int, r_int + 1):
                py = cy + dy
                if py < 0 or py >= ph:
                    continue
                row_off = py * pw * 3
                for dx in range(-r_int, r_int + 1):
                    px = cx + dx
                    if px < 0 or px >= pw:
                        continue
                    d_sq = dx * dx + dy * dy
                    if d_sq > rad_sq:
                        continue
                    falloff = (1.0 - math.sqrt(d_sq) / (rad + 0.001)) ** 1.6
                    val = intensity * falloff
                    off = row_off + px * 3
                    buf[off] = min(255, buf[off] + int(cr * val))
                    buf[off + 1] = min(255, buf[off + 1] + int(cg * val))
                    buf[off + 2] = min(255, buf[off + 2] + int(cb * val))

        proc.stdin.write(buf)

    proc.stdin.close()
    _, err = proc.communicate()
    if proc.returncode != 0:
        raise RuntimeError(f"Embers loop generation failed:\n{err.decode('utf-8', errors='ignore')[-1000:]}")


def compute_weighted_clip_durations(valid_scenes: list, total_audio_dur: float, crossfade_sec: float):
    n = len(valid_scenes)
    raw_weights = []
    for sc in valid_scenes:
        w = sc.get("duration_sec") or sc.get("duration_seconds") or sc.get("duration")
        raw_weights.append(float(w) if (w and float(w) > 0) else 10.0)

    total_w = sum(raw_weights)
    # Net durations sum strictly to total_audio_dur
    net_durs = [max(2.0, total_audio_dur * (w / total_w)) for w in raw_weights]
    # Re-normalize so sum(net_durs) == total_audio_dur exactly
    scale = total_audio_dur / sum(net_durs)
    net_durs = [d * scale for d in net_durs]

    min_net = min(net_durs)
    xfade = min(crossfade_sec, max(0.3, min_net * 0.25))

    # Each clip except the last needs +xfade overlap tail so xfade chain lands on total_audio_dur
    clip_durs = []
    for i, nd in enumerate(net_durs):
        clip_durs.append(nd + (xfade if i < n - 1 else 0.0))
    return net_durs, clip_durs, xfade


def render_multi_scene_video(
    scenes_list: list,
    audio_path: str,
    output_mp4: str,
    base_dir: str = None,
    is_shorts: bool = False,
    bgm_path: str = None,
    bgm_volume: float = 0.20,
    crossfade_sec: float = 1.0,
    enable_embers: bool = True,
    embers_opacity: float = 0.42,
):
    if not os.path.exists(audio_path):
        raise FileNotFoundError(f"Audio not found: {audio_path}")

    os.makedirs(os.path.dirname(os.path.abspath(output_mp4)), exist_ok=True)

    cmd_dur = [
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", audio_path
    ]
    res = subprocess.run(cmd_dur, stdout=subprocess.PIPE, text=True, check=True)
    total_audio_dur = float(res.stdout.strip())

    width = 1080 if is_shorts else 1920
    height = 1920 if is_shorts else 1080
    up_w = 1620 if is_shorts else 2560
    up_h = 2880 if is_shorts else 1440
    fps = 30

    valid_scenes = []
    seen_assets = set()
    for sc in scenes_list:
        raw_asset = sc.get("image") or sc.get("asset_file")
        if raw_asset and base_dir and not os.path.isabs(raw_asset):
            raw_asset = os.path.join(base_dir, raw_asset)
        if not raw_asset or not os.path.exists(raw_asset):
            raise FileNotFoundError(f"[IMAGE GATE BLOCKED] Missing scene asset before render: {raw_asset}")
        if "placeholder" in os.path.basename(raw_asset).lower():
            raise ValueError(f"[IMAGE GATE BLOCKED] Placeholder asset rejected: {raw_asset}")
        rec = dict(sc)
        rec["resolved_asset"] = os.path.abspath(raw_asset)
        valid_scenes.append(rec)
        seen_assets.add(rec["resolved_asset"])

    if len(valid_scenes) < 2 or len(seen_assets) < 2:
        raise ValueError(
            f"[IMAGE GATE BLOCKED] Found only {len(seen_assets)} unique asset(s). "
            f"Generate at least 2 unique scene assets before rendering."
        )

    n = len(valid_scenes)
    net_durs, clip_durs, xfade = compute_weighted_clip_durations(valid_scenes, total_audio_dur, crossfade_sec)

    print(
        f"[GECE LORE RENDER v3] Duration: {total_audio_dur:.2f}s | Scenes: {n} (weighted) | "
        f"Crossfade: {xfade:.2f}s | Embers: {enable_embers}"
    )

    temp_dir = os.path.join(os.path.dirname(os.path.abspath(output_mp4)), "temp_clips_v3")
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir)
    os.makedirs(temp_dir, exist_ok=True)

    clip_files = []
    for idx, sc in enumerate(valid_scenes):
        asset_p = sc["resolved_asset"].replace("\\", "/")
        c_dur = clip_durs[idx]
        frames = int(math.ceil(c_dur * fps))
        out_clip = os.path.join(temp_dir, f"clip_{idx:03d}.mp4").replace("\\", "/")
        is_video = asset_p.lower().endswith(VIDEO_EXTS)

        if is_video:
            vf = (
                f"scale={width}:{height}:force_original_aspect_ratio=increase,"
                f"crop={width}:{height},fps={fps},"
                f"vignette=PI/4.5,eq=contrast=1.03:saturation=1.04,format=yuv420p"
            )
            cmd_clip = [
                "ffmpeg", "-y", "-stream_loop", "-1", "-i", asset_p,
                "-an", "-vf", vf,
                "-t", f"{c_dur:.4f}",
                "-r", str(fps),
                "-c:v", "h264_nvenc", "-preset", "p6", "-b:v", "12M",
                out_clip,
            ]
        else:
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
                "ffmpeg", "-y", "-i", asset_p,
                "-vf", vf,
                "-t", f"{c_dur:.4f}",
                "-r", str(fps),
                "-c:v", "h264_nvenc", "-preset", "p6", "-b:v", "12M",
                out_clip,
            ]

        subprocess.run(cmd_clip, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        clip_files.append(out_clip)
        kind = "VIDEO" if is_video else "IMAGE"
        print(f"  [clip {idx + 1}/{n} | {kind} | {c_dur:.2f}s] {os.path.basename(sc['resolved_asset'])}")

    embers_mp4 = None
    if enable_embers:
        embers_mp4 = os.path.join(temp_dir, "embers_loop.mp4").replace("\\", "/")
        print("[GECE LORE RENDER v3] Generating procedural golden embers / dust overlay...")
        generate_embers_loop(embers_mp4, width, height, fps=fps, loop_sec=8.0, num_particles=48)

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

    fc_parts = []
    for i in range(n):
        fc_parts.append(f"[{i}:v]settb=AVTB,fps={fps},format=yuv420p[v{i}]")

    prev_label = "v0"
    running_offset = 0.0
    for i in range(1, n):
        running_offset += net_durs[i - 1]
        out_label = f"xf{i}"
        fc_parts.append(
            f"[{prev_label}][v{i}]xfade=transition=fade:duration={xfade:.4f}:offset={running_offset:.4f}[{out_label}]"
        )
        prev_label = out_label

    if embers_idx is not None:
        fc_parts.append(f"[{embers_idx}:v]settb=AVTB,fps={fps},format=yuv420p[emb]")
        fc_parts.append(
            f"[{prev_label}][emb]blend=all_mode=screen:all_opacity={embers_opacity:.2f}:shortest=1[v_emb]"
        )
        prev_label = "v_emb"

    fade_out_start = max(0.0, total_audio_dur - 1.5)
    fc_parts.append(
        f"[{prev_label}]fade=t=in:st=0:d=1.2,fade=t=out:st={fade_out_start:.3f}:d=1.5,format=yuv420p[v_final]"
    )

    if bgm_idx is not None:
        fc_parts.append(f"[{bgm_idx}:a]volume={bgm_volume:.3f}[bgm]")
        # normalize=0 prevents FFmpeg amix from cutting mastered -14 LUFS voice by -6 dB
        fc_parts.append(f"[{audio_idx}:a][bgm]amix=inputs=2:duration=first:dropout_transition=2:normalize=0[a_final]")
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
        norm_out,
    ])

    print(f"[GECE LORE RENDER v3] Assembling weighted cinematic master: {output_mp4}...")
    proc = subprocess.run(cmd_final, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if proc.returncode != 0:
        raise RuntimeError(
            f"Final assembly failed:\n{proc.stderr.decode('utf-8', errors='ignore')[-2000:]}"
        )

    try:
        shutil.rmtree(temp_dir)
    except Exception:
        pass

    print(f"[GECE LORE RENDER v3] [OK] Rendered successfully: {output_mp4}")
    return output_mp4


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gece Lore Cinematic Multi-Scene GPU Video Render Engine v3")
    parser.add_argument("--scenes-json", required=True, help="Path to scenes JSON (images and/or MP4 clips)")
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
        base_dir=os.path.dirname(os.path.abspath(args.scenes_json)),
        is_shorts=args.shorts,
        bgm_path=args.bgm,
        bgm_volume=args.bgm_volume,
        crossfade_sec=args.crossfade,
        enable_embers=not args.no_embers,
        embers_opacity=args.embers_opacity,
    )
