#!/usr/bin/env python3
"""
Gece Lore Unified Multi-Engine Turkish TTS Narrator & 5-Gear Audio Drama Director (v2.0)

Engines:
  1. gemini     : Google Gemini 3.8 Flash TTS (gemini-3.8-flash-tts, v1beta) - Primary cinematic engine
  2. chatterbox : Local RTX 4070 Chatterbox Multilingual (MIT license, tr, zero-shot voice cloning)
  3. edge       : Microsoft Edge Neural TTS (backup / robotic effect only)

5-Gear Anti-Monotony Pacing System (Rule 12):
  - V1_HOOK    : Intimate, intriguing midnight draw-in (~15%)
  - V2_FLOW    : Natural, lively conversational Turkish documentary storytelling (~45% - backbone!)
  - V3_TENSION : Faster energized drama, urgency, sharp verb emphasis (~20%)
  - V4_FEMALE  : Gender-matched female character dialogue (Rule 11, Aoede/Leda)
  - V4_PHANTOM : Gender-matched dark phantom/villain dialogue (Fenrir + eerie subtle echo)
  - V5_CLIMAX  : Slow heartfelt emotional peak / bittersweet quiet peace (~10% contrast)
"""

import argparse
import asyncio
import base64
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


PACING_GEARS: Dict[str, Dict[str, Any]] = {
    "V1_HOOK": {
        "voice": "Charon",
        "pause_after": 0.65,
        "effect": "none",
        "style": (
            "Intimate, intriguing Turkish late-night storyteller speaking close to the mic. "
            "Quiet curiosity and subtle suspense, clear natural diction, drawing the listener in."
        ),
    },
    "V2_FLOW": {
        "voice": "Charon",
        "pause_after": 0.35,
        "effect": "none",
        "style": (
            "Natural, engaging, conversational Turkish documentary narrator speaking with lively energy "
            "and expressive rising-and-falling intonation, like a charismatic friend telling a gripping true story. "
            "Smooth crisp tempo, warm baritone, never monotone, never sleepy or droning."
        ),
    },
    "V3_TENSION": {
        "voice": "Charon",
        "pause_after": 0.25,
        "effect": "none",
        "style": (
            "Urgent, energized, dramatic Turkish thriller storyteller. "
            "Noticeably brisker momentum, sharp dynamic vocal emphasis on action verbs and turning points, "
            "vivid cinematic intensity without shouting."
        ),
    },
    "V4_FEMALE": {
        "voice": "Aoede",
        "pause_after": 0.80,
        "effect": "none",
        "style": (
            "Fragile, heartbroken, deeply emotional young Turkish woman whispering a tragic farewell "
            "with trembling vulnerability and soft breathy realism."
        ),
    },
    "V4_PHANTOM": {
        "voice": "Fenrir",
        "pause_after": 0.85,
        "effect": "phantom",
        "style": (
            "Cold, menacing, gravelly dark phantom speaking through midnight fog in Turkish. "
            "Haunting low menace, deliberate chilling pauses."
        ),
    },
    "V5_CLIMAX": {
        "voice": "Charon",
        "pause_after": 0.95,
        "effect": "none",
        "style": (
            "Slow down tenderly with heartfelt emotional gravity, bittersweet warmth, "
            "and dignified quiet reflection. Deeply human and moving."
        ),
    },
}

DEFAULT_STYLE_TR = PACING_GEARS["V2_FLOW"]["style"]

GEMINI_VOICE_PRESETS = {
    "male_deep": "Charon",
    "male_breathy": "Enceladus",
    "male_firm": "Orus",
    "male_dark": "Fenrir",
    "female_warm": "Aoede",
    "female_firm": "Kore",
    "female_soft": "Leda",
}

EDGE_VOICE_PRESETS = {
    "male": "tr-TR-AhmetNeural",
    "female": "tr-TR-EmelNeural",
}


_TR_ONES = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
_TR_TENS = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]


