# Project Overview

> Onboarding for new LLMs joining this project. Read this AFTER
> AIMemory/INDEX.md (which tells you what files exist) and BEFORE
> AIMemory/work.log tail (which tells you what's happening right now).

## What is this project?
Two AI tools build one app on a shared GitHub repo. Google AI Studio builds the
frontend (`frontend/`). Antigravity builds the backend (`backend/`) using
addyosmani/agent-skills. `openapi.yaml` is the contract between them. A GitHub
Action runs an AI review on every push and writes findings to `relay/pending.md`.
Nothing is relayed to the other agent until the user confirms.

## Tech stack
- Frontend: (ask the user, not decided yet)
- Backend: (ask the user, not decided yet)
- Contract: OpenAPI (`openapi.yaml`)
- Review: GitHub Actions + Gemini or Claude API (`relay/review.py`)

## Key decisions locked in
(none yet — populated as architectural decisions accumulate)

## Major work completed
(none yet)

## Active concerns
(none yet — what's currently being worked on or blocked)

## Where to look
- Recent activity → AIMemory/work.log
- Topic-based history → AIMemory/INDEX.md (Topic index section)
- Long-term history → AIMemory/cold/digest-*.md

---
Last rebuild: 2026-11-30 by setup-script
Source: bootstrap stub (no cold digests yet)
