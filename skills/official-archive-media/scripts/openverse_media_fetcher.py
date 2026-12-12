#!/usr/bin/env python3
r"""
Openverse API (WordPress Foundation) — Zero-Key CC0 / Public Domain Image & Audio Fetcher
Automatically downloads verified copyright-free media and generates Rule 11 attribution JSON.

Usage:
  python openverse_media_fetcher.py --type audio --query "deep space ambient" --limit 3 --out C:\Projects\GolgeStudio_Work\_openverse_test
  python openverse_media_fetcher.py --type images --query "deep space nebula" --limit 3 --out C:\Projects\GolgeStudio_Work\_openverse_test
"""

import argparse
import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

BASE_URL = "https://api.openverse.org/v1"
HEADERS = {"User-Agent": "GolgeSiber-Studio/1.0 (https://golgesiber.com; documentary media tool)"}


def safe_slug(text: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_-]+", "_", text).strip("_")[:48] or "media"


def search_openverse(media_type: str, query: str, licenses: str, limit: int) -> list[dict]:
    endpoint = "audio" if media_type == "audio" else "images"
    params = {
        "q": query,
        "license": licenses,
        "page_size": str(max(limit * 2, 10)),
    }
    url = f"{BASE_URL}/{endpoint}/?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data.get("results", [])


def main() -> None:
    parser = argparse.ArgumentParser(description="Openverse CC0/PDM Media & SFX Fetcher")
    parser.add_argument("--type", choices=["images", "audio"], default="images")
    parser.add_argument("--query", required=True)
    parser.add_argument("--license", default="cc0,pdm", help="Comma-separated licenses (default: cc0,pdm)")
    parser.add_argument("--limit", type=int, default=3)
    parser.add_argument("--out", default=None, help="Optional output folder to download files")
    args = parser.parse_args()

    results = search_openverse(args.type, args.query, args.license, args.limit)
    print(f"[OPENVERSE] Found {len(results)} {args.type} results for '{args.query}' (license={args.license})")

    picked = []
    out_dir = Path(args.out) if args.out else None
    if out_dir:
        out_dir.mkdir(parents=True, exist_ok=True)

    for idx, item in enumerate(results):
        if len(picked) >= args.limit:
            break
        dl_url = item.get("url")
        if not dl_url:
            continue
        entry = {
            "id": item.get("id"),
            "title": item.get("title") or args.query,
            "creator": item.get("creator") or "Unknown",
            "source": item.get("source") or "openverse",
            "license": f"{item.get('license', '').upper()} {item.get('license_version', '')}".strip(),
            "attribution": item.get("attribution") or f"{item.get('title')} by {item.get('creator')} ({item.get('license')})",
            "url": dl_url,
            "foreign_landing_url": item.get("foreign_landing_url"),
        }

        if out_dir:
            ext = Path(urllib.parse.urlparse(dl_url).path).suffix.lower()
            if ext not in (".jpg", ".jpeg", ".png", ".webp", ".mp3", ".wav", ".ogg", ".flac"):
                ext = ".mp3" if args.type == "audio" else ".jpg"
            fname = f"{idx+1:02d}_{safe_slug(entry['title'])}{ext}"
            try:
                raw = urllib.request.urlopen(urllib.request.Request(dl_url, headers=HEADERS), timeout=25).read()
                if len(raw) < 4096:
                    continue
                (out_dir / fname).write_bytes(raw)
                entry["local_file"] = fname
                entry["size_kb"] = len(raw) // 1024
                print(f"  [SAVED] {fname} ({entry['size_kb']} KB) | {entry['license']} | {entry['source']}")
            except Exception as exc:
                print(f"  [SKIP] {dl_url[:60]} -> {exc}")
                continue
        else:
            print(f"  [{len(picked)+1}] {entry['title'][:55]} | {entry['license']} | {entry['source']} | {dl_url[:65]}")

        picked.append(entry)

    if out_dir and picked:
        lic_path = out_dir / "OPENVERSE_SOURCES_LICENSE.json"
        lic_path.write_text(json.dumps(picked, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[OK] Saved {len(picked)} files + attribution JSON -> {lic_path}")


if __name__ == "__main__":
    main()
