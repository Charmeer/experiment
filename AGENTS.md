# Two-Agent Build Kit Rules

## Ownership
- **Backend agent (Antigravity)**: Owns `backend/` and `openapi.yaml`. Never edit files in `frontend/`.
- **Frontend agent (AI Studio)**: Owns `frontend/`. Never edit files in `backend/`.

## Relay Rule (Confirm Before Relaying)
1. Read `AIMemory/` and `relay/pending.md` at the start of a session.
2. Review one finding at a time and verify it yourself against the codebase.
3. Ask the user a clear **yes / no / change** question before relaying.
4. Do NOT write to `relay/to-frontend.md` or `relay/to-backend.md` until the user says **yes**.
5. After the user says **yes**, write the item to the target inbox file, update its status in `relay/pending.md` to `relayed`, and record a note in `AIMemory/sessions/`.

## Backend Skills Order
1. `spec-driven-development`
2. `test-driven-development`
3. `security-and-hardening`

## Shared Memory (`AIMemory/`)
- Write session logs to `AIMemory/sessions/<YYYY-MM-DD>_<model>_<tool>.log`.
- Include `PROJECT_BOOTSTRAPPED` or `RE_ENGAGED`, `WORK_START`, and `WORK_END` events with the accurate model name.
- Do not manually rewrite `AIMemory/work.log`.
