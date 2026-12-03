#!/usr/bin/env python3
"""
yt_analytics_engine.py - Gece Lore YouTube Data & Studio Analytics Engine (v2)
Supports:
1. Automatic .env loading (zero third-party dependencies; keeps secrets outside Nextcloud).
2. Automatic channel video discovery via uploadsPlaylist (playlistItems).
3. Public & Competitor Metrics via YouTube Data API v3 (API Key).
4. Deep Studio Analytics via YouTube Analytics API v2 (OAuth 2.0 + token.json auto-refresh).
5. Markdown Audit Report generation (Retention, CTR diagnostics, Traffic Sources, Recommendations).
"""

import os
import sys
import json
import secrets
import argparse
import webbrowser
import urllib.request
import urllib.parse
from http.server import HTTPServer, BaseHTTPRequestHandler
from datetime import datetime, timedelta

YOUTUBE_DATA_BASE = "https://www.googleapis.com/youtube/v3"
YOUTUBE_ANALYTICS_BASE = "https://youtubeanalytics.googleapis.com/v2/reports"
OAUTH_TOKEN_URL = "https://oauth2.googleapis.com/token"
STUDIO_SCOPES = [
    "https://www.googleapis.com/auth/yt-analytics.readonly",
    "https://www.googleapis.com/auth/youtube.readonly",
]

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(SCRIPT_DIR)
FALLBACK_SECRET_DIR = r"C:\Projects\enterprise-agent-skills\skills\youtube-analytics-auditor"


def load_local_env():
    """Load KEY=VALUE pairs from local .env without overwriting existing OS env vars."""
    candidates = [
        os.path.join(SKILL_DIR, ".env"),
        os.path.join(FALLBACK_SECRET_DIR, ".env"),
    ]
    for env_path in candidates:
        if os.path.isfile(env_path):
            with open(env_path, "r", encoding="utf-8") as f:
                for raw_line in f:
                    line = raw_line.strip()
                    if not line or line.startswith("#") or "=" not in line:
                        continue
                    key, val = line.split("=", 1)
                    key = key.strip()
                    val = val.strip().strip('"').strip("'")
                    if key and key not in os.environ:
                        os.environ[key] = val
            return env_path
    return None


def find_secret_file(filename: str):
    for directory in (SKILL_DIR, FALLBACK_SECRET_DIR):
        candidate = os.path.join(directory, filename)
        if os.path.isfile(candidate):
            return candidate
    return None


