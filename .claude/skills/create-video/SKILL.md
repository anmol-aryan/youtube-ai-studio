---
name: create-video
description: Run the YouTube AI Studio production workflow for a new long-form video, Shorts package, or both.
---

# Create Video Workflow

When the user asks to create a video:
1. Ask for a topic only if none is supplied. Otherwise use the supplied topic.
2. Read channel config and pipeline workflow.
3. Create a unique workspace and registry entry.
4. Delegate trend research and topic framing; use parallel research tasks for independent subtopics.
5. Produce a sourced research brief, then script.
6. Fact-check the script. Iterate until passed or blocked.
7. Create storyboard, narration, thumbnail concepts and metadata.
8. Generate media only with configured providers and licensed/original assets.
9. Render with configured editing tools and verify the actual media.
10. Run independent QC. Fix failures and rerun QC.
11. Upload only through publishing-manager, obeying PUBLISHING_MODE.
12. Update registry and return a concise production report with artifact paths, sources, upload state and blockers.

Never claim a missing integration or artifact exists. If a provider is not configured, complete all provider-independent work and produce a clear handoff package.
