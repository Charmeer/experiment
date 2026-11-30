"""Cross-check recent commit diffs against openapi.yaml, backend/, and frontend/."""

from __future__ import annotations

import json
import os
import subprocess
import urllib.error
import urllib.request
from pathlib import Path

DEFAULT_MODEL = "gemini-2.5-flash"


def get_latest_diff() -> str:
    """Return the git diff between HEAD~1 and HEAD."""
    result = subprocess.run(
        ["git", "diff", "HEAD~1", "HEAD"],
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout


def call_gemini(api_key: str, model: str, prompt: str) -> list[dict]:
    """Send the diff to Gemini and parse JSON findings."""
    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"{model}:generateContent?key={api_key}"
    )
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"responseMimeType": "application/json"},
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    text = body["candidates"][0]["content"]["parts"][0]["text"]
    parsed = json.loads(text)
    return parsed if isinstance(parsed, list) else parsed.get("findings", [])


def append_findings(pending_path: Path, findings: list[dict]) -> bool:
    """Append any new findings to relay/pending.md. Returns True if written."""
    if not findings:
        return False
    lines = ["\n"]
    for item in findings:
        target = item.get("target", "backend")
        summary = item.get("summary", "Unspecified mismatch")
        details = item.get("details", "")
        lines.append(f"- [ ] **status: pending** | target: `{target}` | {summary}\n")
        if details:
            lines.append(f"  - {details}\n")
    with pending_path.open("a", encoding="utf-8") as fh:
        fh.writelines(lines)
    return True


def main() -> int:
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable is not set.")

    model = os.environ.get("MODEL", DEFAULT_MODEL).strip() or DEFAULT_MODEL
    diff = get_latest_diff()
    if not diff.strip():
        print("No diff to review.")
        return 0

    openapi = Path("openapi.yaml").read_text(encoding="utf-8")
    prompt = (
        "You are a cross-check reviewer. Inspect the git diff and openapi.yaml below. "
        "Return a JSON array of mismatches between frontend/, backend/, and openapi.yaml. "
        'Each item must have keys: "target" ("frontend" or "backend"), "summary", "details". '
        "Return [] if there are no mismatches.\n\n"
        f"openapi.yaml:\n{openapi}\n\n"
        f"git diff:\n{diff}"
    )

    findings = call_gemini(api_key, model, prompt)
    if append_findings(Path("relay/pending.md"), findings):
        print(f"Wrote {len(findings)} finding(s) to relay/pending.md.")
    else:
        print("No findings.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
