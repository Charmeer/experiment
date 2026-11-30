# Project Overview

> Onboarding for new LLMs joining this project. Read this AFTER
> AIMemory/INDEX.md (which tells you what files exist) and BEFORE
> AIMemory/work.log tail (which tells you what's happening right now).

## What is this project?
**TravelMind** is an AI-powered travel assistant that plans trips using specialized
agents (weather, budget, cuisine, culture, driving, disruption, and language).
Two AI tools collaborate on this shared GitHub repo:
- Google AI Studio builds the frontend (`artifacts/travelmind/`, `artifacts/travelmind-mobile/`).
- Antigravity builds the backend (`backend/` and `artifacts/api-server/`) using `addyosmani/agent-skills`.
- `openapi.yaml` is the shared contract between them. A GitHub Action (`.github/workflows/cross-check.yml`)
  runs an AI review (`relay/review.py`) on every push to `main` and writes findings to `relay/pending.md`.
  Nothing is relayed to the other agent until the user confirms.

## Tech stack
- Web Frontend: React + Vite + TypeScript (`artifacts/travelmind/`)
- Mobile Frontend: React Native + Expo (`artifacts/travelmind-mobile/`)
- API Gateway / Auth: Node.js + Express + TypeScript (`artifacts/api-server/`, mounts `/api/*` and proxies `/api/session/*` to FastAPI)
- AI Backend: Python + FastAPI + SQLite (`backend/`, specialized agents in `backend/agents/`, orchestration in `backend/orchestration/`)
- Shared Packages: `lib/api-spec`, `lib/api-client-react`, `lib/api-zod`, `lib/db`
- Contract: OpenAPI 3.0.3 (`openapi.yaml`)
- Review: GitHub Actions + Gemini or Claude API (`relay/review.py`)

## Key decisions locked in
- `artifacts/api-server/` serves the public `/api/*` layer (`/api/healthz`, `/api/auth/*`) and proxies `/api/session/*` to the Python FastAPI backend (`backend/main.py`).
- Root `openapi.yaml` is the single cross-relay contract checked by `relay/review.py`.

## Major work completed
- TravelMind web app, mobile app, Node/Express API server, and Python FastAPI multi-agent backend implemented.
- Two-Agent Build Kit (`AGENTS.md`, `AIMemory/`, `relay/`, `.github/workflows/cross-check.yml`, `openapi.yaml`) integrated for this existing monorepo.

## Active concerns
- Keep `openapi.yaml` in sync when adding or modifying endpoints in `backend/main.py` or `artifacts/api-server/src/routes/`.

## Where to look
- Recent activity → AIMemory/work.log
- Topic-based history → AIMemory/INDEX.md (Topic index section)
- Long-term history → AIMemory/cold/digest-*.md

---
Last rebuild: 2026-11-30 by Antigravity
Source: codebase inspection during cross-relay setup