def int_to_turkish(n: int) -> str:
    """Convert non-negative integer (0..999999) into natural spoken Turkish words."""
    if n == 0:
        return "sıfır"
    parts: List[str] = []
    if n >= 1000:
        thousands = n // 1000
        n %= 1000
        parts.append("bin" if thousands == 1 else f"{int_to_turkish(thousands)} bin")
    if n >= 100:
        hundreds = n // 100
        n %= 100
        parts.append("yüz" if hundreds == 1 else f"{_TR_ONES[hundreds]} yüz")
    if n >= 10:
        parts.append(_TR_TENS[n // 10])
        n %= 10
    if n > 0:
        parts.append(_TR_ONES[n])
    return " ".join(p for p in parts if p)


def normalize_turkish_numbers(text: str) -> str:
    """Replace standalone Arabic numerals with spoken Turkish words so TTS models never misread digits."""
    def _repl(match: re.Match) -> str:
        raw = match.group(0)
        try:
            val = int(raw)
        except ValueError:
            return raw
        if 0 <= val <= 999999:
            return int_to_turkish(val)
        return raw

    return re.sub(r"\b\d{1,6}\b", _repl, text)


def extract_narration_paragraphs(script_path: str) -> List[str]:
    """Extract clean spoken Turkish paragraphs from a Gece Lore SENARYO.md file."""
    raw = Path(script_path).read_text(encoding="utf-8")
    # Split cleanly after the FULL heading line (never mid-heading!)
    parts = re.split(r"^##\s+.*SENARYO.*$", raw, maxsplit=1, flags=re.MULTILINE | re.IGNORECASE)
    if len(parts) == 2:
        raw = parts[1]

    paragraphs: List[str] = []
    for line in raw.splitlines():
        s = line.strip()
        if not s or s.startswith("#") or s.startswith("---"):
            continue
        if s.startswith(("*(Müzik:", "*(Muzik:", "*(Görsel:", "*(Gorsel:", "[")):
            continue
        s = re.sub(r"^>\s*", "", s)
        s = s.strip("*\" ")
        s = s.replace('*"', "").replace('"*', "")
        if s:
            paragraphs.append(s)
    return paragraphs


def assert_no_leaked_metadata(texts: List[str]) -> None:
    """Hard pre-TTS guard: fail loudly if any markdown heading or stage cue leaked into spoken text."""
    forbidden_patterns = [
        r"\bSENARYO\s+METN",
        r"\bTAM\s+SENARYO\b",
        r"\bPERDEL[İI]\b",
        r"\bFONET[İI]K\s+TELAFFUZ\b",
        r"\*\(M[üu]zik:",
        r"\*\(G[öo]rsel:",
        r"^#{1,6}\s",
    ]
    for idx, t in enumerate(texts, start=1):
        for pat in forbidden_patterns:
            if re.search(pat, t, flags=re.IGNORECASE):
                raise ValueError(
                    f"[PRE-TTS GUARD BLOCKED] Leaked script metadata detected in beat #{idx}: {t[:100]!r}"
                )


def split_chunks(text: str, max_chars: int = 320) -> List[str]:
    """Split text cleanly along sentence boundaries without breaking Turkish words."""
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= max_chars:
        return [text]

    sentences = re.split(r"(?<=[.!?…])\s+", text)
    chunks: List[str] = []
    buf = ""
    for sent in sentences:
        if not buf:
            buf = sent
        elif len(buf) + 1 + len(sent) <= max_chars:
            buf = f"{buf} {sent}"
        else:
            chunks.append(buf)
            buf = sent
    if buf:
        chunks.append(buf)
    return chunks


def _apply_clip_effect(in_wav: str, out_wav: str, effect: str) -> None:
    """Normalize a clip to 48kHz stereo WAV and apply optional character spatial effect."""
    if effect == "phantom":
        af = "highpass=f=110,lowpass=f=6500,aecho=0.8:0.7:55|110:0.28|0.18"
        cmd = ["ffmpeg", "-y", "-i", in_wav, "-af", af, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", out_wav]
    elif effect == "memory":
        af = "highpass=f=220,lowpass=f=4800,aecho=0.8:0.8:40:0.22"
        cmd = ["ffmpeg", "-y", "-i", in_wav, "-af", af, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", out_wav]
    else:
        cmd = ["ffmpeg", "-y", "-i", in_wav, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", out_wav]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def run_ffmpeg_concat_variable(parts_with_pauses: List[Tuple[str, float, str]], out_path: str) -> None:
    """Concatenate clips with per-clip spatial effects and custom dynamic pauses."""
    with tempfile.TemporaryDirectory() as tmpdir:
        norm_files: List[str] = []
        for idx, (pf, pause_sec, effect) in enumerate(parts_with_pauses):
            nf = os.path.join(tmpdir, f"part_{idx:04d}.wav")
            _apply_clip_effect(pf, nf, effect)
            norm_files.append(nf)
            if idx < len(parts_with_pauses) - 1 and pause_sec > 0.02:
                sil = os.path.join(tmpdir, f"sil_{idx:04d}.wav")
                subprocess.run(
                    [
                        "ffmpeg", "-y", "-f", "lavfi",
                        "-i", "anullsrc=r=48000:cl=stereo",
                        "-t", f"{pause_sec:.2f}",
                        "-c:a", "pcm_s16le", sil,
                    ],
                    check=True,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
                norm_files.append(sil)

        if len(norm_files) == 1:
            subprocess.run(
                ["ffmpeg", "-y", "-i", norm_files[0], "-c:a", "pcm_s16le", out_path],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            return

        concat_txt = os.path.join(tmpdir, "concat.txt")
        with open(concat_txt, "w", encoding="utf-8") as f:
            for nf in norm_files:
                safe = nf.replace("\\", "/")
                f.write(f"file '{safe}'\n")

        subprocess.run(
            ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", concat_txt, "-c:a", "pcm_s16le", out_path],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )


def run_ffmpeg_concat(part_files: List[str], out_path: str, pause_sec: float = 0.40) -> None:
    run_ffmpeg_concat_variable([(pf, pause_sec, "none") for pf in part_files], out_path)


def apply_gece_lore_mastering(in_wav: str, final_out: str, add_room_tone: bool = True) -> None:
    """Apply Gece Lore cinema voice mastering: HPF 75Hz, warmth EQ, soft de-ess, micro room-tone, -14 LUFS."""
    # Warm broadcast EQ + gentle 6.5kHz de-ess dip + subtle warm studio air + loudnorm
    voice_chain = (
        "highpass=f=75,"
        "equalizer=f=130:t=q:w=1.2:g=2.5,"
        "equalizer=f=400:t=q:w=1.5:g=-2.0,"
        "equalizer=f=3500:t=q:w=1.4:g=1.5,"
        "equalizer=f=6800:t=q:w=2.0:g=-1.8,"
        "lowpass=f=16000,"
        "acompressor=threshold=-20dB:ratio=2.4:attack=15:release=140:makeup=1.5"
    )
    ext = Path(final_out).suffix.lower()
    codec_args = ["-c:a", "libmp3lame", "-b:a", "192k"] if ext == ".mp3" else ["-c:a", "pcm_s16le"]

    if add_room_tone:
        # Subtle -52 dB filtered pink noise floor breaks sterile digital silence cleanly
        dur = probe_duration(in_wav)
        fc = (
            f"[0:a]{voice_chain}[v];"
            f"anoisesrc=color=pink:r=48000:d={dur + 0.2:.2f},"
            f"highpass=f=80,lowpass=f=1200,volume=-52dB,aformat=channel_layouts=stereo[rt];"
            f"[v][rt]amix=inputs=2:duration=first:normalize=0,"
            f"loudnorm=I=-14.0:TP=-1.5:LRA=9[out]"
        )
        subprocess.run(
            ["ffmpeg", "-y", "-i", in_wav, "-filter_complex", fc, "-map", "[out]", "-ar", "48000", "-ac", "2", *codec_args, final_out],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    else:
        subprocess.run(
            ["ffmpeg", "-y", "-i", in_wav, "-af", f"{voice_chain},loudnorm=I=-14.0:TP=-1.5:LRA=9", "-ar", "48000", "-ac", "2", *codec_args, final_out],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )


def synth_edge(paragraphs: List[str], out_wav: str, voice: str, rate: str, pitch: str) -> None:
    import edge_tts

    voice_name = EDGE_VOICE_PRESETS.get(voice, voice)
    print(f"[TTS:EDGE] Voice={voice_name} | Rate={rate} | Pitch={pitch} | Chunks={len(paragraphs)}")

    async def _run_all(tmpdir: str) -> List[str]:
        parts: List[str] = []
        for i, p in enumerate(paragraphs):
            part_mp3 = os.path.join(tmpdir, f"edge_{i:04d}.mp3")
            comm = edge_tts.Communicate(p, voice=voice_name, rate=rate, pitch=pitch)
            await comm.save(part_mp3)
            parts.append(part_mp3)
        return parts

    with tempfile.TemporaryDirectory() as tmpdir:
        parts = asyncio.run(_run_all(tmpdir))
        run_ffmpeg_concat(parts, out_wav, pause_sec=0.40)


def _extract_gemini_audio_bytes(interaction) -> bytes:
    """Extract raw audio bytes from a google-genai Interactions API response."""
    out_audio = getattr(interaction, "output_audio", None)
    if isinstance(out_audio, (bytes, bytearray)):
        return bytes(out_audio)
    if out_audio is not None:
        data = getattr(out_audio, "data", None)
        if isinstance(data, (bytes, bytearray)):
            return bytes(data)
        if isinstance(data, str):
            return base64.b64decode(data)

    steps = getattr(interaction, "steps", None) or []
    for step in reversed(steps):
        content_list = getattr(step, "content", None) or []
        for item in content_list:
            itype = getattr(item, "type", None) or (item.get("type") if isinstance(item, dict) else None)
            if itype == "audio":
                data = getattr(item, "data", None) if not isinstance(item, dict) else item.get("data")
                if isinstance(data, (bytes, bytearray)):
                    return bytes(data)
                if isinstance(data, str):
                    return base64.b64decode(data)
    raise RuntimeError("Gemini TTS response contained no audio payload.")


def _load_local_env_key() -> Optional[str]:
    """Load GEMINI_API_KEY from local gitignored .env files first, falling back to OS env."""
    candidates = [
        Path(__file__).resolve().parent.parent / ".env",
        Path(__file__).resolve().parents[3] / ".env",
    ]
    for env_path in candidates:
        if env_path.exists():
            for line in env_path.read_text(encoding="utf-8", errors="ignore").splitlines():
                s = line.strip()
                if not s or s.startswith("#") or "=" not in s:
                    continue
                k, v = s.split("=", 1)
                if k.strip() == "GEMINI_API_KEY":
                    val = v.strip().strip('"').strip("'")
                    if val:
                        return val
    return os.environ.get("GEMINI_API_KEY")


def _extract_rest_audio_bytes(data: Dict[str, Any]) -> bytes:
    """Extract raw audio bytes from a Gemini Interactions REST JSON response."""
    steps = data.get("steps") or []
    for step in reversed(steps):
        for item in step.get("content") or []:
            if item.get("type") == "audio" and item.get("data"):
                return base64.b64decode(item["data"])
    outputs = data.get("outputs") or []
    for item in reversed(outputs):
        if item.get("type") == "audio" and item.get("data"):
            return base64.b64decode(item["data"])
    raise RuntimeError(f"Gemini TTS REST response contained no audio payload. Keys: {list(data.keys())}")


def _gemini_rest_call(api_key: str, payload: Dict[str, Any], timeout_sec: float = 120.0, retries: int = 3) -> bytes:
    """Direct REST call to Gemini Interactions API with strict socket timeout and zero hidden SDK sleeps."""
    import requests

    url = "https://generativelanguage.googleapis.com/v1beta/interactions"
    headers = {
        "x-goog-api-key": api_key,
        "Content-Type": "application/json",
        "Api-Revision": "2026-05-20",
    }
    last_err = None
    for attempt in range(1, retries + 1):
        try:
            resp = requests.post(url, headers=headers, json=payload, timeout=timeout_sec)
            if resp.status_code == 200:
                return _extract_rest_audio_bytes(resp.json())
            if resp.status_code == 429:
                raise RuntimeError(f"HTTP 429 Quota/Rate Limit: {resp.text[:300]}")
            raise RuntimeError(f"HTTP {resp.status_code}: {resp.text[:300]}")
        except Exception as exc:
            last_err = exc
            print(f"  [WARN] Gemini REST attempt {attempt}/{retries} failed: {exc}", flush=True)
            if "HTTP 429" in str(exc) and "per day" in str(exc).lower():
                raise
            if attempt < retries:
                time.sleep(3.0 * attempt)
    raise RuntimeError(f"Gemini REST TTS failed after {retries} attempts: {last_err}")


def _gemini_synth_one(api_key: str, model: str, text: str, voice_name: str, style: str, retries: int = 3, timeout_sec: float = 90.0) -> bytes:
    payload = {
        "model": model,
        "input": [
            {
                "type": "user_input",
                "content": [
                    {
                        "type": "text",
                        "text": text,
                        "annotations": [
                            {
                                "type": "speech_metadata",
                                "style": style,
                            }
                        ],
                    }
                ],
            }
        ],
        "response_format": {"type": "audio"},
        "generation_config": {
            "speech_config": [{"voice": voice_name}],
        },
    }
    return _gemini_rest_call(api_key, payload, timeout_sec=timeout_sec, retries=retries)


def synth_gemini(paragraphs: List[str], out_wav: str, voice: str, style: str, model: str) -> None:
    voice_name = GEMINI_VOICE_PRESETS.get(voice, voice)
    api_key = _load_local_env_key()
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY not found in .env or environment variables.")
    print(f"[TTS:GEMINI] Model={model} | Voice={voice_name} | Chunks={len(paragraphs)}", flush=True)

    with tempfile.TemporaryDirectory() as tmpdir:
        parts: List[str] = []
        for i, p in enumerate(paragraphs):
            t0 = time.time()
            audio_bytes = _gemini_synth_one(api_key, model, normalize_turkish_numbers(p), voice_name, style)
            part_wav = os.path.join(tmpdir, f"gemini_{i:04d}.wav")
            Path(part_wav).write_bytes(audio_bytes)
            print(f"  [OK] Chunk {i + 1}/{len(paragraphs)} ({len(audio_bytes) / 1024:.1f} KB) in {time.time() - t0:.1f}s", flush=True)
            parts.append(part_wav)

        run_ffmpeg_concat(parts, out_wav, pause_sec=0.40)


def synth_gemini_director(
    director_items: List[Dict[str, Any]],
    out_wav: str,
    model: str,
    default_voice: str,
    cache_dir: Optional[str] = None,
    batch_by_act: bool = False,
) -> None:
    """Synthesize a full multi-gear, multi-voice audio drama from a director JSON plan."""
    assert_no_leaked_metadata([it["text"] for it in director_items])
    api_key = _load_local_env_key()
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY not found in .env or environment variables.")

    work_dir = Path(cache_dir) if cache_dir else Path(tempfile.mkdtemp(prefix="gecelore_dir_"))
    work_dir.mkdir(parents=True, exist_ok=True)

    if batch_by_act:
        # Group beats by act so a full 15-minute episode uses only 5 multi-speaker, multi-style API requests!
        acts_order: List[str] = []
        acts_map: Dict[str, List[Dict[str, Any]]] = {}
        for item in director_items:
            act_name = item.get("act") or "ACT"
            if act_name not in acts_map:
                acts_order.append(act_name)
                acts_map[act_name] = []
            acts_map[act_name].append(item)

        print(f"[DIRECTOR:GEMINI ACT-BATCH] Model={model} | DefaultVoice={default_voice} | Acts={len(acts_order)}", flush=True)
        parts_with_pauses: List[Tuple[str, float, str]] = []
        for idx, act_name in enumerate(acts_order):
            act_items = acts_map[act_name]
            act_wav = work_dir / f"act_{idx + 1:02d}_{act_name}.wav"
            if act_wav.exists() and act_wav.stat().st_size > 2048:
                print(f"  [CACHE] Act {idx + 1}/{len(acts_order)} [{act_name}] -> {act_wav.name}", flush=True)
            else:
                content_blocks = []
                speakers_seen: Dict[str, str] = {}
                for it in act_items:
                    gear_key = it.get("gear", "V2_FLOW")
                    gear = PACING_GEARS.get(gear_key, PACING_GEARS["V2_FLOW"])
                    raw_voice = it.get("voice") or (gear["voice"] if gear_key.startswith("V4_") else default_voice)
                    voice_name = GEMINI_VOICE_PRESETS.get(raw_voice, raw_voice)
                    style = it.get("style") or gear["style"]
                    speaker = f"Speaker_{voice_name}"
                    speakers_seen[speaker] = voice_name
                    content_blocks.append(
                        {
                            "type": "text",
                            "text": normalize_turkish_numbers(it["text"].strip()),
                            "annotations": [
                                {
                                    "type": "speech_metadata",
                                    "speaker": speaker,
                                    "style": style,
                                }
                            ],
                        }
                    )

                if len(speakers_seen) == 1:
                    only_voice = next(iter(speakers_seen.values()))
                    for blk in content_blocks:
                        blk["annotations"][0].pop("speaker", None)
                    speech_cfg = [{"voice": only_voice}]
                else:
                    speech_cfg = [{"speaker": spk, "voice": v} for spk, v in speakers_seen.items()]

                payload = {
                    "model": model,
                    "input": [{"type": "user_input", "content": content_blocks}],
                    "response_format": {"type": "audio"},
                    "generation_config": {"speech_config": speech_cfg},
                }
                t0 = time.time()
                audio_bytes = _gemini_rest_call(api_key, payload, timeout_sec=180.0, retries=3)
                act_wav.write_bytes(audio_bytes)
                print(
                    f"  [OK] Act {idx + 1}/{len(acts_order)} [{act_name}] "
                    f"({len(act_items)} beats, {len(speakers_seen)} voice(s), {len(audio_bytes) / 1024:.1f} KB) in {time.time() - t0:.1f}s",
                    flush=True,
                )
                if idx < len(acts_order) - 1:
                    time.sleep(2.0)
            parts_with_pauses.append((str(act_wav), 1.10, "none"))

        run_ffmpeg_concat_variable(parts_with_pauses, out_wav)
        return

    print(f"[DIRECTOR:GEMINI] Model={model} | DefaultVoice={default_voice} | Beats={len(director_items)}", flush=True)
    parts_with_pauses = []
    for idx, item in enumerate(director_items):
        gear_key = item.get("gear", "V2_FLOW")
        gear = PACING_GEARS.get(gear_key, PACING_GEARS["V2_FLOW"])

        raw_voice = item.get("voice") or (gear["voice"] if gear_key.startswith("V4_") else default_voice)
        voice_name = GEMINI_VOICE_PRESETS.get(raw_voice, raw_voice)
        style = item.get("style") or gear["style"]
        pause_after = float(item.get("pause_after", gear["pause_after"]))
        effect = item.get("effect") or gear.get("effect", "none")
        text = normalize_turkish_numbers(item["text"].strip())

        beat_wav = work_dir / f"beat_{idx + 1:03d}_{gear_key}_{voice_name}.wav"
        if beat_wav.exists() and beat_wav.stat().st_size > 1024:
            print(f"  [CACHE] Beat {idx + 1}/{len(director_items)} [{gear_key}|{voice_name}] -> {beat_wav.name}", flush=True)
        else:
            t0 = time.time()
            audio_bytes = _gemini_synth_one(api_key, model, text, voice_name, style, timeout_sec=60.0)
            beat_wav.write_bytes(audio_bytes)
            print(
                f"  [OK] Beat {idx + 1}/{len(director_items)} [{gear_key}|{voice_name}|{effect}] "
                f"({len(audio_bytes) / 1024:.1f} KB) in {time.time() - t0:.1f}s",
                flush=True,
            )
            if idx < len(director_items) - 1:
                time.sleep(2.0)
        parts_with_pauses.append((str(beat_wav), pause_after, effect))

    run_ffmpeg_concat_variable(parts_with_pauses, out_wav)


def synth_chatterbox(
    paragraphs: List[str],
    out_wav: str,
    ref_audio: Optional[str],
    exaggeration: float,
    cfg_weight: float,
    language: str,
) -> None:
    import torch
    import torchaudio as ta
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS

    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(
        f"[TTS:CHATTERBOX] Device={device} | Lang={language} | "
        f"Exaggeration={exaggeration} | CFG={cfg_weight} | RefAudio={ref_audio or 'Default'}"
    )
    t_load = time.time()
    model = ChatterboxMultilingualTTS.from_pretrained(device=device)
    print(f"[TTS:CHATTERBOX] Model loaded in {time.time() - t_load:.1f}s")

    chunks: List[str] = []
    for p in paragraphs:
        chunks.extend(split_chunks(normalize_turkish_numbers(p), max_chars=240))

    with tempfile.TemporaryDirectory() as tmpdir:
        parts: List[str] = []
        for i, chunk in enumerate(chunks):
            t0 = time.time()
            kwargs = {
                "language_id": language,
                "exaggeration": exaggeration,
                "cfg_weight": cfg_weight,
            }
            if ref_audio:
                kwargs["audio_prompt_path"] = ref_audio
            wav = model.generate(chunk, **kwargs)
            part_wav = os.path.join(tmpdir, f"cb_{i:04d}.wav")
            ta.save(part_wav, wav.cpu(), model.sr)
            print(f"  [OK] Chunk {i + 1}/{len(chunks)} in {time.time() - t0:.1f}s")
            parts.append(part_wav)

        run_ffmpeg_concat(parts, out_wav, pause_sec=0.40)


def probe_duration(path: str) -> float:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            path,
        ],
        text=True,
    ).strip()
    return float(out)


def main() -> None:
    parser = argparse.ArgumentParser(description="Gece Lore Multi-Engine Turkish TTS & 5-Gear Audio Drama Director (v2.0)")
    parser.add_argument("--engine", required=True, choices=["edge", "gemini", "chatterbox"])
    parser.add_argument("--text", help="Direct Turkish text to synthesize")
    parser.add_argument("--script", help="Path to Gece Lore SENARYO.md file")
    parser.add_argument("--director-json", help="Path to 5-Gear Director JSON (for dynamic tempo + multi-cast)")
    parser.add_argument("--batch-by-act", action="store_true", help="Send each Act as 1 multi-speaker multi-gear API request (5 requests/episode)")
    parser.add_argument("--cache-dir", default="", help="Optional cache directory for resumable director beats")
    parser.add_argument("--output", required=True, help="Output .wav or .mp3 path")
    parser.add_argument("--voice", default="", help="Voice name/preset (edge or gemini)")
    parser.add_argument("--gear", default="", choices=["", *PACING_GEARS.keys()], help="Apply a built-in pacing gear")
    parser.add_argument("--rate", default="-10%", help="Edge TTS speech rate (default: -10%)")
    parser.add_argument("--pitch", default="-4Hz", help="Edge TTS pitch shift (default: -4Hz)")
    parser.add_argument("--style", default="", help="Custom Gemini TTS style prompt (overrides gear)")
    parser.add_argument("--gemini-model", default="gemini-3.8-flash-tts", help="Gemini TTS model ID")
    parser.add_argument("--ref-audio", default="", help="Reference WAV/MP3 for Chatterbox zero-shot voice cloning")
    parser.add_argument("--exaggeration", type=float, default=0.72, help="Chatterbox emotional intensity (0.2-0.9)")
    parser.add_argument("--cfg-weight", type=float, default=0.35, help="Chatterbox pacing/adherence (0.2-0.7)")
    parser.add_argument("--language", default="tr", help="ISO language code for Chatterbox (default: tr)")
    parser.add_argument("--master", action="store_true", help="Apply Gece Lore -14 LUFS cinema mastering + room tone")
    parser.add_argument("--no-room-tone", action="store_true", help="Disable subtle -52 dB room tone in mastering")
    args = parser.parse_args()

    if not args.text and not args.script and not args.director_json:
        parser.error("Provide --text, --script, or --director-json.")

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmpdir:
        raw_wav = os.path.join(tmpdir, "raw_tts.wav")
        t_start = time.time()

        if args.director_json:
            if args.engine != "gemini":
                parser.error("--director-json is currently supported with --engine gemini.")
            director_items = json.loads(Path(args.director_json).read_text(encoding="utf-8"))
            default_voice = args.voice or "Charon"
            synth_gemini_director(
                director_items,
                raw_wav,
                model=args.gemini_model,
                default_voice=default_voice,
                cache_dir=args.cache_dir or None,
                batch_by_act=args.batch_by_act,
            )
        else:
            paragraphs = extract_narration_paragraphs(args.script) if args.script else [args.text.strip()]
            if args.engine == "edge":
                voice = args.voice or "male"
                synth_edge(paragraphs, raw_wav, voice=voice, rate=args.rate, pitch=args.pitch)
            elif args.engine == "gemini":
                gear_cfg = PACING_GEARS.get(args.gear, PACING_GEARS["V2_FLOW"])
                voice = args.voice or gear_cfg["voice"]
                style = args.style or gear_cfg["style"]
                synth_gemini(paragraphs, raw_wav, voice=voice, style=style, model=args.gemini_model)
            elif args.engine == "chatterbox":
                ref = args.ref_audio or None
                synth_chatterbox(
                    paragraphs,
                    raw_wav,
                    ref_audio=ref,
                    exaggeration=args.exaggeration,
                    cfg_weight=args.cfg_weight,
                    language=args.language,
                )

        if args.master:
            print("[MASTERING] Applying Gece Lore cinema EQ + de-ess + micro room-tone + -14.0 LUFS...")
            apply_gece_lore_mastering(raw_wav, str(out_path), add_room_tone=(not args.no_room_tone))
        else:
            ext = out_path.suffix.lower()
            codec = ["-c:a", "libmp3lame", "-b:a", "192k"] if ext == ".mp3" else ["-c:a", "pcm_s16le"]
            subprocess.run(
                ["ffmpeg", "-y", "-i", raw_wav, "-ar", "48000", "-ac", "2", *codec, str(out_path)],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )

    dur = probe_duration(str(out_path))
    kb = out_path.stat().st_size / 1024
    print(f"[DONE] {out_path} | Duration: {dur:.2f}s | Size: {kb:.1f} KB | Elapsed: {time.time() - t_start:.1f}s")


if __name__ == "__main__":
    main()
