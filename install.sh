#!/usr/bin/env bash
# Adds the two-agent relay to a git project. Safe to re-run: it never overwrites your files.
# New project:       bash install.sh /path/to/project
# Existing project:  FRONTEND_DIR=web BACKEND_DIR=api bash install.sh /path/to/project
set -e
SRC="$(cd "$(dirname "$0")" && pwd)"
DEST="${1:-.}"
FE="${FRONTEND_DIR:-frontend}"
BE="${BACKEND_DIR:-backend}"
cd "$DEST"
git rev-parse --git-dir >/dev/null 2>&1 || { echo "Not a git repo. Run 'git init' first."; exit 1; }

rename_dirs() { # file...
  if [ "$FE" != "frontend" ] || [ "$BE" != "backend" ]; then
    sed -i "s|\`frontend/\`|\`$FE/\`|g; s|\`backend/\`|\`$BE/\`|g; s|\"frontend\", \"backend\"|\"$FE\", \"$BE\"|" "$@"
  fi
}
add() { # source-path destination-path
  if [ -e "$2" ]; then echo "kept (already there): $2"; return 1; fi
  mkdir -p "$(dirname "$2")"; cp -r "$SRC/$1" "$2"; echo "added: $2"
}

add AIMemory AIMemory && rename_dirs AIMemory/PROJECT_OVERVIEW.md || true
add relay relay && rename_dirs relay/review.py || true
add .github/workflows/cross-check.yml .github/workflows/cross-check.yml || true
add openapi.yaml openapi.yaml || true

# AGENTS.md: append to yours if you already have one
TMP="$(mktemp)"; cp "$SRC/AGENTS.md" "$TMP"; rename_dirs "$TMP"
if [ ! -f AGENTS.md ]; then cp "$TMP" AGENTS.md; echo "added: AGENTS.md"
elif ! grep -q "Two-agent project rules" AGENTS.md; then
  cp AGENTS.md AGENTS.md.bak; { printf '\n\n---\n\n'; cat "$TMP"; } >> AGENTS.md
  echo "appended to AGENTS.md (backup: AGENTS.md.bak)"
else echo "kept (already there): AGENTS.md"; fi
rm -f "$TMP"

for d in "$FE" "$BE"; do [ -d "$d" ] || { mkdir -p "$d"; touch "$d/.gitkeep"; echo "created: $d/"; }; done
touch .gitignore; grep -qxF ".env" .gitignore || echo ".env" >> .gitignore

cat <<MSG

Done. Next:
  1. git add -A && git commit -m "add two-agent relay" && git push
  2. GitHub repo > Settings > Secrets and variables > Actions > add secret GEMINI_API_KEY
  3. Open the project in AI Studio (frontend) and Antigravity (backend). See the setup notes.
MSG
