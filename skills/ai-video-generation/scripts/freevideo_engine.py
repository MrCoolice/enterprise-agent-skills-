#!/usr/bin/env python3
"""
FreeVideo Local ComfyUI All-in-One API Bridge (RTX 4070 - $0 Local Studio)
--------------------------------------------------------------------------
Connects Antigravity / GölgeSiber production skills directly to the local
FreeVideo ComfyUI server (http://127.0.0.1:8188) via standard library HTTP.

Modes (--mode):
  - video (default): Text-to-Video+Audio (T2VA), Image-to-Video+Audio (I2VA via --first),
                     First-to-Last Frame (FL2VA via --first --last), Video Extension (--continue-from)
  - image:           Text-to-Image & Reference Image Editing via FreeVideo built-in image_gen
                     (qwen-image-2.1-turbo, minimax-h3-image, moss-image-sft)
  - music:           Royalty-free instrumental BGM via FreeVideo ACE-Step 1.5 XL Turbo

All outputs default to C:\\Projects\\GolgeStudio_Work\\FreeVideo_Outputs (Nextcloud TBW safe).
"""

from __future__ import annotations

import argparse
import json
import mimetypes
import os
import random
import shutil
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from datetime import datetime
from pathlib import Path

DEFAULT_SERVER = os.environ.get("FREEVIDEO_COMFY_URL", "http://127.0.0.1:8188").rstrip("/")
DEFAULT_OUTPUT_DIR = Path(r"C:\Projects\GolgeStudio_Work\FreeVideo_Outputs")
COMFY_ROOT = Path(r"C:\Projects\ComfyUI_Setup\ComfyUI_windows_portable\ComfyUI")

PRESETS: dict[str, tuple[int, int]] = {
    "youtube": (1344, 768),
    "16:9": (1344, 768),
    "shorts": (768, 1344),
    "reels": (768, 1344),
    "9:16": (768, 1344),
    "square": (1024, 1024),
    "1:1": (1024, 1024),
    "fast-16:9": (960, 544),
    "fast-9:16": (544, 960),
}

IMAGE_MODELS = ("qwen-image-2.1-turbo", "minimax-h3-image", "moss-image-sft")
MUSIC_STYLES = ("cinematic", "pop", "electronic", "piano", "folk", "ambient")
MUSIC_MOODS = ("calm", "upbeat", "tense", "warm", "sad")


def http_json(
    url: str,
    data: dict | None = None,
    extra_headers: dict[str, str] | None = None,
    timeout: int = 30,
) -> dict:
    headers = {"Accept": "application/json"}
    if extra_headers:
        headers.update(extra_headers)
    body = None
    if data is not None:
        body = json.dumps(data).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=body, headers=headers, method="POST" if data is not None else "GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code} from {url}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(
            f"Cannot connect to FreeVideo ComfyUI server at {url}: {exc.reason}. "
            "Make sure FreeVideo.exe / ComfyUI is running on port 8188."
        ) from exc


