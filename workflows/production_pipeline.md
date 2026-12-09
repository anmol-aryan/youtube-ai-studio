# Production Pipeline

## Required project artifacts
- `brief.md`
- `research.md` with source URLs and access dates
- `script_long.md` and/or `script_shorts.md`
- `fact_check.md`
- `storyboard.json`
- `asset_manifest.json` including source, licence/permission and usage notes
- `narration/` audio files or provider-ready narration
- `edit_plan.md`
- `final_long.mp4` and/or `final_short_*.mp4`
- `thumbnail.png` or `thumbnail_prompt.md`
- `metadata.json`
- `qc_report.md`

## Workspace layout
```
output/videos/<video_id>/
  status.json          # Main Brain only: stage, history, blockers
  brief.md
  research.md          # claims C1..Cn with URL and access date
  sources/             # saved excerpts of cited pages
  script_long.md
  script_shorts.md
  fact_check.md
  storyboard.json
  asset_manifest.json  # provider, URL, author, licence, download date per asset
  narration/
  visuals/
  music/
  edit_plan.json
  final_long.mp4
  final_short_<n>.mp4
  shorts_plan.json
  captions.srt
  thumbnail.png
  metadata.json
  qc_report.md         # must end with QC_RESULT: PASS or QC_RESULT: FAIL
  reports/<stage>_<agent>.json
```

`status.json` shape:
```json
{
  "video_id": "20261210-ai-agents-india",
  "stage": "SCRIPT",
  "history": [{"stage": "RESEARCH", "result": "complete", "at": "2026-12-10T10:00:00+05:30", "report": "reports/RESEARCH_trend-researcher.json"}],
  "blockers": [],
  "revision_counts": {"FACT_CHECK": 0, "QC": 0}
}
```

## Stages and exit criteria
1. IDEA: selected topic and audience promise.
2. RESEARCH: multiple credible sources, claim-level traceability, uncertainties documented.
3. SCRIPT: original narration with claim IDs and visual beats.
4. FACT_CHECK: no unresolved critical or central unsupported claims.
5. PRE_PRODUCTION: storyboard, asset manifest, thumbnail and metadata briefs.
6. ASSET_CREATION: actual audio and visuals exist or explicit integration blockers are recorded.
7. EDIT: rendered long-form file exists and passes media probe/decode; Shorts are cut from it and pass the same checks.
8. QC: independent report passes all critical gates.
9. READY_TO_UPLOAD: metadata, thumbnail, captions and rights evidence complete.
10. UPLOAD: use private mode by default; record API video ID.
11. SCHEDULE/PUBLIC: only if configured explicitly and all gates pass.

## Failure handling
- Retry transient provider/API errors with exponential backoff and a maximum retry count.
- Do not retry permanent authentication, quota, policy or validation failures indefinitely.
- Never create duplicate uploads after an uncertain network result; reconcile against the registry and YouTube before retry.
- Preserve logs but redact secrets.
