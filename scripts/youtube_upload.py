"""Upload a QC-approved video to YouTube. Defaults to PRIVATE.

This is a starter integration. Run from project root after OAuth setup:
    python scripts/youtube_upload.py --file output/videos/ID/final_long.mp4 \
      --title "..." --description "..." --privacy private

Do not change privacy to public until you've tested private uploads and reviewed
the channel's automated publishing policy.
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

from dotenv import load_dotenv
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from googleapiclient.errors import HttpError

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")
SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]


def youtube_service():
    client_file = Path(os.getenv("YOUTUBE_CLIENT_SECRETS_FILE", "client_secrets.json"))
    token_file = Path(os.getenv("YOUTUBE_TOKEN_FILE", "token.json"))
    if not client_file.is_absolute():
        client_file = ROOT / client_file
    if not token_file.is_absolute():
        token_file = ROOT / token_file

    if not client_file.exists():
        raise FileNotFoundError(
            f"Missing OAuth client file: {client_file}. Follow README OAuth setup."
        )

    creds = None
    if token_file.exists():
        creds = Credentials.from_authorized_user_file(str(token_file), SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(str(client_file), SCOPES)
            creds = flow.run_local_server(port=0)
        token_file.write_text(creds.to_json())
        try:
            token_file.chmod(0o600)
        except OSError:
            pass

    return build("youtube", "v3", credentials=creds)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True)
    parser.add_argument("--title", required=True)
    parser.add_argument("--description", default="")
    parser.add_argument("--tags", default="", help="Comma-separated")
    parser.add_argument("--category-id", default="28", help="28 = Science & Technology")
    parser.add_argument("--privacy", choices=["private", "unlisted", "public"], default=None)
    parser.add_argument("--made-for-kids", choices=["true", "false"], default="false")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    video_path = Path(args.file)
    if not video_path.is_absolute():
        video_path = ROOT / video_path
    if not video_path.is_file():
        parser.error(f"Video file not found: {video_path}")

    configured_mode = os.getenv("PUBLISHING_MODE", "private").lower()
    if configured_mode not in {"private", "unlisted", "public"}:
        parser.error("PUBLISHING_MODE must be private, unlisted or public.")
    requested_mode = args.privacy or configured_mode

    # Never let a command-line flag silently override the configured policy.
    if configured_mode == "private" and requested_mode != "private":
        parser.error("Blocked: .env PUBLISHING_MODE=private. Change it deliberately after testing.")
    if configured_mode != "public" and requested_mode == "public":
        parser.error("Blocked: public publishing is not enabled in .env.")

    if args.dry_run:
        print(json.dumps({
            "dry_run": True, "file": str(video_path), "title": args.title,
            "privacy": requested_mode, "size_bytes": video_path.stat().st_size
        }, indent=2))
        return

    youtube = youtube_service()
    body = {
        "snippet": {
            "title": args.title[:100],
            "description": args.description[:5000],
            "tags": [t.strip() for t in args.tags.split(",") if t.strip()][:500],
            "categoryId": args.category_id
        },
        "status": {
            "privacyStatus": requested_mode,
            "selfDeclaredMadeForKids": args.made_for_kids == "true"
        }
    }
    media = MediaFileUpload(str(video_path), chunksize=-1, resumable=True)
    request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)

    response = None
    while response is None:
        try:
            _, response = request.next_chunk()
        except HttpError as exc:
            if exc.resp.status in (500, 502, 503, 504):
                time.sleep(2)
                continue
            raise

    print(json.dumps({
        "status": "uploaded",
        "video_id": response.get("id"),
        "url": f"https://www.youtube.com/watch?v={response.get('id')}",
        "privacy": response.get("status", {}).get("privacyStatus")
    }, indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"UPLOAD FAILED: {type(exc).__name__}: {exc}", file=sys.stderr)
        sys.exit(1)
