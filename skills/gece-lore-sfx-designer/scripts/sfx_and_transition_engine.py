#!/usr/bin/env python3
"""
sfx_and_transition_engine.py - Dynamic Gece Lore Cinematic SFX & Xfade Transition Engine (v2)
Replaces hardcoded SCI_FI_ASTRONAUT_TEST paths with a clean CLI that accepts ANY list of
clips (or directory of .mp4 clips), applies smooth xfade cross-dissolves, generates procedural
atmosphere/SFX layers by preset (dark_ambient, scifi, feudal_wind, gothic_hall), and renders
via NVIDIA RTX NVENC.
"""

import os
import sys
import wave
import glob
import argparse
import subprocess
from pathlib import Path
import numpy as np


def get_duration(video_path: str) -> float:
    res = subprocess.run(
        [
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(video_path),
        ],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True,
    )
    return float(res.stdout.strip())


def generate_procedural_sfx(output_wav_path: Path, total_duration: float, preset: str = "dark_ambient"):
    sample_rate = 48000
    total_samples = max(sample_rate, int(sample_rate * total_duration))
    t = np.linspace(0, total_duration, total_samples, endpoint=False)
    rng = np.random.default_rng(42)

    # Low-frequency wind / room bed
    noise = rng.normal(0, 1, total_samples)
    # Simple moving-average smoothing to remove harsh hiss
    kernel_size = 18 if preset in ("dark_ambient", "gothic_hall") else 10
    smooth_noise = np.convolve(noise, np.ones(kernel_size) / kernel_size, mode="same")
    wind_env = 0.14 + 0.06 * np.sin(2 * np.pi * 0.18 * t)
    bed = smooth_noise * wind_env

    # Deep sub-bass atmospheric drone (45 Hz + 90 Hz)
    drone_freq = 42.0 if preset == "scifi" else 52.0
    drone = (np.sin(2 * np.pi * drone_freq * t) * 0.28 + np.sin(2 * np.pi * (drone_freq * 2) * t) * 0.10)
    drone *= 0.65 + 0.35 * np.sin(2 * np.pi * 0.12 * t)

    # Subtle heartbeat / pulse accents every ~2.4s
    pulse = np.zeros(total_samples)
    beat_pos = 0.5
    while beat_pos + 0.15 < total_duration:
        idx = int(beat_pos * sample_rate)
        blen = int(0.14 * sample_rate)
        bt = np.linspace(0, 0.14, blen)
        pulse[idx:idx + blen] += np.sin(2 * np.pi * 55 * bt) * np.exp(-bt * 24) * 0.22
        beat_pos += 2.4

    combined = bed + drone + pulse

    # Smooth 0.6s fade-in and 0.8s fade-out
    fi = min(total_samples // 4, int(0.6 * sample_rate))
    fo = min(total_samples // 4, int(0.8 * sample_rate))
    combined[:fi] *= np.linspace(0.0, 1.0, fi)
    combined[-fo:] *= np.linspace(1.0, 0.0, fo)

    max_val = np.max(np.abs(combined))
    if max_val > 0:
        combined = (combined / max_val) * 0.60

    int_samples = (combined * 32767).astype(np.int16)
    output_wav_path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(output_wav_path), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(int_samples.tobytes())
    print(f"[SFX ENGINE v2] Generated procedural SFX ({preset}, {total_duration:.2f}s) -> {output_wav_path}")


def assemble_clips_with_xfade(clips: list, output_mp4: Path, fade_sec: float = 0.4, preset: str = "dark_ambient", fps: int = 30):
    if len(clips) < 2:
        raise ValueError("Provide at least 2 video clips for xfade transition assembly.")

    durations = [get_duration(c) for c in clips]
    eff_fade = min(fade_sec, min(durations) * 0.30)
    total_dur = sum(durations) - (len(clips) - 1) * eff_fade

    sfx_wav = output_mp4.with_suffix(".sfx.wav")
    generate_procedural_sfx(sfx_wav, total_dur, preset=preset)

    cmd = ["ffmpeg", "-y"]
    for c in clips:
        cmd.extend(["-i", str(c)])
    sfx_idx = len(clips)
    cmd.extend(["-i", str(sfx_wav)])

    fc = []
    for i in range(len(clips)):
        fc.append(f"[{i}:v]settb=AVTB,fps={fps},format=yuv420p[v{i}]")

    prev = "v0"
    offset = 0.0
    for i in range(1, len(clips)):
        offset += durations[i - 1] - eff_fade
        out_lbl = f"xf{i}"
        fc.append(f"[{prev}][v{i}]xfade=transition=fade:duration={eff_fade:.3f}:offset={offset:.3f}[{out_lbl}]")
        prev = out_lbl

    fc.append(f"[{prev}]format=yuv420p[vfinal]")
    fc.append(f"[{sfx_idx}:a]aformat=channel_layouts=stereo:sample_rates=48000,loudnorm=I=-14:TP=-1.5:LRA=10[afinal]")

    output_mp4.parent.mkdir(parents=True, exist_ok=True)
    cmd.extend([
        "-filter_complex", ";".join(fc),
        "-map", "[vfinal]",
        "-map", "[afinal]",
        "-c:v", "h264_nvenc", "-preset", "p6", "-b:v", "14M",
        "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart",
        str(output_mp4),
    ])

    subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
    print(f"[SFX ENGINE v2] [OK] Master clip assembled -> {output_mp4} ({total_dur:.2f}s)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gece Lore Dynamic Cinematic SFX & Xfade Engine (v2)")
    parser.add_argument("--clips-dir", help="Directory containing ordered .mp4 clips")
    parser.add_argument("--clips", nargs="+", help="Explicit list of ordered .mp4 clip paths")
    parser.add_argument("--output", required=True, help="Output master .mp4 path")
    parser.add_argument("--fade", type=float, default=0.4, help="Cross-dissolve duration in seconds")
    parser.add_argument("--preset", choices=["dark_ambient", "scifi", "feudal_wind", "gothic_hall"], default="dark_ambient")
    parser.add_argument("--fps", type=int, default=30)
    args = parser.parse_args()

    clip_list = []
    if args.clips:
        clip_list = [Path(c).resolve() for c in args.clips]
    elif args.clips_dir:
        clip_list = [Path(p).resolve() for p in sorted(glob.glob(os.path.join(args.clips_dir, "*.mp4")))]
    else:
        parser.error("Provide --clips or --clips-dir.")

    assemble_clips_with_xfade(clip_list, Path(args.output).resolve(), fade_sec=args.fade, preset=args.preset, fps=args.fps)