def http_get(url: str, headers: dict = None) -> dict:
    req_headers = {"User-Agent": "GeceLore-Auditor/2.0"}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, headers=req_headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def http_post_form(url: str, payload: dict) -> dict:
    encoded = urllib.parse.urlencode(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=encoded,
        headers={"Content-Type": "application/x-www-form-urlencoded", "User-Agent": "GeceLore-Auditor/2.0"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


CHANNEL_PROFILES = {
    "gecelore": {
        "channel_id": "UCsVpVL6p9XXWt47pCGQ6uag",
        "token_file": "token.json",
    },
    "golgesiber": {
        "channel_id": "UCxafl-LTCU4HzfwrmUkyOfQ",
        "token_file": "token_golgesiber.json",
    },
}


def resolve_oauth_access_token(explicit_token: str = None, token_filename: str = "token.json") -> str:
    """Resolve an OAuth2 access token from CLI/env, profile token file (auto-refreshing), or client_secret.json."""
    if explicit_token:
        return explicit_token

    token_path = find_secret_file(token_filename)
    client_secret_path = find_secret_file("client_secret.json")

    if token_path:
        with open(token_path, "r", encoding="utf-8") as f:
            tok = json.load(f)
        refresh_token = tok.get("refresh_token")
        client_id = tok.get("client_id")
        client_secret = tok.get("client_secret")

        if (not client_id or not client_secret) and client_secret_path:
            with open(client_secret_path, "r", encoding="utf-8") as f:
                cs = json.load(f)
            block = cs.get("installed") or cs.get("web") or {}
            client_id = client_id or block.get("client_id")
            client_secret = client_secret or block.get("client_secret")

        if refresh_token and client_id and client_secret:
            try:
                refreshed = http_post_form(
                    OAUTH_TOKEN_URL,
                    {
                        "client_id": client_id,
                        "client_secret": client_secret,
                        "refresh_token": refresh_token,
                        "grant_type": "refresh_token",
                    },
                )
                new_access = refreshed.get("access_token")
                if new_access:
                    tok["token"] = new_access
                    tok["access_token"] = new_access
                    with open(token_path, "w", encoding="utf-8") as f:
                        json.dump(tok, f, indent=2)
                    return new_access
            except Exception as e:
                print(f"[YT-ANALYTICS] Token refresh warning: {e}", file=sys.stderr)

        return tok.get("token") or tok.get("access_token")

    if client_secret_path:
        with open(client_secret_path, "r", encoding="utf-8") as f:
            cs = json.load(f)
        block = cs.get("installed") or cs.get("web") or {}
        client_id = block.get("client_id")
        client_secret = block.get("client_secret")
        if not client_id or not client_secret:
            print("[YT-ANALYTICS] Invalid client_secret.json format.", file=sys.stderr)
            return None

        state_token = secrets.token_urlsafe(16)
        auth_result = {"code": None, "error": None}

        class OAuthCallbackHandler(BaseHTTPRequestHandler):
            def do_GET(self):
                parsed = urllib.parse.urlparse(self.path)
                params = urllib.parse.parse_qs(parsed.query)
                if params.get("state", [None])[0] != state_token:
                    auth_result["error"] = "state_mismatch"
                elif "error" in params:
                    auth_result["error"] = params["error"][0]
                elif "code" in params:
                    auth_result["code"] = params["code"][0]

                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.end_headers()
                if auth_result["code"]:
                    body = "<h2>Gece Lore YouTube Studio OAuth onaylandi.</h2><p>Bu sekmeyi kapatip Antigravity'ye donebilirsiniz.</p>"
                else:
                    body = f"<h2>OAuth Hatasi: {auth_result['error']}</h2><p>Konsolu kontrol edin.</p>"
                self.wfile.write(body.encode("utf-8"))

            def log_message(self, format, *args):
                pass

        server = HTTPServer(("127.0.0.1", 0), OAuthCallbackHandler)
        port = server.server_address[1]
        redirect_uri = f"http://127.0.0.1:{port}"
        auth_params = urllib.parse.urlencode({
            "client_id": client_id,
            "redirect_uri": redirect_uri,
            "response_type": "code",
            "scope": " ".join(STUDIO_SCOPES),
            "access_type": "offline",
            "prompt": "consent",
            "state": state_token,
        })
        auth_url = f"https://accounts.google.com/o/oauth2/v2/auth?{auth_params}"
        print(f"[YT-ANALYTICS] Opening browser for one-time YouTube Studio OAuth consent...", flush=True)
        print(f"[YT-ANALYTICS] Auth URL: {auth_url}", flush=True)
        webbrowser.open(auth_url)

        server.timeout = 180
        server.handle_request()
        server.server_close()

        if not auth_result["code"]:
            print(f"[YT-ANALYTICS] OAuth authorization failed or timed out: {auth_result['error']}", file=sys.stderr)
            return None

        token_resp = http_post_form(
            OAUTH_TOKEN_URL,
            {
                "code": auth_result["code"],
                "client_id": client_id,
                "client_secret": client_secret,
                "redirect_uri": redirect_uri,
                "grant_type": "authorization_code",
            },
        )
        access_token = token_resp.get("access_token")
        if not access_token:
            print("[YT-ANALYTICS] Failed to obtain access_token from Google.", file=sys.stderr)
            return None

        token_payload = {
            "token": access_token,
            "refresh_token": token_resp.get("refresh_token"),
            "token_uri": OAUTH_TOKEN_URL,
            "client_id": client_id,
            "client_secret": client_secret,
            "scopes": STUDIO_SCOPES,
        }
        out_token = os.path.join(os.path.dirname(client_secret_path), token_filename)
        with open(out_token, "w", encoding="utf-8") as f:
            json.dump(token_payload, f, indent=2)
        print(f"[YT-ANALYTICS] OAuth token saved cleanly ({token_filename}).", flush=True)
        return access_token

    return None


def fetch_channel_public_data(channel_id: str, api_key: str) -> dict:
    url = f"{YOUTUBE_DATA_BASE}/channels?part=snippet,statistics,contentDetails&id={channel_id}&key={api_key}"
    data = http_get(url)
    items = data.get("items", [])
    if not items:
        return {}
    item = items[0]
    return {
        "title": item["snippet"].get("title"),
        "description": item["snippet"].get("description"),
        "customUrl": item["snippet"].get("customUrl"),
        "publishedAt": item["snippet"].get("publishedAt"),
        "subscribers": item["statistics"].get("subscriberCount", "0"),
        "views": item["statistics"].get("viewCount", "0"),
        "videoCount": item["statistics"].get("videoCount", "0"),
        "uploadsPlaylist": item["contentDetails"]["relatedPlaylists"].get("uploads"),
    }


def fetch_recent_upload_ids(uploads_playlist_id: str, api_key: str, max_results: int = 20) -> list:
    if not uploads_playlist_id:
        return []
    url = (
        f"{YOUTUBE_DATA_BASE}/playlistItems?part=contentDetails"
        f"&playlistId={uploads_playlist_id}&maxResults={max_results}&key={api_key}"
    )
    data = http_get(url)
    return [
        item["contentDetails"]["videoId"]
        for item in data.get("items", [])
        if "contentDetails" in item and "videoId" in item["contentDetails"]
    ]


def fetch_video_public_data(video_ids: list, api_key: str) -> list:
    if not video_ids:
        return []
    ids_str = ",".join(video_ids[:50])
    url = f"{YOUTUBE_DATA_BASE}/videos?part=snippet,statistics,contentDetails&id={ids_str}&key={api_key}"
    data = http_get(url)
    results = []
    for item in data.get("items", []):
        results.append({
            "id": item["id"],
            "title": item["snippet"].get("title", ""),
            "publishedAt": item["snippet"].get("publishedAt", "")[:10],
            "tags": item["snippet"].get("tags", []),
            "views": int(item["statistics"].get("viewCount", 0)),
            "likes": int(item["statistics"].get("likeCount", 0)),
            "comments": int(item["statistics"].get("commentCount", 0)),
            "duration": item["contentDetails"].get("duration", ""),
        })
    return results


def fetch_studio_analytics(access_token: str, start_date: str, end_date: str) -> dict:
    metrics = (
        "views,estimatedMinutesWatched,averageViewDuration,"
        "averageViewPercentage,subscribersGained,subscribersLost,likes,comments"
    )
    url = (
        f"{YOUTUBE_ANALYTICS_BASE}?ids=channel==MINE"
        f"&startDate={start_date}&endDate={end_date}"
        f"&metrics={metrics}"
    )
    return http_get(url, {"Authorization": f"Bearer {access_token}"})


def fetch_traffic_sources(access_token: str, start_date: str, end_date: str) -> dict:
    url = (
        f"{YOUTUBE_ANALYTICS_BASE}?ids=channel==MINE"
        f"&startDate={start_date}&endDate={end_date}"
        f"&metrics=views,estimatedMinutesWatched"
        f"&dimensions=insightTrafficSourceType"
        f"&sort=-views"
    )
    return http_get(url, {"Authorization": f"Bearer {access_token}"})


def generate_markdown_report(channel_data: dict, videos_data: list, studio_data: dict = None, traffic_data: dict = None) -> str:
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    ch_name = channel_data.get("title") or "Gece Lore"
    lines = [
        f"# {ch_name} YouTube Performans & İstatistik Denetim Raporu",
        f"*Oluşturulma Tarihi: {now_str}*",
        "",
        "---",
        "",
        "## 1. Kanal Genel Özeti",
    ]

    if channel_data:
        lines.extend([
            f"- **Kanal:** {channel_data.get('title')} ({channel_data.get('customUrl', '@gecelore')})",
            f"- **Abone Sayısı:** {int(channel_data.get('subscribers', 0)):,}",
            f"- **Toplam İzlenme:** {int(channel_data.get('views', 0)):,}",
            f"- **Yayınlanan Video Sayısı:** {channel_data.get('videoCount')}",
            "",
        ])
    else:
        lines.append("- *Kanal verisi API anahtarı veya yetkilendirme bekleniyor.*")

    lines.extend([
        "## 2. Son Videolar ve Shorts Performansı",
        "| Tarih | Başlık | Karakter | İzlenme | Beğeni | Yorum | Etiket |",
        "|---|---|---:|---:|---:|---:|---:|",
    ])

    if videos_data:
        for v in videos_data:
            title_full = v["title"]
            title_short = title_full[:52] + ("..." if len(title_full) > 52 else "")
            len_flag = f"{len(title_full)} (!)" if len(title_full) > 60 else str(len(title_full))
            lines.append(
                f"| {v['publishedAt']} | {title_short} | {len_flag} | {v['views']:,} | {v['likes']:,} | {v['comments']:,} | {len(v['tags'])} |"
            )
    else:
        lines.append("| - | Henüz video verisi çekilmedi | - | - | - | - | - |")

    lines.append("")

    if studio_data and "rows" in studio_data:
        headers = [h["name"] for h in studio_data.get("columnHeaders", [])]
        lines.extend([
            "## 3. YouTube Studio Derin Analitik (OAuth 2.0 Kitle Metrikleri)",
            "| Metrik | Değer | Algoritma Değerlendirmesi |",
            "|---|---|---|",
        ])
        for row in studio_data["rows"]:
            for name, val in zip(headers, row):
                status = "Optimum"
                if name == "averageViewPercentage":
                    status = "Yüksek Tutma (>=50%)" if val >= 50 else "Geliştirilmeli (<50%)"
                    val = f"%{val:.1f}"
                elif name == "averageViewDuration":
                    m, s = divmod(int(val), 60)
                    val = f"{m} dk {s} sn"
                lines.append(f"| {name} | {val} | {status} |")
        lines.append("")

    if traffic_data and "rows" in traffic_data:
        lines.extend([
            "## 4. Trafik Kaynakları Dağılımı",
            "| Trafik Kaynağı | İzlenme | İzlenme Süresi (Dk) |",
            "|---|---:|---:|",
        ])
        for row in traffic_data["rows"]:
            lines.append(f"| {row[0]} | {int(row[1]):,} | {int(row[2]):,} |")
        lines.append("")

    lines.extend([
        "## 5. Algoritma Optimizasyon Tavsiyeleri",
        "1. **Başlık Uzunluğu & Türkçe Karakter (0-1K Evresi):** Başlıkları <= 60 karakterde tutun, Türkçe karakterleri eksiksiz kullanın ve %80 arama (Search) odaklı kurgulayın.",
        "2. **İlk 3 Saniye Shorts Kancası:** Gömülü altyazı + ilk kare gerilimiyle `Viewed vs Swiped Away` oranını %70 üzerinde tutun.",
        "3. **İlişkili Video Döngüsü:** Pzt/Çar/Cmt 20:30 Shorts videolarını Cuma 23:00'te yayınlanan 15–20 dakikalık ana bölüme İlişkili Video olarak bağlayın.",
        "",
        "---",
        "*Gece Lore Analytics Engine v2.0*",
    ])
    return "\n".join(lines)


def main():
    loaded_env = load_local_env()

    parser = argparse.ArgumentParser(description="Gece Lore / GolgeSiber YouTube Analytics Engine v2.1")
    parser.add_argument("--profile", choices=list(CHANNEL_PROFILES.keys()), default="gecelore", help="Channel profile (gecelore or golgesiber)")
    parser.add_argument("--mode", choices=["public", "studio"], default="public", help="Audit mode")
    parser.add_argument("--api-key", default=os.getenv("YOUTUBE_API_KEY"), help="Google Cloud API Key")
    parser.add_argument("--channel-id", default=None, help="Channel ID override (defaults to selected profile)")
    parser.add_argument("--video-ids", nargs="*", default=None, help="Optional explicit video IDs (auto-discovers all channel uploads if omitted)")
    parser.add_argument("--max-videos", type=int, default=20, help="Max recent uploads to fetch automatically")
    parser.add_argument("--access-token", default=os.getenv("YOUTUBE_ACCESS_TOKEN"), help="OAuth2 Access Token")
    parser.add_argument("--report-out", default="YOUTUBE_PERFORMANS_RAPORU.md", help="Output Markdown report path")
    args = parser.parse_args()

    prof = CHANNEL_PROFILES[args.profile]
    if not args.channel_id:
        args.channel_id = prof["channel_id"]
    token_filename = prof["token_file"]

    if loaded_env:
        print(f"[YT-ANALYTICS] Loaded environment config from .env", flush=True)

    channel_data = {}
    videos_data = []
    studio_data = None
    traffic_data = None

    if args.api_key:
        print(f"[YT-ANALYTICS] Querying public channel data for {args.channel_id}...", flush=True)
        channel_data = fetch_channel_public_data(args.channel_id, args.api_key)
        target_video_ids = args.video_ids
        if not target_video_ids and channel_data.get("uploadsPlaylist"):
            target_video_ids = fetch_recent_upload_ids(
                channel_data["uploadsPlaylist"], args.api_key, max_results=args.max_videos
            )
        if target_video_ids:
            print(f"[YT-ANALYTICS] Querying public video data for {len(target_video_ids)} videos...", flush=True)
            videos_data = fetch_video_public_data(target_video_ids, args.api_key)
    else:
        print("[YT-ANALYTICS] API Key not provided. Generating template audit framework...", flush=True)

    if args.mode == "studio":
        token = resolve_oauth_access_token(args.access_token, token_filename=token_filename)
        if token:
            end_date = datetime.now().strftime("%Y-%m-%d")
            start_date = (datetime.now() - timedelta(days=28)).strftime("%Y-%m-%d")
            print(f"[YT-ANALYTICS] Fetching Studio Analytics ({start_date} to {end_date})...", flush=True)
            try:
                studio_data = fetch_studio_analytics(token, start_date, end_date)
                traffic_data = fetch_traffic_sources(token, start_date, end_date)
            except Exception as e:
                print(f"[YT-ANALYTICS] Studio API error: {e}", file=sys.stderr)
        else:
            print("[YT-ANALYTICS] Studio OAuth not configured (missing client_secret.json / token.json).", flush=True)

    report_content = generate_markdown_report(channel_data, videos_data, studio_data, traffic_data)
    out_dir = os.path.dirname(os.path.abspath(args.report_out))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(args.report_out, "w", encoding="utf-8") as f:
        f.write(report_content)

    print(f"[YT-ANALYTICS] [OK] Saved audit report: {args.report_out}", flush=True)


if __name__ == "__main__":
    main()
