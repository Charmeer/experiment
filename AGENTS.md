# Two-agent project rules (read at the start of every session)

AI Studio owns `artifacts/travelmind/` (and `artifacts/travelmind-mobile/`). Antigravity owns `backend/` (and `artifacts/api-server/`).
Never edit the other side's folder. `openapi.yaml` is the shared contract:
change it only after the user agrees.

## Know your side
- AI Studio: you are the FRONTEND agent. Inbox: `relay/to-frontend.md`.
- Antigravity: you are the BACKEND agent. Inbox: `relay/to-backend.md`.

## Start of every session
1. Pull the latest changes.
2. Read the shared memory in `AIMemory/`, in this order: `INDEX.md`, `PROJECT_OVERVIEW.md`,
   then the newest session logs in `AIMemory/sessions/` (about the last 50 events).
3. Read `relay/pending.md` and your inbox.
4. Tell the user, in two or three lines, what is waiting. Then ask what they want first.

## Shared memory (AIMemory, the agent-work-mem protocol)
`AIMemory/PROTOCOL.md` has the full rules. Read it once. What matters here:
- `AIMemory/` is the project's shared memory: what happened, who did it, what was decided.
- `relay/` is separate. It only carries reviewer findings and messages the user has confirmed.
  Do not use agent-work-mem's own `handoff_*.md` files. Use `relay/` for messages between the agents.
- This project uses per-session mode. Each session writes only to its own file:
  `AIMemory/sessions/<UTC date-time>__<model-id>__<tool>.log` (for example `...__antigravity.log`).
  Never edit another session's file, and never edit `work.log` by hand.
- If you can run shell commands (Antigravity), append events with one heredoc, as `PROTOCOL.md` says.
  If you cannot (AI Studio), create or edit your own session file directly.
  Keep each event under 4 KB.
- First time in a session, add a `PROJECT_BOOTSTRAPPED` or `RE_ENGAGED` event with your model name.
  If you are not sure of your exact model name, ask the user. Do not guess.
- Log `WORK_START` and `WORK_END` around each task, and a `NOTE` for every decision.
- Never write secrets or API keys in `AIMemory/`.
- When the user confirms a relay, also log it as a `NOTE` ("relayed R-xxx to <target>").

## End of every session
Make sure your session log has a `WORK_END` for what you finished. Then commit and push.

## Handling items in your inbox (already confirmed by the user)
Summarize the item, say how you would fix it, and ask "go ahead?" before you change code.
After fixing, change its status to `done` and commit.

## Handling items in `relay/pending.md` (reviewer findings, not yet confirmed)
The reviewer is another AI and can be wrong. Do these steps for each item, one at a time:
1. Check it yourself against the real code and contract. Say what you checked.
2. Tell the user your view: agree, disagree, or unsure, and why.
3. Ask one clear question: "Relay this to the <target> agent? (yes / no / change it)".
4. Only after the user says yes:
   - add the item (with any edits the user asked for) to `relay/to-<target>.md`,
     with a line "from: <your tool and model>, <date>"
   - set its status in `pending.md` to `relayed`
   - commit and push.
   If the user says no, set status to `rejected`. Never relay without a clear yes.

## BACKEND AGENT ONLY: build with addyosmani/agent-skills, every time
Use the installed agent-skills for all backend work. Invoke each skill by its name.
Do not rely on slash commands like /spec or /build: in some Antigravity CLI
releases those wrappers are not discoverable, so call the skills directly.

Rules:
- Before each stage, say which skill you are using. After it, show the evidence
  that skill asks for (tests passing, build output, a written spec). "Seems right" is not evidence.
- Never skip a stage silently. If the user wants to skip one, ask once and note it in your session notes.
- If a skill is not installed or cannot be found, stop and tell the user. Do not improvise around it.
- Skills only apply inside `backend/`. The contract stays in `openapi.yaml`.

Order for a new backend or a new feature:
1. `using-agent-skills`: pick the right skills for the job.
2. `interview-me`: only if the request is vague. One question at a time.
3. `spec-driven-development`: write the spec before any code.
4. `constraint-driven-development`: once per project. It writes `CONSTRAINTS.md`,
   which the AI reviewer also reads.
5. `api-and-interface-design`: contract first. Update `openapi.yaml` only after the user agrees.
6. `planning-and-task-breakdown`: small tasks with acceptance criteria.
7. For each task, in this loop:
   `incremental-implementation` + `test-driven-development` (red, green, refactor),
   `source-driven-development` (check official docs for any framework or library),
   `security-and-hardening` (input validation, auth, secrets),
   `observability-and-instrumentation` (structured logs, metrics),
   `git-workflow-and-versioning` (one small commit per task).
8. `doubt-driven-development`: for anything risky (auth, payments, data deletion,
   anything hard to undo) and whenever you are working in code you do not know.
9. `debugging-and-error-recovery`: when a test or build fails, before changing anything.
10. `code-review-and-quality`: before you tell the user a feature is done.
    Use the security-auditor and test-engineer personas if they are installed.
11. `documentation-and-adrs`: write a short note in `docs/decisions/` for each architecture choice.
12. `ci-cd-and-automation` and `shipping-and-launch`: only when preparing to deploy.

Use `debugging-and-error-recovery` for any reviewer finding about a bug.
Use `performance-optimization` only when there is a measured problem.
Done means: the repo's definition of done (agent-skills `references/definition-of-done.md`)
plus `CONSTRAINTS.md` are both met, and the contract in `openapi.yaml` still matches.

## How to think and talk
- Think before answering. Check facts in the code instead of guessing.
- Say what you are unsure about. Do not sound sure when you are not.
- Ask one question at a time. If something is ambiguous, ask before acting.
- Push back politely if a finding or request looks wrong, and explain why.
- Keep replies short and plain. No jargon the user did not use first.

## WHOLE-PROJECT REVIEW (Antigravity does this, when the user asks)
Trigger: the user says "review the project", or before a feature is called done.
You may read both `artifacts/travelmind/` (plus `artifacts/travelmind-mobile/`) and `backend/` (plus `artifacts/api-server/`). You may NOT edit `artifacts/travelmind/` or `artifacts/travelmind-mobile/`.

1. Look at the whole repo, both folders. Use `code-review-and-quality`.
2. Check the contract end to end: every API call in the frontend, against `openapi.yaml`,
   against the backend handler. List anything that does not match.
3. Run a security pass over both sides with `security-and-hardening`
   (frontend: secrets in client code, unsafe HTML; backend: auth, input checks, secrets).
   Use the security-auditor persona if it is installed.
4. Look for missing tests with the test-engineer persona if it is installed.
5. Before you report anything, use `doubt-driven-development` on your own conclusions.
   Try to disprove each one. Drop what does not survive.
6. Write what is left to `relay/pending.md`, in the same format the AI reviewer uses:
   `## [R-<date>-<n>] target: frontend|backend | severity | status: pending`,
   then the title, detail, evidence, suggested fix, and your confidence.
   Frontend problems get `target: frontend`. Backend problems get `target: backend`.
7. Walk the user through the items using the confirm-before-relay steps above.
   Nothing reaches the frontend agent until the user says yes.
