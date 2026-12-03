#!/usr/bin/env python3
"""
comfyui_batch_generate.py - Gece Lore Local RTX 4070 ComfyUI Batch Image Generator (v2)
Supports canonical scenes.json (auto-normalizing image_prompt/ai_image_prompt/prompt and asset paths),
pillar-aware style suffixes (--style), dynamic episode prefixes (--prefix), and writes ready-to-render
scenes_16x9.json & scenes_9x16.json manifests for render_video_engine.py.
"""

import os
import re
import sys
import json
import time
import argparse
import subprocess
import urllib.request
import urllib.error

DEFAULT_COMFY_ROOT = r"C:\Projects\ComfyUI_Setup\ComfyUI_windows_portable"
DEFAULT_CHECKPOINT = "Juggernaut-XL_v9_RunDiffusionPhoto_v2.safetensors"
COMFY_HOST = "127.0.0.1"
COMFY_PORT = 8188

STYLE_SUFFIXES = {
    "gotik": (
        ", aged dark oil painting on canvas, low-key chiaroscuro Rembrandt lighting, "
        "deep obsidian shadows, antique tarnished gold rim light, atmospheric gothic dust, "
        "museum concept art quality, cinematic 16:9 widescreen"
    ),
    "oyun": (
        ", grimdark game concept art, monumental chiaroscuro architecture, "
        "rain and ember atmosphere, weathered metal and stone textures, 35mm anamorphic, 8k"
    ),
    "film": (
        ", 35mm Kodak 5247 film still, Panavision anamorphic horizontal flare, "
        "atmospheric haze, moody practical cinema lighting, natural film grain, 8k"
    ),
    "dizi": (
        ", moody nocturnal cinematic still, 16mm film grain, desaturated shadows "
        "with warm amber practical lighting, dramatic wide composition, 8k"
    ),
    "samurai": (
        ", moody stylized dark painterly illustration, dramatic ink wash and obsidian silhouettes, "
        "crimson and amber rim highlights, misty ancient wasteland, wide cinematic framing, 8k"
    ),
    "astronomi": (
        ", hyper-realistic astrophysics space photography, true pitch black vacuum, "
        "subtle plasma glow and gravitational light arcs, colossal cosmic scale, IMAX 8k"
    ),
    "kitap": (
        ", classic dark literary oil painting, flickering lantern illumination, "
        "aged parchment palette, misty gothic depth, contemplative atmosphere, 8k"
    ),
    "none": "",
}

NEGATIVE_PRESETS = {
    "default": (
        "text, letters, watermark, signature, logo, bright daylight, neon colors, "
        "oversaturated, plastic 3d render, blurry, low quality, deformed, modern UI, frame border, split screen"
    ),
    "samurai": (
        "text, letters, watermark, signature, logo, bright cheerful daylight, chibi, cute, "
        "plastic 3d cgi, blurry, low quality, deformed hands, modern UI, frame border, split screen"
    ),
}


def is_server_ready(base_url: str) -> bool:
    try:
        with urllib.request.urlopen(f"{base_url}/system_stats", timeout=2) as r:
            return r.status == 200
    except Exception:
        return False


def build_sdxl_workflow(
    prompt: str,
    negative: str,
    checkpoint: str,
    width: int = 1344,
    height: int = 768,
    steps: int = 30,
    cfg: float = 5.5,
    seed: int = 40000,
    filename_prefix: str = "gecelore_scene",
):
    return {
        "3": {
            "class_type": "KSampler",
            "inputs": {
                "seed": seed,
                "steps": steps,
                "cfg": cfg,
                "sampler_name": "dpmpp_2m_sde",
                "scheduler": "karras",
                "denoise": 1.0,
                "model": ["4", 0],
                "positive": ["6", 0],
                "negative": ["7", 0],
                "latent_image": ["5", 0],
            },
        },
        "4": {
            "class_type": "CheckpointLoaderSimple",
            "inputs": {"ckpt_name": checkpoint},
        },
        "5": {
            "class_type": "EmptyLatentImage",
            "inputs": {"width": width, "height": height, "batch_size": 1},
        },
        "6": {
            "class_type": "CLIPTextEncode",
            "inputs": {"text": prompt, "clip": ["4", 1]},
        },
        "7": {
            "class_type": "CLIPTextEncode",
            "inputs": {"text": negative, "clip": ["4", 1]},
        },
        "8": {
            "class_type": "VAEDecode",
            "inputs": {"samples": ["3", 0], "vae": ["4", 2]},
        },
        "9": {
            "class_type": "SaveImage",
            "inputs": {"filename_prefix": filename_prefix, "images": ["8", 0]},
        },
    }


