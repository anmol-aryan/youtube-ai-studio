# YouTube AI Studio

A Claude Code multi-agent starter project for Hindi/Hinglish AI, technology and future videos.

## 1. Requirements
- macOS, Terminal and a recent Node.js LTS installation.
- Claude Code installed and authenticated with an eligible Claude account.
- Python 3.10+ recommended for the YouTube uploader.
- FFmpeg/ffprobe for local rendering and validation.
- Separate API credentials for any chosen web research, TTS, image or video providers.
- Google Cloud project with YouTube Data API v3 enabled for uploading.

## 2. Open the project
Unzip the project, open Terminal and run:

```bash
cd ~/Downloads/youtube-ai-studio
claude
```

If Claude Code is not installed, follow the current official installation guide:
https://code.claude.com/docs/en/setup

In Claude Code, run `/agents` to inspect the project agents. Ask:
"Read CLAUDE.md and the production pipeline. Audit this project and tell me which integrations are missing. Do not publish or spend money."

## 3. Python environment
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Keep `.env`, `client_secrets.json` and `token.json` private. They are ignored by Git.

## 4. YouTube OAuth setup
1. Open https://console.cloud.google.com/
2. Create/select a Google Cloud project.
3. Enable **YouTube Data API v3**.
4. Configure the OAuth consent screen for your use case and add yourself as a test user if the app is in testing.
5. Create an OAuth client ID of type **Desktop app**.
6. Download the client JSON and save it in this project as `client_secrets.json`.
7. Keep `PUBLISHING_MODE=private` in `.env` for initial testing.
8. Run a dry-run first:

```bash
python scripts/youtube_upload.py --file path/to/video.mp4 --title "Test upload" --dry-run
```

Then test with a real video using `--privacy private`. The first run opens a Google sign-in/consent window. Do not share the downloaded credentials or token.

The upload script is a basic integration, not a complete production scheduler. Add retry reconciliation, thumbnail upload, captions, playlists, scheduling and registry updates before unattended operation.

Official docs:
- https://developers.google.com/youtube/v3
- https://developers.google.com/youtube/v3/guides/uploading_a_video
- https://developers.google.com/youtube/v3/guides/authentication

## 5. First agent test
Start Claude Code in the project folder and ask:

```text
Read CLAUDE.md. Audit the 12 subagents and the pipeline.
Do not create media, call paid APIs, or upload anything.
Tell me the missing integrations and propose the smallest working MVP.
```

Then test research only:

```text
Research 5 strong video ideas about AI agents and robotics for a Hindi-speaking audience.
Use current sources, cite every factual trend claim, and save the brief under output/videos/idea-research/.
Do not generate or publish a video.
```

## 6. Important production reality
Subagents coordinate work, but they do not automatically provide external capabilities. You must connect actual providers for live research, TTS, image/video generation and editing. FFmpeg can assemble media, but it does not invent footage. YouTube API OAuth is required for uploads. Start with private uploads, test thoroughly, and only deliberately enable public publishing.

## 7. Security
- Never commit `.env`, OAuth client JSON or token JSON.
- Use least-privilege OAuth scopes.
- Keep publishing credentials available only to the publishing integration.
- Set spending limits/alerts on paid providers.
- Keep a kill switch: set `PUBLISHING_MODE=private` and revoke OAuth access if needed.
- Review YouTube policies, music/stock licences and AI disclosure obligations applicable to each upload.
