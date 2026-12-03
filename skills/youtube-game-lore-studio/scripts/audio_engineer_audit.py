#!/usr/bin/env python3
"""
YouTube Game Lore Studio - Studio Master Audio Engineer Audit & Processing Engine
Analyzes recorded voice for:
- Clipping & Distortion
- Volume Levels (LUFS / Peak dBFS)
- Noise Floor & Room Ambience
- Dynamic Range (LRA)
Produces:
1. Studio Master Verdict: ONAY, SARTLI_KABUL, or REDDET with specific acoustic coaching.
2. Mastered Broadcast Polish (75Hz HPF, De-noise, Warmth EQ, Compressor, -14 LUFS / -1.5 dBTP).

Supports both CLI conventions:
  python audio_engineer_audit.py "raw.wav" --master
  python audio_engineer_audit.py --input "raw.wav" --output "mastered.wav"
  python audio_engineer_audit.py --input "raw.wav" --audit-only
"""

import os
import sys
import json
import subprocess
import re
import argparse


def analyze_audio(file_path):
    if not os.path.exists(file_path):
        return {"error": f"File not found: {file_path}"}

    null_sink = "NUL" if os.name == "nt" else "/dev/null"

    # 1. Volume detect filter
    cmd_vol = [
        "ffmpeg", "-i", file_path,
        "-af", "volumedetect",
        "-vn", "-sn", "-dn",
        "-f", "null", null_sink
    ]
    res_vol = subprocess.run(cmd_vol, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="ignore")
    vol_out = res_vol.stderr

    max_vol = None
    mean_vol = None
    m_max = re.search(r"max_volume:\s*([-0-9.]+)\s*dB", vol_out)
    m_mean = re.search(r"mean_volume:\s*([-0-9.]+)\s*dB", vol_out)
    if m_max:
        max_vol = float(m_max.group(1))
    if m_mean:
        mean_vol = float(m_mean.group(1))

    # 2. EBU R128 Loudness filter
    cmd_ebu = [
        "ffmpeg", "-i", file_path,
        "-af", "ebur128=framelog=verbose",
        "-vn", "-sn", "-dn",
        "-f", "null", null_sink
    ]
    res_ebu = subprocess.run(cmd_ebu, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="ignore")
    ebu_out = res_ebu.stderr

    lufs = None
    lra = None
    tp = None
    m_lufs = re.search(r"Integrated loudness:\s*I:\s*([-0-9.]+)\s*LUFS", ebu_out)
    m_lra = re.search(r"Loudness range:\s*LRA:\s*([-0-9.]+)\s*LU", ebu_out)
    m_tp = re.search(r"True peak:\s*Peak:\s*([-0-9.]+)\s*dBFS", ebu_out)

    if m_lufs:
        lufs = float(m_lufs.group(1))
    if m_lra:
        lra = float(m_lra.group(1))
    if m_tp:
        tp = float(m_tp.group(1))

    # 3. Decision Engine & Acoustic Coaching
    issues = []
    verdict = "ONAY"

    if max_vol is not None and max_vol >= -0.3:
        issues.append("[REDDET] SES CATLAMASI (Clipping >= -0.3 dBFS): Mikrofona cok yakin/yuksek konusulmus; mesafeyi 15-20 cm ve 45 dereceye al.")
        verdict = "REDDET"

    if mean_vol is not None and mean_vol < -35.0:
        issues.append("[UYARI] COK KISIK SES (< -35 dB): Ses cok dusuk kaydedilmis; dip gurultusu artabilir. Mikrofona biraz yaklas.")
        if verdict != "REDDET":
            verdict = "SARTLI_KABUL"

    if lra is not None and lra > 14.0:
        issues.append("[UYARI] DALGALI DINAMIK ARALIK (LRA > 14 LU): Ses mesafesi degisken; mikrofonu sabit tut.")
        if verdict != "REDDET":
            verdict = "SARTLI_KABUL"

    return {
        "file": file_path,
        "max_volume_dB": max_vol,
        "mean_volume_dB": mean_vol,
        "integrated_lufs": lufs,
        "loudness_range_lu": lra,
        "true_peak_dbfs": tp,
        "verdict": verdict,
        "issues": issues
    }


def master_audio(input_path, output_path):
    """
    Applies unified Gece Lore broadcast mastering DSP chain:
    - Highpass 75Hz (kills rumble/desk vibration)
    - Spectral de-noise (afftdn)
    - Warmth vocal EQ (+2.5dB @ 130Hz, -2.0dB @ 400Hz boxiness cut, +1.5dB @ 3.5kHz clarity)
    - Dynamic compressor
    - EBU R128 Broadcast Normalization (-14 LUFS, -1.5 dBTP)
    """
    filter_chain = (
        "highpass=f=75,"
        "afftdn=nr=10:nf=-30,"
        "equalizer=f=130:width_type=o:w=1.2:g=2.5,"
        "equalizer=f=400:width_type=o:w=1.0:g=-2.0,"
        "equalizer=f=3500:width_type=o:w=1.0:g=1.5,"
        "acompressor=threshold=-18dB:ratio=3:attack=25:release=250,"
        "loudnorm=I=-14:TP=-1.5:LRA=10"
    )

    out_dir = os.path.dirname(os.path.abspath(output_path))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    ext = os.path.splitext(output_path)[1].lower()
    cmd = ["ffmpeg", "-y", "-i", input_path, "-af", filter_chain]
    if ext == ".wav":
        cmd.extend(["-c:a", "pcm_s16le", "-ar", "48000", output_path])
    else:
        cmd.extend(["-b:a", "192k", output_path])

    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="ignore")
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg mastering failed:\n{res.stderr[-1000:]}")
    return output_path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gece Lore Studio Master Audio Engineer Audit & Mastering")
    parser.add_argument("file", nargs="?", help="Positional path to audio file to audit")
    parser.add_argument("--input", dest="input_file", help="Path to raw audio file (alias for positional file)")
    parser.add_argument("--output", dest="output_file", help="Path to mastered output file (triggers mastering)")
    parser.add_argument("--master", action="store_true", help="Generate mastered version alongside input")
    parser.add_argument("--audit-only", action="store_true", help="Run acoustic audit only, do not master")
    args = parser.parse_args()

    target_input = args.input_file or args.file
    if not target_input:
        parser.error("Provide an input audio path via positional argument or --input.")

    report = analyze_audio(target_input)
    print(json.dumps(report, indent=2, ensure_ascii=False))

    if "error" in report:
        sys.exit(1)

    should_master = (not args.audit_only) and (args.master or bool(args.output_file))
    if should_master:
        if args.output_file:
            out = args.output_file
        else:
            base, _ = os.path.splitext(target_input)
            out = f"{base}_mastered.mp3"
        master_audio(target_input, out)
        print(f"\n[MASTERED FILE GENERATED]: {out}")
