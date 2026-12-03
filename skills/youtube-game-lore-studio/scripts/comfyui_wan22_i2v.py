#!/usr/bin/env python3
"""
comfyui_wan22_i2v.py - Gece Lore Local RTX 4070 Wan 2.2 5B Image-to-Video Engine
Takes a reference first-frame image + cinematic prompt, runs native ComfyUI v0.46
Wan 2.2 5B TI2V (720p native, 12 GB VRAM), and encodes a pristine 1080p H.264 NVENC MP4.
Zero API credits, zero watermarks, 100% local NVIDIA RTX GPU.
"""

import os
import sys
import json
import time
import shutil
import argparse
import subprocess
import urllib.request

DEFAULT_COMFY_ROOT = r"C:\Projects\ComfyUI_Setup\ComfyUI_windows_portable"
COMFY_HOST = "127.0.0.1"
COMFY_PORT = 8188

DEFAULT_NEGATIVE = (
    "blurry, distorted face, morphing hands, warped fingers, text, watermark, logo, "
    "low quality, oversaturated, jitter, flicker, static freeze, cartoon, anime"
)


def is_server_ready(base_url: str) -> bool:
    try:
        with urllib.request.urlopen(f"{base_url}/system_stats", timeout=2) as r:
            return r.status == 200
    except Exception:
        return False


def build_wan22_i2v_workflow(
    image_filename: str,
    prompt: str,
    negative: str,
    width: int = 1280,
    height: int = 704,
    length: int = 121,
    steps: int = 20,
    cfg: float = 5.0,
    seed: int = 42001,
    prefix: str = "wan22_i2v_frame",
):
    return {
        "1": {
            "class_type": "UNETLoader",
            "inputs": {
                "unet_name": "wan2.2_ti2v_5B_fp16.safetensors",
                "weight_dtype": "default",
            },
        },
        "2": {
            "class_type": "CLIPLoader",
            "inputs": {
                "clip_name": "umt5_xxl_fp8_e4m3fn_scaled.safetensors",
                "type": "wan",
            },
        },
        "3": {
            "class_type": "VAELoader",
            "inputs": {"vae_name": "wan2.2_vae.safetensors"},
        },
        "4": {
            "class_type": "LoadImage",
            "inputs": {"image": image_filename},
        },
        "5": {
            "class_type": "CLIPTextEncode",
            "inputs": {"text": prompt, "clip": ["2", 0]},
        },
        "6": {
            "class_type": "CLIPTextEncode",
            "inputs": {"text": negative, "clip": ["2", 0]},
        },
        "7": {
            "class_type": "Wan22ImageToVideoLatent",
            "inputs": {
                "vae": ["3", 0],
                "width": width,
                "height": height,
                "length": length,
                "batch_size": 1,
                "start_image": ["4", 0],
            },
        },
        "8": {
            "class_type": "ModelSamplingSD3",
            "inputs": {"model": ["1", 0], "shift": 8.0},
        },
        "9": {
            "class_type": "KSampler",
            "inputs": {
                "seed": seed,
                "steps": steps,
                "cfg": cfg,
                "sampler_name": "uni_pc",
                "scheduler": "simple",
                "denoise": 1.0,
                "model": ["8", 0],
                "positive": ["5", 0],
                "negative": ["6", 0],
                "latent_image": ["7", 0],
            },
        },
        "10": {
            "class_type": "VAEDecode",
            "inputs": {"samples": ["9", 0], "vae": ["3", 0]},
        },
        "11": {
            "class_type": "SaveImage",
            "inputs": {"filename_prefix": prefix, "images": ["10", 0]},
        },
    }