def queue_and_wait(base_url: str, workflow: dict, comfy_output_dir: str, timeout_sec: int = 180) -> str:
    payload = json.dumps({"prompt": workflow}).encode("utf-8")
    req = urllib.request.Request(
        f"{base_url}/prompt",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        res = json.loads(resp.read().decode("utf-8"))
    prompt_id = res["prompt_id"]

    t0 = time.time()
    while time.time() - t0 < timeout_sec:
        time.sleep(1.5)
        with urllib.request.urlopen(f"{base_url}/history/{prompt_id}", timeout=15) as resp:
            hist = json.loads(resp.read().decode("utf-8"))
        if prompt_id in hist:
            outputs = hist[prompt_id].get("outputs", {})
            for node_out in outputs.values():
                imgs = node_out.get("images", [])
                if imgs:
                    fname = imgs[0]["filename"]
                    subfolder = imgs[0].get("subfolder", "")
                    return os.path.join(comfy_output_dir, subfolder, fname)
            raise RuntimeError(f"ComfyUI finished prompt {prompt_id} without image output")
    raise TimeoutError(f"ComfyUI timed out waiting for prompt {prompt_id}")


def convert_to_jpg_and_shorts(src_png: str, dst_16x9_jpg: str, dst_9x16_jpg: str):
    os.makedirs(os.path.dirname(dst_16x9_jpg), exist_ok=True)
    os.makedirs(os.path.dirname(dst_9x16_jpg), exist_ok=True)
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", src_png,
            "-vf", "scale=1920:1080:flags=lanczos",
            "-q:v", "2", dst_16x9_jpg,
        ],
        check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", dst_16x9_jpg,
            "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",
            "-q:v", "2", dst_9x16_jpg,
        ],
        check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )


def normalize_scene_record(sc: dict, idx: int, ep_dir: str) -> dict:
    sid = int(sc.get("scene_id") or sc.get("scene_index") or idx)
    asset_rel = sc.get("asset_file") or f"assets/scene_{sid:02d}.jpg"
    shorts_rel = sc.get("shorts_file") or f"assets/scene_{sid:02d}_shorts.jpg"
    raw_prompt = (
        sc.get("image_prompt")
        or sc.get("ai_image_prompt")
        or sc.get("prompt")
        or f"Dark cinematic atmospheric scene depicting: {sc.get('narration_excerpt', 'ancient mystery')}"
    )
    return {
        "scene_id": sid,
        "duration_sec": sc.get("duration_sec") or sc.get("duration_seconds") or sc.get("duration") or 8,
        "asset_file": asset_rel,
        "shorts_file": shorts_rel,
        "dst16": os.path.join(ep_dir, asset_rel) if not os.path.isabs(asset_rel) else asset_rel,
        "dst9": os.path.join(ep_dir, shorts_rel) if not os.path.isabs(shorts_rel) else shorts_rel,
        "raw_prompt": raw_prompt.replace("--ar 16:9", "").strip(),
    }


def write_render_manifests(ep_dir: str, normalized: list):
    manifest_16 = [
        {"scene_id": n["scene_id"], "image": n["dst16"], "duration_sec": n["duration_sec"]}
        for n in normalized
    ]
    manifest_9 = [
        {"scene_id": n["scene_id"], "image": n["dst9"], "duration_sec": n["duration_sec"]}
        for n in normalized
    ]
    p16 = os.path.join(ep_dir, "scenes_16x9.json")
    p9 = os.path.join(ep_dir, "scenes_9x16.json")
    with open(p16, "w", encoding="utf-8") as f:
        json.dump(manifest_16, f, indent=2, ensure_ascii=False)
    with open(p9, "w", encoding="utf-8") as f:
        json.dump(manifest_9, f, indent=2, ensure_ascii=False)
    print(f"[COMFYUI BATCH] Manifests ready: {p16} & {p9}", flush=True)


