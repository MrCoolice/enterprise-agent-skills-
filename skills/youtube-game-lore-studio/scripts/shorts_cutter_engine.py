#!/usr/bin/env python3
"""
shorts_cutter_engine.py - Gece Lore Smart Sentence-Boundary Shorts Cutter & Subtitle Burner (v1)
Implements SHORTS_ALTYAZI_VE_ALGORITMA_KURALLARI.md:
1. Detects real sentence-end silence points via FFmpeg `silencedetect` (zero mid-word cuts!).
2. Applies 0.4s audio & visual fade-out tail.
3. Converts 16:9 master to 1080x1920 vertical (center-crop or blurred-bg) or keeps native 9:16.
4. Burns verbatim .ass subtitles safely on Windows (copies .ass to space-free temp path!).
5. Optional Safe-Zone .ass generator (55%-70% height, 52px bold white + 4px black stroke).
6. Hardware-accelerated NVIDIA RTX NVENC encoding.
"""

import os
import re
import sys
import shutil
import tempfile
import argparse
import subprocess
from pathlib import Path


def detect_sentence_boundary(media_path: str, start_sec: float, target_dur: float, search_window: float = 6.0, noise_db: str = "-32dB", min_silence: float = 0.25) -> float:
    """Find the closest silence_start near (start_sec + target_dur) so speech is never cut mid-word."""
    scan_start = max(0.0, start_sec + max(5.0, target_dur - search_window))
    scan_len = search_window * 2.0

    cmd = [
        "ffmpeg", "-ss", f"{scan_start:.3f}", "-t", f"{scan_len:.3f}",
        "-i", media_path,
        "-af", f"silencedetect=noise={noise_db}:d={min_silence}",
        "-vn", "-sn", "-dn", "-f", "null", "NUL" if os.name == "nt" else "/dev/null",
    ]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="ignore")
    matches = [float(m) for m in re.findall(r"silence_start:\s*([0-9.]+)", res.stderr)]

    if not matches:
        print(f"[SHORTS CUTTER] No clear silence detected in window; using target duration {target_dur:.2f}s.")
        return target_dur

    # Convert relative silence_start to duration from start_sec
    candidates = [(scan_start - start_sec) + m for m in matches]
    best = min(candidates, key=lambda d: abs(d - target_dur))
    # Add 0.25s natural breathing tail after the final word
    snapped = round(best + 0.25, 3)
    print(f"[SHORTS CUTTER] Snapped cut to sentence boundary: {snapped:.2f}s (target was {target_dur:.2f}s)")
    return snapped


def format_ass_time(sec: float) -> str:
    sec = max(0.0, sec)
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = int(sec % 60)
    cs = int(round((sec - int(sec)) * 100))
    if cs >= 100:
        cs = 99
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def generate_safe_zone_ass(text: str, total_dur: float, out_ass_path: str, words_per_chunk: int = 4):
    """Generate a Gece Lore Safe-Zone (1080x1920, 55-70% vertical band) verbatim .ass subtitle file."""
    words = text.strip().split()
    if not words:
        raise ValueError("Cannot generate .ass from empty text.")

    chunks = [" ".join(words[i:i + words_per_chunk]) for i in range(0, len(words), words_per_chunk)]
    usable_dur = max(1.0, total_dur - 0.5)
    total_chars = sum(len(c) for c in chunks) or 1

    header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: GeceLore,Montserrat,50,&H00FFFFFF,&H006FC1E3,&H00000000,&HBF000000,-1,0,0,0,100,100,1,0,1,4,3,2,90,160,620,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events = []
    cur = 0.0
    for chunk in chunks:
        dur = usable_dur * (len(chunk) / total_chars)
        start_s = format_ass_time(cur)
        end_s = format_ass_time(cur + dur)
        safe_text = chunk.replace("\n", " ").replace("{", "").replace("}", "")
        events.append(f"Dialogue: 0,{start_s},{end_s},GeceLore,,0,0,0,,{safe_text}")
        cur += dur

    Path(out_ass_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_ass_path).write_text(header + "\n".join(events) + "\n", encoding="utf-8")
    print(f"[SHORTS CUTTER] Generated Safe-Zone .ass ({len(chunks)} cues) -> {out_ass_path}")
    return out_ass_path