def main():
    parser = argparse.ArgumentParser(description="Local RTX 4070 Wan 2.2 5B Image-to-Video")
    parser.add_argument("--image", required=True, help="First-frame image path")
    parser.add_argument("--prompt", required=True, help="Cinematic video motion prompt")
    parser.add_argument("--output", required=True, help="Output MP4 path")
    parser.add_argument("--width", type=int, default=1280)
    parser.add_argument("--height", type=int, default=704)
    parser.add_argument("--length", type=int, default=121, help="Frame count (4k+1, e.g. 121 = 5s @ 24fps)")
    parser.add_argument("--fps", type=int, default=24)
    parser.add_argument("--steps", type=int, default=20)
    parser.add_argument("--cfg", type=float, default=5.0)
    parser.add_argument("--seed", type=int, default=42001)
    parser.add_argument("--comfy-root", default=DEFAULT_COMFY_ROOT)
    args = parser.parse_args()

    if not os.path.exists(args.image):
        raise FileNotFoundError(f"First-frame image not found: {args.image}")

    comfy_input = os.path.join(args.comfy_root, "ComfyUI", "input")
    comfy_output = os.path.join(args.comfy_root, "ComfyUI", "output")
    os.makedirs(comfy_input, exist_ok=True)

    # Copy start image into ComfyUI/input
    img_name = f"wan22_start_{int(time.time())}.jpg"
    shutil.copy2(args.image, os.path.join(comfy_input, img_name))

    base_url = f"http://{COMFY_HOST}:{COMFY_PORT}"
    comfy_py = os.path.join(args.comfy_root, "python_embeded", "python.exe")
    comfy_main = os.path.join(args.comfy_root, "ComfyUI", "main.py")

    started_proc = None
    boot_log_f = None
    if not is_server_ready(base_url):
        print("[WAN 2.2 I2V] Starting local ComfyUI server headless...", flush=True)
        boot_log_path = os.path.join(args.comfy_root, "comfyui_wan22_boot.log")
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
            raise TimeoutError("ComfyUI server did not become ready in 180s")
        print("[WAN 2.2 I2V] ComfyUI READY on RTX 4070.", flush=True)

    try:
        prefix = f"wan22_run_{int(time.time())}"
        wf = build_wan22_i2v_workflow(
            image_filename=img_name,
            prompt=args.prompt,
            negative=DEFAULT_NEGATIVE,
            width=args.width,
            height=args.height,
            length=args.length,
            steps=args.steps,
            cfg=args.cfg,
            seed=args.seed,
            prefix=prefix,
        )
        payload = json.dumps({"prompt": wf}).encode("utf-8")
        req = urllib.request.Request(
            f"{base_url}/prompt",
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            prompt_id = json.loads(resp.read().decode("utf-8"))["prompt_id"]
        print(f"[WAN 2.2 I2V] Queued prompt {prompt_id} ({args.width}x{args.height}, {args.length} frames, {args.steps} steps)...", flush=True)

        t0 = time.time()
        frame_files = []
        while time.time() - t0 < 1200:
            time.sleep(3.0)
            try:
                with urllib.request.urlopen(f"{base_url}/history/{prompt_id}", timeout=15) as resp:
                    hist = json.loads(resp.read().decode("utf-8"))
            except Exception:
                continue

            if prompt_id in hist:
                status_info = hist[prompt_id].get("status", {})
                if status_info.get("status_str") == "error":
                    messages = status_info.get("messages", [])
                    raise RuntimeError(f"ComfyUI prompt execution failed: {messages}")

                outputs = hist[prompt_id].get("outputs", {})
                for node_out in outputs.values():
                    for im in node_out.get("images", []):
                        sub = im.get("subfolder", "")
                        frame_files.append(os.path.join(comfy_output, sub, im["filename"]))
                if frame_files:
                    break

        if not frame_files:
            raise RuntimeError(f"Wan 2.2 I2V finished without frames (elapsed {time.time() - t0:.1f}s)")

        print(f"[WAN 2.2 I2V] Generated {len(frame_files)} frames in {time.time() - t0:.1f}s. Encoding 1080p MP4...", flush=True)
        temp_list = os.path.join(comfy_output, f"{prefix}_frames.txt")
        with open(temp_list, "w", encoding="utf-8") as lf:
            for ff in frame_files:
                lf.write(f"file '{ff.replace(chr(92), '/')}'\n")
                lf.write(f"duration {1.0 / args.fps:.6f}\n")
            if frame_files:
                lf.write(f"file '{frame_files[-1].replace(chr(92), '/')}'\n")

        os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
        subprocess.run(
            [
                "ffmpeg", "-y",
                "-f", "concat", "-safe", "0", "-i", temp_list,
                "-vf", "scale=1920:1080:flags=lanczos,format=yuv420p",
                "-r", str(args.fps),
                "-c:v", "h264_nvenc", "-preset", "p6", "-b:v", "12M",
                "-movflags", "+faststart",
                args.output,
            ],
            check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        )
        print(f"[WAN 2.2 I2V] [OK] Saved 1080p video: {args.output} ({os.path.getsize(args.output)/(1024*1024):.1f} MB)", flush=True)
    finally:
        if started_proc is not None:
            started_proc.terminate()
            try:
                started_proc.wait(timeout=10)
            except Exception:
                started_proc.kill()
        if boot_log_f is not None:
            boot_log_f.close()


if __name__ == "__main__":
    main()