def upload_image(server: str, image_path: Path) -> str:
    """Uploads a local image to ComfyUI /upload/image and returns its server filename."""
    if not image_path.is_file():
        raise FileNotFoundError(f"Image not found: {image_path}")

    boundary = f"----FreeVideoBridge{uuid.uuid4().hex}"
    mime_type = mimetypes.guess_type(str(image_path))[0] or "image/png"
    file_bytes = image_path.read_bytes()

    parts = [
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="image"; filename="{image_path.name}"\r\n'
        f"Content-Type: {mime_type}\r\n\r\n".encode("utf-8"),
        file_bytes,
        b"\r\n",
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="overwrite"\r\n\r\ntrue\r\n'.encode("utf-8"),
        f"--{boundary}--\r\n".encode("utf-8"),
    ]
    payload = b"".join(parts)

    req = urllib.request.Request(
        f"{server}/upload/image",
        data=payload,
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        result = json.loads(resp.read().decode("utf-8"))

    name = result.get("name")
    subfolder = result.get("subfolder", "")
    if not name:
        raise RuntimeError(f"Unexpected /upload/image response: {result}")
    return f"{subfolder}/{name}" if subfolder else name


def round_to_32(value: int) -> int:
    return max(256, min(4096, ((value + 16) // 32) * 32))


def download_via_view(server: str, filename: str, subfolder: str, destination: Path, file_types=("output", "input")) -> Path:
    destination.parent.mkdir(parents=True, exist_ok=True)
    last_error: Exception | None = None
    for ftype in file_types:
        query = urllib.parse.urlencode({"filename": filename, "subfolder": subfolder, "type": ftype})
        url = f"{server}/view?{query}"
        try:
            with urllib.request.urlopen(url, timeout=180) as resp, destination.open("wb") as fp:
                while True:
                    chunk = resp.read(1024 * 1024)
                    if not chunk:
                        break
                    fp.write(chunk)
            return destination
        except Exception as exc:
            last_error = exc
    raise RuntimeError(f"Could not download {subfolder}/{filename} via /view: {last_error}")


def build_video_workflow(
    *,
    prompt_text: str,
    width: int,
    height: int,
    seconds: float,
    seed: int,
    first_image_name: str | None = None,
    last_image_name: str | None = None,
    continue_from: str = "",
    two_pass: bool = True,
    base_steps: int = 8,
    refine_steps: int = 3,
    step_cache: str = "none",
    upscale_factor: str = "2",
    fast_mode: str = "none",
    force_regenerate: bool = False,
    first_frame_reference: bool = False,
    voice_reference: bool = False,
) -> dict:
    """Builds a ComfyUI API prompt dict targeting FreeVideoGenerate."""
    workflow: dict[str, dict] = {}

    fv_inputs: dict = {
        "text": prompt_text,
        "width": round_to_32(width),
        "height": round_to_32(height),
        "seconds": float(seconds),
        "seed": int(seed),
        "two_pass": bool(two_pass),
        "base_steps": int(base_steps),
        "refine_steps": int(refine_steps),
        "step_cache": step_cache,
        "upscale_factor": upscale_factor,
        "fast_mode": fast_mode,
        "force_regenerate": bool(force_regenerate),
    }

    if continue_from:
        fv_inputs["continue_from"] = continue_from
        fv_inputs["first_frame_reference"] = bool(first_frame_reference)
        fv_inputs["voice_reference"] = bool(voice_reference)

    # Images must go through FreeVideoMedia (direct tensor on `first`/`last` crashes the node).
    if first_image_name or last_image_name:
        media_inputs: dict = {"assets": "[]"}
        if first_image_name:
            workflow["2"] = {"class_type": "LoadImage", "inputs": {"image": first_image_name}}
            media_inputs["first"] = ["2", 0]
        if last_image_name:
            workflow["3"] = {"class_type": "LoadImage", "inputs": {"image": last_image_name}}
            media_inputs["last"] = ["3", 0]
        workflow["4"] = {"class_type": "FreeVideoMedia", "inputs": media_inputs}
        fv_inputs["media"] = ["4", 0]

    workflow["1"] = {"class_type": "FreeVideoGenerate", "inputs": fv_inputs}
    return workflow


def check_server(server: str) -> int:
    stats = http_json(f"{server}/system_stats", timeout=10)
    devices = stats.get("devices", [])
    gpu_info = ", ".join(
        f"{d.get('name', 'GPU')} ({d.get('vram_free', 0) / (1024**3):.1f}/{d.get('vram_total', 0) / (1024**3):.1f} GB free)"
        for d in devices
    )
    print(f"[OK] ComfyUI reachable at {server}")
    if gpu_info:
        print(f"[GPU] {gpu_info}")

    ok = True
    try:
        node_info = http_json(f"{server}/object_info/FreeVideoGenerate", timeout=10)
        if "FreeVideoGenerate" in node_info:
            print("[OK] Video: FreeVideoGenerate node is loaded.")
        else:
            print("[WARN] Video: FreeVideoGenerate node not found in /object_info.")
            ok = False
    except Exception as exc:
        print(f"[WARN] Video check failed: {exc}")
        ok = False

    try:
        img_info = http_json(f"{server}/freevideo/image-gen", timeout=10)
        models = img_info.get("models") or []
        ready_models = [m.get("id") for m in models if m.get("ready")]
        pending_models = [m.get("id") for m in models if not m.get("ready")]
        print(f"[IMAGE] Ready models: {ready_models or 'None'} | Not downloaded yet: {pending_models or 'None'}")
    except Exception as exc:
        print(f"[IMAGE] Status unavailable: {exc}")

    try:
        music_info = http_json(f"{server}/freevideo/editor/music", timeout=10)
        print(
            f"[MUSIC] Available: {music_info.get('available')} | Ready: {music_info.get('ready')}"
        )
    except Exception as exc:
        print(f"[MUSIC] Status unavailable: {exc}")

    return 0 if ok else 1


def run_video_mode(args: argparse.Namespace, prompt_text: str, width: int, height: int, seed: int) -> int:
    first_name = None
    last_name = None
    if args.first:
        first_name = args.first.name if args.dry_run else upload_image(args.server, args.first)
    if args.last:
        last_name = args.last.name if args.dry_run else upload_image(args.server, args.last)

    workflow = build_video_workflow(
        prompt_text=prompt_text,
        width=width,
        height=height,
        seconds=args.seconds,
        seed=seed,
        first_image_name=first_name,
        last_image_name=last_name,
        continue_from=args.continue_from,
        two_pass=not args.no_two_pass,
        base_steps=args.base_steps,
        refine_steps=args.refine_steps,
        step_cache=args.step_cache,
        upscale_factor=args.upscale_factor,
        fast_mode=args.fast_mode,
        force_regenerate=args.force_regenerate,
        first_frame_reference=args.first_frame_reference,
        voice_reference=args.voice_reference,
    )
    payload = {"prompt": workflow, "client_id": f"freevideo-cli-{uuid.uuid4().hex[:8]}"}

    if args.dry_run:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return 0

    print(
        f"[VIDEO] Queueing: {width}x{height}, {args.seconds}s, seed={seed}, "
        f"two_pass={not args.no_two_pass}, fast_mode={args.fast_mode}"
    )
    queued = http_json(f"{args.server}/prompt", data=payload, timeout=30)
    prompt_id = queued.get("prompt_id")
    if not prompt_id:
        raise RuntimeError(f"Failed to enqueue video job: {queued}")
    print(f"[QUEUED] prompt_id={prompt_id}")

    start = time.monotonic()
    last_log = 0.0
    record = None
    while True:
        elapsed = time.monotonic() - start
        if elapsed > args.timeout:
            raise TimeoutError(f"Timed out after {args.timeout}s waiting for prompt_id={prompt_id}")
        history = http_json(f"{args.server}/history/{prompt_id}", timeout=15)
        if prompt_id in history:
            record = history[prompt_id]
            status = record.get("status", {})
            if status.get("status_str") == "error":
                raise RuntimeError(f"FreeVideo execution failed: {json.dumps(status, ensure_ascii=False)}")
            if status.get("completed", False) or record.get("outputs"):
                break
        if elapsed - last_log >= 15.0:
            print(f"[WAIT] Generating video... ({int(elapsed)}s elapsed)", flush=True)
            last_log = elapsed
        time.sleep(args.poll_interval)

    node_output = (record.get("outputs") or {}).get("1", {})
    entry = None
    for key in ("videos", "images", "gifs"):
        items = node_output.get(key)
        if isinstance(items, list) and items:
            for item in items:
                if isinstance(item, dict) and item.get("filename"):
                    entry = item
                    break
        if entry:
            break
    if not entry:
        raise RuntimeError(f"No video found in output: {json.dumps(node_output, ensure_ascii=False)}")

    dest = args.output or (
        DEFAULT_OUTPUT_DIR / f"freevideo_{width}x{height}_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{seed}.mp4"
    )
    saved = download_via_view(
        args.server, entry["filename"], entry.get("subfolder", ""), dest, file_types=(entry.get("type", "output"),)
    )
    print(f"[DONE] Saved video: {saved} ({saved.stat().st_size / (1024 * 1024):.2f} MB)")
    return 0


def run_image_mode(args: argparse.Namespace, prompt_text: str, width: int, height: int, seed: int) -> int:
    ref_names: list[str] = []
    for ref_path in args.ref or []:
        ref_names.append(ref_path.name if args.dry_run else upload_image(args.server, ref_path))

    action = "edit" if ref_names and args.image_model != "minimax-h3-image" else "generate"
    body: dict = {
        "prompt": prompt_text,
        "width": width,
        "height": height,
        "seed": seed,
    }
    if args.image_model:
        body["model"] = args.image_model
    if ref_names:
        body["images"] = ref_names

    if args.dry_run:
        print(json.dumps({"endpoint": f"/freevideo/image-gen/{action}", "body": body}, indent=2, ensure_ascii=False))
        return 0

    info = http_json(f"{args.server}/freevideo/image-gen", timeout=15)
    token = info.get("token")
    if not token:
        raise RuntimeError(f"FreeVideo image-gen did not return a session token: {info}")
    headers = {"X-FreeVideo-Image": token}

    print(f"[IMAGE] Starting {action}: {width}x{height}, model={args.image_model or 'auto'}, seed={seed}")
    started = http_json(f"{args.server}/freevideo/image-gen/{action}", data=body, extra_headers=headers, timeout=30)
    job_id = started.get("job")
    if not job_id:
        raise RuntimeError(f"Failed to start image job: {json.dumps(started, ensure_ascii=False)}")
    print(f"[QUEUED] image job={job_id[:12]}...")

    start = time.monotonic()
    last_log = 0.0
    final_state: dict = {}
    while True:
        elapsed = time.monotonic() - start
        if elapsed > args.timeout:
            raise TimeoutError(f"Timed out after {args.timeout}s waiting for image job")
        st = http_json(f"{args.server}/freevideo/image-gen/status", data={"job": job_id}, extra_headers=headers, timeout=15)
        phase = st.get("phase")
        if phase == "complete":
            final_state = st
            break
        if phase in ("failed", "cancelled"):
            raise RuntimeError(f"Image generation {phase}: {json.dumps(st, ensure_ascii=False)}")
        if elapsed - last_log >= 10.0:
            print(f"[WAIT] Generating image ({phase or 'working'})... ({int(elapsed)}s elapsed)", flush=True)
            last_log = elapsed
        time.sleep(args.poll_interval)

    rel_file = final_state.get("file", "")
    if not rel_file:
        raise RuntimeError(f"Image job completed without file path: {final_state}")
    parts = rel_file.split("/", 1)
    subfolder, filename = (parts[0], parts[1]) if len(parts) == 2 else ("", parts[0])
    ext = Path(filename).suffix or ".png"

    dest = args.output or (
        DEFAULT_OUTPUT_DIR / f"freevideo_img_{width}x{height}_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{seed}{ext}"
    )
    saved = download_via_view(args.server, filename, subfolder, dest, file_types=("output", "input"))
    print(f"[DONE] Saved image: {saved} ({saved.stat().st_size / 1024:.1f} KB)")
    return 0


def run_music_mode(args: argparse.Namespace, prompt_text: str, seed: int) -> int:
    frames = max(24, int(round(args.seconds * 24)))
    body: dict = {"frames": frames, "seed": seed}
    if prompt_text:
        body["text"] = prompt_text[:512]
    if args.music_style and args.music_mood:
        body["style"] = args.music_style
        body["mood"] = args.music_mood

    if args.dry_run:
        print(json.dumps({"endpoint": "/freevideo/editor/music", "body": body}, indent=2, ensure_ascii=False))
        return 0

    print(f"[MUSIC] Queueing {args.seconds}s ({frames} frames), style={args.music_style}, mood={args.music_mood}, seed={seed}")
    started = http_json(f"{args.server}/freevideo/editor/music", data=body, timeout=30)
    job_id = started.get("id")
    if not job_id:
        raise RuntimeError(f"Failed to start music job: {json.dumps(started, ensure_ascii=False)}")
    print(f"[QUEUED] music id={job_id}")

    start = time.monotonic()
    last_log = 0.0
    final_job: dict = {}
    while True:
        elapsed = time.monotonic() - start
        if elapsed > args.timeout:
            raise TimeoutError(f"Timed out after {args.timeout}s waiting for music job")
        st = http_json(f"{args.server}/freevideo/editor/music?id={urllib.parse.quote(job_id)}", timeout=15)
        state = st.get("state")
        if state == "done":
            final_job = st
            break
        if state in ("failed", "cancelled"):
            raise RuntimeError(f"Music generation {state}: {json.dumps(st, ensure_ascii=False)}")
        if elapsed - last_log >= 10.0:
            pct = int(round((st.get("fraction") or 0) * 100))
            print(f"[WAIT] Composing music ({st.get('phase') or state}, {pct}%)... ({int(elapsed)}s elapsed)", flush=True)
            last_log = elapsed
        time.sleep(args.poll_interval)

    source = (final_job.get("result") or {}).get("source", "")
    rel = source.removeprefix("generated:")
    if not rel:
        raise RuntimeError(f"Music job done without source path: {final_job}")

    parts = rel.replace("\\", "/").split("/", 1)
    subfolder, filename = (parts[0], parts[1]) if len(parts) == 2 else ("", parts[0])
    ext = Path(filename).suffix or ".wav"
    dest = args.output or (
        DEFAULT_OUTPUT_DIR / f"freevideo_music_{int(args.seconds)}s_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{seed}{ext}"
    )

    local_candidates = [
        COMFY_ROOT / "output" / rel,
        COMFY_ROOT / "temp" / rel,
        COMFY_ROOT / "input" / rel,
    ]
    copied = False
    for cand in local_candidates:
        if cand.is_file():
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(cand, dest)
            copied = True
            break
    if not copied:
        download_via_view(args.server, filename, subfolder, dest, file_types=("output", "temp", "input"))

    print(f"[DONE] Saved music: {dest} ({dest.stat().st_size / (1024 * 1024):.2f} MB)")
    return 0


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Local FreeVideo (ComfyUI 127.0.0.1:8188) Video / Image / Music CLI Bridge"
    )
    parser.add_argument("--server", default=DEFAULT_SERVER, help=f"ComfyUI URL (default: {DEFAULT_SERVER})")
    parser.add_argument("--check", action="store_true", help="Check Video, Image, and Music readiness and exit")
    parser.add_argument("--mode", choices=("video", "image", "music"), default="video", help="Generation mode")
    parser.add_argument("--prompt", default="", help="Prompt text (scene/image/music description)")
    parser.add_argument("--prompt-file", type=Path, help="Read prompt text from a UTF-8 file")
    parser.add_argument("--preset", choices=sorted(PRESETS.keys()), default="youtube", help="Resolution preset")
    parser.add_argument("--width", type=int, help="Override width (rounded to multiple of 32)")
    parser.add_argument("--height", type=int, help="Override height (rounded to multiple of 32)")
    parser.add_argument("--seconds", type=float, default=5.0, help="Duration in seconds (video or music)")
    parser.add_argument("--seed", type=int, help="Random seed (default: random)")

    # Video-specific flags
    parser.add_argument("--first", type=Path, help="[video] Optional first-frame image path (I2VA)")
    parser.add_argument("--last", type=Path, help="[video] Optional last-frame image path (FL2VA / L2VA)")
    parser.add_argument("--continue-from", default="", help="[video] Existing ComfyUI MP4 path to extend")
    parser.add_argument("--first-frame-reference", action="store_true", help="[video] Reduce drift when extending")
    parser.add_argument("--voice-reference", action="store_true", help="[video] Keep voice consistent when extending")
    parser.add_argument("--no-two-pass", action="store_true", help="[video] Disable faster two-pass sampling")
    parser.add_argument("--base-steps", type=int, default=8, help="[video] First-pass steps (default: 8)")
    parser.add_argument("--refine-steps", type=int, default=3, help="[video] Second-pass steps (default: 3)")
    parser.add_argument("--step-cache", choices=("none", "easycache-av", "fbcache"), default="none")
    parser.add_argument("--upscale-factor", choices=("2", "1.5", "1.2"), default="2")
    parser.add_argument("--fast-mode", choices=("none", "fast2"), default="none")
    parser.add_argument("--force-regenerate", action="store_true", help="[video] Bypass local cache")

    # Image-specific flags
    parser.add_argument("--image-model", choices=IMAGE_MODELS, help="[image] Image model (default: auto-ready)")
    parser.add_argument("--ref", type=Path, action="append", help="[image] Reference image path (repeatable)")

    # Music-specific flags
    parser.add_argument("--music-style", choices=MUSIC_STYLES, help="[music] Preset style (pair with --music-mood)")
    parser.add_argument("--music-mood", choices=MUSIC_MOODS, help="[music] Preset mood (pair with --music-style)")

    # Common output & polling flags
    parser.add_argument("--output", type=Path, help="Destination file path")
    parser.add_argument("--poll-interval", type=float, default=3.0, help="Status poll interval in seconds")
    parser.add_argument("--timeout", type=int, default=1800, help="Max wait timeout in seconds (default: 1800)")
    parser.add_argument("--dry-run", action="store_true", help="Print the API payload without sending")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv if argv is not None else sys.argv[1:])

    if args.check:
        return check_server(args.server)

    prompt_text = args.prompt.strip()
    if args.prompt_file:
        prompt_text = args.prompt_file.read_text(encoding="utf-8").strip()

    if args.mode in ("video", "image") and not prompt_text:
        print(f"[ERROR] --prompt or --prompt-file is required for --mode {args.mode}.", file=sys.stderr)
        return 2
    if args.mode == "music" and not prompt_text and not (args.music_style and args.music_mood):
        args.music_style = args.music_style or "cinematic"
        args.music_mood = args.music_mood or "calm"

    preset_w, preset_h = PRESETS[args.preset]
    width = round_to_32(args.width if args.width else preset_w)
    height = round_to_32(args.height if args.height else preset_h)
    seed = args.seed if args.seed is not None else random.randint(1, 2**31 - 1)

    if args.mode == "video":
        return run_video_mode(args, prompt_text, width, height, seed)
    if args.mode == "image":
        return run_image_mode(args, prompt_text, width, height, seed)
    return run_music_mode(args, prompt_text, seed)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("\n[ABORTED] Interrupted by user.", file=sys.stderr)
        raise SystemExit(130)
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        raise SystemExit(1)