def main():
    parser = argparse.ArgumentParser(description="Gece Lore Local RTX ComfyUI Batch Scene Generator (v2)")
    parser.add_argument("--scenes-json", required=True, help="Path to canonical scenes.json")
    parser.add_argument("--ep-dir", required=True, help="Episode base directory")
    parser.add_argument("--style", choices=list(STYLE_SUFFIXES.keys()), default="gotik", help="Visual pillar style suffix")
    parser.add_argument("--prefix", default=None, help="Output filename prefix (auto-derived from ep-dir if omitted)")
    parser.add_argument("--comfy-root", default=DEFAULT_COMFY_ROOT)
    parser.add_argument("--checkpoint", default=DEFAULT_CHECKPOINT)
    parser.add_argument("--steps", type=int, default=30)
    parser.add_argument("--cfg", type=float, default=5.5)
    parser.add_argument("--limit", type=int, default=0, help="Max missing scenes to generate (0 = all)")
    args = parser.parse_args()

    ep_dir = os.path.abspath(args.ep_dir)
    prefix = args.prefix or re.sub(r"[^a-zA-Z0-9_]+", "_", os.path.basename(ep_dir)).lower()[:24]
    style_suffix = STYLE_SUFFIXES[args.style]
    neg_prompt = NEGATIVE_PRESETS.get(args.style, NEGATIVE_PRESETS["default"])

    with open(args.scenes_json, "r", encoding="utf-8") as f:
        raw_scenes = json.load(f)

    normalized = [normalize_scene_record(sc, idx, ep_dir) for idx, sc in enumerate(raw_scenes, 1)]
    missing = [n for n in normalized if not os.path.exists(n["dst16"])]

    if not missing:
        print("[COMFYUI BATCH] All scenes already exist on disk. Refreshing render manifests...")
        write_render_manifests(ep_dir, normalized)
        return

    if args.limit > 0:
        missing = missing[: args.limit]

    print(f"[COMFYUI BATCH v2] Missing scenes: {len(missing)} | Style: {args.style} | Prefix: {prefix}")

    base_url = f"http://{COMFY_HOST}:{COMFY_PORT}"
    comfy_py = os.path.join(args.comfy_root, "python_embeded", "python.exe")
    comfy_main = os.path.join(args.comfy_root, "ComfyUI", "main.py")
    comfy_out_dir = os.path.join(args.comfy_root, "ComfyUI", "output")

    started_proc = None
    boot_log_f = None
    if not is_server_ready(base_url):
        print("[COMFYUI BATCH v2] Starting local ComfyUI server headless...", flush=True)
        boot_log_path = os.path.join(args.comfy_root, "comfyui_boot.log")
        boot_log_f = open(boot_log_path, "w", encoding="utf-8")
        started_proc = subprocess.Popen(
            [comfy_py, "-s", comfy_main, "--listen", COMFY_HOST, "--port", str(COMFY_PORT), "--disable-auto-launch"],
            cwd=args.comfy_root,
            stdout=boot_log_f,
            stderr=subprocess.STDOUT,
        )
        ready = False
        for _ in range(180):
            if is_server_ready(base_url):
                ready = True
                break
            if started_proc.poll() is not None:
                boot_log_f.flush()
                with open(boot_log_path, "r", encoding="utf-8", errors="ignore") as rf:
                    err = rf.read()
                raise RuntimeError(f"ComfyUI exited early:\n{err[-1500:]}")
            time.sleep(1.0)
        if not ready:
            started_proc.terminate()
            raise TimeoutError("ComfyUI server did not become ready in 180s.")
        print("[COMFYUI BATCH v2] ComfyUI server is READY on RTX 4070.", flush=True)

    try:
        for idx, n in enumerate(missing, 1):
            sid = n["scene_id"]
            full_prompt = n["raw_prompt"] + style_suffix
            seed = 40000 + sid * 137

            print(f"  [{idx}/{len(missing)}] S{sid:02d} -> {os.path.basename(n['dst16'])} (seed={seed})...", flush=True)
            wf = build_sdxl_workflow(
                prompt=full_prompt,
                negative=neg_prompt,
                checkpoint=args.checkpoint,
                steps=args.steps,
                cfg=args.cfg,
                seed=seed,
                filename_prefix=f"{prefix}_s{sid:02d}",
            )
            t0 = time.time()
            png_path = queue_and_wait(base_url, wf, comfy_out_dir)
            convert_to_jpg_and_shorts(png_path, n["dst16"], n["dst9"])
            print(f"    [OK] Saved 16:9 & 9:16 in {time.time() - t0:.1f}s", flush=True)
    finally:
        if started_proc is not None:
            print("[COMFYUI BATCH v2] Shutting down headless ComfyUI server...")
            started_proc.terminate()
            try:
                started_proc.wait(timeout=10)
            except Exception:
                started_proc.kill()
        if boot_log_f is not None:
            boot_log_f.close()

    write_render_manifests(ep_dir, normalized)
    print(f"[COMFYUI BATCH v2] [OK] Completed {len(missing)} scene(s) locally on RTX 4070.")


if __name__ == "__main__":
    main()
