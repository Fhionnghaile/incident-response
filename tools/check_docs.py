#!/usr/bin/env python3
"""Document checks for the incident-response pack (standard library only).

1. Every relative Markdown link points at a file that exists.
2. Every after-action report and tabletop has its required sections.
3. No text that looks like a credential (cloud keys, GitHub tokens, private keys).
Exit 0 if all pass, 1 otherwise.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
REQUIRED = {
    "reports": ["## Summary", "## Timeline", "## Analysis", "## What to improve", "## Evidence"],
    "tabletop": ["## Scenario", "## Injects", "## Facilitator notes"],
}
SECRETS = [
    (r"AKIA[0-9A-Z]{16}", "AWS access key id"),
    (r"gh[pousr]_[A-Za-z0-9]{36,}", "GitHub token"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "private key"),
    (r"sk_live_[A-Za-z0-9]{10,}", "Stripe live secret key"),
    (r"xox[baprs]-[A-Za-z0-9-]{10,}", "Slack token"),
]
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")

def main() -> int:
    errors = []
    docs = sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)
    for doc in docs:
        rel = doc.relative_to(ROOT)
        text = doc.read_text(encoding="utf-8")
        for target in LINK.findall(text):
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue  # external URL or same-page anchor
            path = (doc.parent / target.split("#")[0]).resolve()
            if not path.exists():
                errors.append(f"{rel}: broken link -> {target}")
        folder = rel.parts[0] if len(rel.parts) == 2 else ""  # top-level files of reports/ and tabletop/ only (run logs are free-form)
        for heading in REQUIRED.get(folder, []):
            if not re.search("^" + re.escape(heading), text, re.M):
                errors.append(f"{rel}: missing section '{heading}'")
        for pattern, what in SECRETS:
            if re.search(pattern, text):
                errors.append(f"{rel}: looks like a {what}")
    for e in errors:
        print("FAIL", e)
    print(f"checked {len(docs)} documents: {'ALL PASS' if not errors else str(len(errors)) + ' problem(s)'}")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
