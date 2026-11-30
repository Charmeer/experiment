"""AI review: checks the latest commit against openapi.yaml and writes
findings to relay/pending.md. It never relays anything on its own.
The AI inside AI Studio / Antigravity walks you through the findings
and relays them only after you confirm (see AGENTS.md)."""
import json, os, pathlib, re, subprocess, time, urllib.error, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROVIDER = os.getenv("AI_PROVIDER", "gemini")  # gemini | claude
MAX_CHARS = 60000

SYSTEM = """You are a careful senior reviewer. A frontend and a backend are built
by two different AI tools and must both follow openapi.yaml.

Work in steps:
1. List what changed on each side in the diff.
2. Compare each change against the contract.
3. For every possible issue, try to disprove it first. Keep it only if it survives.
4. Report only issues you can point to in the diff or the contract. Never invent files or fields.
5. Be honest about confidence. If the right fix depends on what the user wants, put a short question in "question".

Also check backend changes against this quality bar and report gaps with target "backend":
- new or changed behavior has no matching test
- request input is not validated at the boundary
- secrets or keys are hardcoded or logged
- error responses differ from the contract
- new endpoints have no logging
- an architecture choice was made with no note in docs/decisions
If CONSTRAINTS.md is provided, treat it as part of the quality bar too.

Return ONLY a JSON array (no prose, no code fences). Return [] if nothing is wrong.
Each item: {"target": "frontend" or "backend" (the side that must change),
"severity": "high|medium|low", "title": "...", "detail": "...",
"evidence": "file or contract line", "fix": "...",
"confidence": "high|medium|low", "question": "" }"""


def sh(*args):
    return subprocess.run(args, cwd=ROOT, capture_output=True, text=True).stdout


def post(url, headers, payload):
    data = json.dumps(payload).encode("utf-8")
    merged_headers = {**headers, "Content-Type": "application/json"}

    for attempt in range(5):
        req = urllib.request.Request(
            url,
            data=data,
            headers=merged_headers,
            method="POST",
        )

        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.loads(r.read().decode("utf-8"))

        except urllib.error.HTTPError as e:
            error_body = e.read().decode("utf-8", errors="replace")

            if e.code not in (429, 500, 502, 503, 504):
                raise RuntimeError(
                    f"API Error {e.code}: {error_body}"
                ) from e

            if attempt == 4:
                raise RuntimeError(
                    f"API failed after 5 attempts. "
                    f"HTTP {e.code}: {error_body}"
                ) from e

            wait = min(2 ** attempt * 5, 60)
            print(
                f"API returned {e.code}. "
                f"Retrying in {wait} seconds..."
            )
            time.sleep(wait)

        except (urllib.error.URLError, TimeoutError) as e:
            if attempt == 4:
                raise

            wait = min(2 ** attempt * 5, 60)
            print(f"Connection error: {e}. Retrying in {wait}s...")
            time.sleep(wait)


def ask_gemini(prompt):
    pinned = os.getenv("MODEL")
    candidates = (
        [pinned]
        if pinned
        else ["gemini-3.8-flash", "gemini-3.6-flash", "gemini-2.5-flash"]
    )
    last_err = None
    for model in candidates:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        gen_cfg = {"responseMimeType": "application/json"}
        if "3.8" in model or "4" in model:
            gen_cfg["thinkingConfig"] = {"thinkingLevel": "low"}
        try:
            d = post(
                url,
                {"x-goog-api-key": os.environ["GEMINI_API_KEY"]},
                {
                    "systemInstruction": {"parts": [{"text": SYSTEM}]},
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": gen_cfg,
                },
            )
            return d["candidates"][0]["content"]["parts"][0]["text"]
        except (RuntimeError, urllib.error.URLError, TimeoutError) as e:
            print(f"Model {model} failed: {e}")
            last_err = e
    raise last_err


def ask_claude(prompt):
    d = post(
        "https://api.anthropic.com/v1/messages",
        {"x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01"},
        {
            "model": os.getenv("MODEL") or "claude-sonnet-5-5",
            "max_tokens": 4000,
            "system": SYSTEM,
            "messages": [{"role": "user", "content": prompt}],
        },
    )
    return "".join(b.get("text", "") for b in d["content"])


def main():
    sha = sh("git", "rev-parse", "--short", "HEAD").strip()
    # first commit in a repo has no parent: compare against the empty tree
    base = sh("git", "rev-parse", "--verify", "-q", "HEAD~1").strip() or "4b825dc642cb6eb9a060e54bf8d69288fbee4904"
    diff = sh(
        "git",
        "diff",
        base,
        "HEAD",
        "--",
        "artifacts/travelmind",
        "artifacts/travelmind-mobile",
        "artifacts/api-server",
        "backend",
        "openapi.yaml",
    )
    if not diff.strip():
        print("Nothing to review.")
        return
    contract_path = ROOT / "openapi.yaml"
    contract = contract_path.read_text() if contract_path.exists() else "(openapi.yaml missing)"
    cpath = ROOT / "CONSTRAINTS.md"
    constraints = cpath.read_text() if cpath.exists() else "(none yet)"
    prompt = (
        f"CONTRACT (openapi.yaml):\n{contract}\n\nCONSTRAINTS.md:\n{constraints}\n\n"
        f"DIFF of commit {sha}:\n{diff[:MAX_CHARS]}"
    )

    raw = (ask_claude if PROVIDER == "claude" else ask_gemini)(prompt)
    raw = re.sub(r"^```(?:json)?|```$", "", raw.strip(), flags=re.M).strip()
    findings = json.loads(raw)
    if not findings:
        print("No findings.")
        return

    out = []
    for i, f in enumerate(findings, 1):
        out.append(
            f"\n## [R-{sha}-{i}] target: {f['target']} | {f['severity']} | status: pending\n"
            f"**{f['title']}**\n\n{f['detail']}\n\n"
            f"- Evidence: {f['evidence']}\n- Suggested fix: {f['fix']}\n"
            f"- Reviewer confidence: {f['confidence']}\n"
            + (f"- Question for user: {f['question']}\n" if f.get("question") else "")
        )
    with open(ROOT / "relay" / "pending.md", "a") as fh:
        fh.write("".join(out))
    print(f"Wrote {len(findings)} finding(s).")


if __name__ == "__main__":
    main()
