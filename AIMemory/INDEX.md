# AIMemory Index

## Configuration
- HOT_RETENTION_EVENTS: 50

## Hot — read every session
- work.log — last N events, append-only

## Warm — read only when needed
| File | Date range | Events | Topics | Summary |
|------|------------|--------|--------|---------|
(none yet — populated as work.log rotates)

## Cold — fetch only on explicit need
| File | Period covered | Topics | Summary |
|------|----------------|--------|---------|
(none yet)

## Topic index — grep me
(none yet — keywords appear here as archives are created)

## Active handoffs (open AICP threads)
(none yet)

## Other notable files
- PROTOCOL.md — the rules
- PROJECT_OVERVIEW.md — onboarding primer (read after INDEX.md)
- ../relay/ — reviewer findings and user-confirmed messages between the two agents (see ../AGENTS.md)
- sessions/ — one log file per session (this project uses per-session mode, so git never conflicts)

---
Last update: 2026-11-30 00:00 by setup-script
