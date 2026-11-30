# Setup

## What is in this folder
- AGENTS.md: rules both AI tools read (confirm before relaying, backend uses agent-skills)
- AIMemory/: shared memory (agent-work-mem protocol)
- relay/: AI review script plus findings and confirmed messages
- .github/workflows/cross-check.yml: runs the AI review on every push
- openapi.yaml: starter contract between frontend and backend
- install.sh: copies all of this into a project without overwriting anything

## New project
1. Make a GitHub repo and clone it.
2. Unzip, then run: bash install.sh /path/to/your/repo
3. Commit and push.
4. GitHub repo > Settings > Secrets and variables > Actions > New secret: GEMINI_API_KEY
   (free key from AI Studio). Optional: add secret ANTHROPIC_API_KEY and a variable
   AI_PROVIDER = claude to review with Claude instead.
5. AI Studio: Build mode > Settings > GitHub, connect the repo (two-way sync).
   Paste AGENTS.md into the project's system instructions.
6. Antigravity: open the cloned repo. It reads AGENTS.md. Ask it: "List the agent-skills you have."
7. First prompts:
   - AI Studio: "Read AGENTS.md and AIMemory. You are the frontend agent. Build only in frontend/."
   - Antigravity: "Read AGENTS.md and AIMemory. You are the backend agent. Use spec-driven-development first."

## Existing project
1. Work on a new branch first: git checkout -b add-relay
2. Run with your folder names:
   FRONTEND_DIR=web BACKEND_DIR=api bash install.sh /path/to/repo
   (leave them out if your folders are already frontend/ and backend/)
3. Your own AGENTS.md is kept. The relay rules are added below it (backup: AGENTS.md.bak).
4. Ask Antigravity: "Read the whole repo. Write openapi.yaml for the API as it works today.
   Fill in AIMemory/PROJECT_OVERVIEW.md. Do not change any code."
   Check the contract by hand before you trust it.
5. In AI Studio, import the repo (Build mode > + menu > Import from GitHub) and connect GitHub sync.
6. Merge the branch, then do steps 4 to 7 of "New project".
7. If frontend and backend are in one folder (like Next.js with API routes), this split does not
   fit as is. Pick folders for each side, or keep one agent per area of the code.