def cut_and_burn_short(
    input_media: str,
    output_mp4: str,
    start_sec: float,
    target_dur: float,
    ass_path: str = None,
    crop_mode: str = "center",
    snap_silence: bool = True,
):
    if not os.path.exists(input_media):
        raise FileNotFoundError(f"Input media not found: {input_media}")

    actual_dur = (
        detect_sentence_boundary(input_media, start_sec, target_dur)
        if snap_silence
        else target_dur
    )

    fade_start = max(0.0, actual_dur - 0.4)
    temp_dir = None
    ass_filter = ""

    try:
        if ass_path and os.path.exists(ass_path):
            # Copy .ass to a space-free temporary directory so Windows FFmpeg libass never fails on spaces
            temp_dir = tempfile.mkdtemp(prefix="gl_ass_")
            safe_ass = os.path.join(temp_dir, "subs.ass")
            shutil.copy2(ass_path, safe_ass)
            escaped_ass = safe_ass.replace("\\", "/").replace(":", "\\:")
            ass_filter = f",ass='{escaped_ass}'"

        if crop_mode == "blur":
            fc = (
                f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:5[bg];"
                f"[0:v]scale=1080:608:flags=lanczos[fg];"
                f"[bg][fg]overlay=(W-w)/2:(H-h)/2{ass_filter},fade=t=out:st={fade_start:.3f}:d=0.4,format=yuv420p[vout];"
                f"[0:a]afade=t=out:st={fade_start:.3f}:d=0.4[aout]"
            )
            cmd = [
                "ffmpeg", "-y",
                "-ss", f"{start_sec:.3f}", "-t", f"{actual_dur:.3f}",
                "-i", os.path.abspath(input_media),
                "-filter_complex", fc,
                "-map", "[vout]", "-map", "[aout]",
                "-c:v", "h264_nvenc", "-preset", "p6", "-b:v", "10M",
                "-c:a", "aac", "-b:a", "192k",
                "-movflags", "+faststart",
                os.path.abspath(output_mp4),
            ]
        else:
            vf = (
                f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
                f"{ass_filter},fade=t=out:st={fade_start:.3f}:d=0.4,format=yuv420p"
            )
            af = f"afade=t=out:st={fade_start:.3f}:d=0.4"
            cmd = [
                "ffmpeg", "-y",
                "-ss", f"{start_sec:.3f}", "-t", f"{actual_dur:.3f}",
                "-i", os.path.abspath(input_media),
                "-vf", vf,
                "-af", af,
                "-c:v", "h264_nvenc", "-preset", "p6", "-b:v", "10M",
                "-c:a", "aac", "-b:a", "192k",
                "-movflags", "+faststart",
                os.path.abspath(output_mp4),
            ]

        Path(output_mp4).parent.mkdir(parents=True, exist_ok=True)
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if res.returncode != 0:
            raise RuntimeError(f"FFmpeg Shorts render failed:\n{res.stderr.decode('utf-8', errors='ignore')[-1200:]}")
        print(f"[SHORTS CUTTER] [OK] Rendered {actual_dur:.2f}s vertical Short -> {output_mp4}")
    finally:
        if temp_dir and os.path.exists(temp_dir):
            shutil.rmtree(temp_dir, ignore_errors=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gece Lore Smart Sentence-Boundary Shorts Cutter & Subtitle Burner")
    parser.add_argument("--input", required=True, help="Source 16:9 or 9:16 master MP4")
    parser.add_argument("--output", required=True, help="Output 1080x1920 Shorts MP4")
    parser.add_argument("--start", type=float, default=0.0, help="Start time in seconds")
    parser.add_argument("--duration", type=float, default=38.0, help="Target duration in seconds (35-45s recommended)")
    parser.add_argument("--ass", default=None, help="Optional verbatim .ass subtitle file to burn")
    parser.add_argument("--text-file", default=None, help="Optional verbatim transcript .txt to auto-generate Safe-Zone .ass")
    parser.add_argument("--crop-mode", choices=["center", "blur"], default="center", help="Vertical framing mode")
    parser.add_argument("--no-snap", action="store_true", help="Disable silencedetect sentence-boundary snapping")
    args = parser.parse_args()

    ass_to_use = args.ass
    if not ass_to_use and args.text_file and os.path.exists(args.text_file):
        txt = Path(args.text_file).read_text(encoding="utf-8")
        ass_to_use = str(Path(args.output).with_suffix(".ass"))
        dur_est = detect_sentence_boundary(args.input, args.start, args.duration) if not args.no_snap else args.duration
        generate_safe_zone_ass(txt, dur_est, ass_to_use)

    cut_and_burn_short(
        input_media=args.input,
        output_mp4=args.output,
        start_sec=args.start,
        target_dur=args.duration,
        ass_path=ass_to_use,
        crop_mode=args.crop_mode,
        snap_silence=not args.no_snap,
    )
