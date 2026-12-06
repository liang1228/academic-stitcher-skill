#!/usr/bin/env python3
"""Deterministic double-blind anonymity, placeholder, and secret-leak checker for CS submissions."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


SCAN_EXTENSIONS = {".tex", ".bib", ".md", ".txt", ".py", ".sh", ".yaml", ".yml"}

SECRET_RE = re.compile(r"(?i)(?:sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|BEGIN (?:RSA |OPENSSH )?PRIVATE KEY)")
ABS_PATH_RE = re.compile(r"(?:[A-Za-z]:\\(?:Users|workspace|home|Documents)\\|/(?:Users|home)/[A-Za-z0-9._-]+/)")
DRAFT_MARKER_RE = re.compile(r"(?i)(?:\\todo\{|\[missing:|\[unverified\]|\b(?:TODO|FIXME|XXX)\b)")
EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
ORCID_RE = re.compile(r"\b\d{4}-\d{4}-\d{4}-\d{3}[0-9X]\b")
REPO_URL_RE = re.compile(r"(?i)https?://(?:github\.com|gitlab\.com|bitbucket\.org|huggingface\.co)/(?!anonymous\b)[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
ACK_SECTION_RE = re.compile(r"(?i)\\(?:section\*?|paragraph|begin)\{(?:acknowledg(?:e)?ments?|acks|funding)\}")
AUTHOR_CMD_RE = re.compile(r"\\author(?:\[[^\]]*\])?\{([^}]*)\}", re.DOTALL)
AFFIL_CMD_RE = re.compile(r"\\(?:affil|affiliation|institute)\*?\{([^}]*)\}", re.DOTALL)


def strip_tex_comments(text: str) -> str:
    return "\n".join(re.sub(r"(?<!\\)%.*$", "", line) for line in text.splitlines())


def scan_submission(submission_dir: Path, camera_ready: bool = False) -> dict[str, object]:
    findings: list[dict[str, object]] = []
    scanned_files = 0

    for path in sorted(submission_dir.rglob("*")):
        if path.is_dir() or path.is_symlink() or ".git" in path.parts or "__pycache__" in path.parts:
            continue
        if path.suffix.lower() not in SCAN_EXTENSIONS:
            continue
        scanned_files += 1
        rel = path.relative_to(submission_dir).as_posix()
        raw = path.read_text(encoding="utf-8", errors="replace")
        text = strip_tex_comments(raw) if path.suffix.lower() == ".tex" else raw

        for line_no, line in enumerate(text.splitlines(), start=1):
            if SECRET_RE.search(line):
                findings.append({"severity": "blocker", "kind": "secret", "file": rel, "line": line_no, "detail": "possible API key or private key"})
            if ABS_PATH_RE.search(line):
                findings.append({"severity": "blocker", "kind": "local_path", "file": rel, "line": line_no, "detail": "local absolute filesystem path"})
            if DRAFT_MARKER_RE.search(line):
                findings.append({"severity": "blocker", "kind": "draft_placeholder", "file": rel, "line": line_no, "detail": "unfinished TODO/missing/unverified marker"})
            if not camera_ready:
                if EMAIL_RE.search(line) and "example.com" not in line.lower() and "anonymous" not in line.lower():
                    findings.append({"severity": "blocker", "kind": "anonymity_email", "file": rel, "line": line_no, "detail": "author or contact email exposed in double-blind mode"})
                if ORCID_RE.search(line):
                    findings.append({"severity": "blocker", "kind": "anonymity_orcid", "file": rel, "line": line_no, "detail": "ORCID exposed in double-blind mode"})
                if REPO_URL_RE.search(line) and path.suffix.lower() != ".bib":
                    findings.append({"severity": "warning", "kind": "anonymity_repo_url", "file": rel, "line": line_no, "detail": "non-anonymous code/model repository URL (verify whether third-party or self-identifying)"})
                if path.suffix.lower() == ".tex" and ACK_SECTION_RE.search(line):
                    findings.append({"severity": "blocker", "kind": "anonymity_acks", "file": rel, "line": line_no, "detail": "acknowledgments/funding block present in double-blind mode"})

        if not camera_ready and path.suffix.lower() == ".tex":
            for m in AUTHOR_CMD_RE.finditer(text):
                val = m.group(1).strip()
                if val and "anonymous" not in val.lower():
                    findings.append({"severity": "blocker", "kind": "anonymity_author", "file": rel, "line": text[: m.start()].count("\n") + 1, "detail": "non-anonymous \\author{} block"})
            for m in AFFIL_CMD_RE.finditer(text):
                val = m.group(1).strip()
                if val and "anonymous" not in val.lower():
                    findings.append({"severity": "blocker", "kind": "anonymity_affiliation", "file": rel, "line": text[: m.start()].count("\n") + 1, "detail": "non-anonymous affiliation/institute block"})

    blockers = [f for f in findings if f["severity"] == "blocker"]
    warnings = [f for f in findings if f["severity"] == "warning"]
    return {
        "ok": not blockers,
        "submission_dir": str(submission_dir),
        "mode": "camera_ready" if camera_ready else "double_blind",
        "scanned_files": scanned_files,
        "blocker_count": len(blockers),
        "warning_count": len(warnings),
        "findings": findings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("submission_dir", help="Submission directory to scan.")
    parser.add_argument("--camera-ready", action="store_true", help="Allow author/affiliation/acknowledgments while still checking secrets, paths, and placeholders.")
    parser.add_argument("--strict-warnings", action="store_true", help="Exit nonzero on warnings as well as blockers.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = parser.parse_args(argv)

    submission_dir = Path(args.submission_dir).resolve()
    if not submission_dir.is_dir():
        print(f"Submission directory not found: {submission_dir}", file=sys.stderr)
        return 2

    result = scan_submission(submission_dir, camera_ready=args.camera_ready)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        status = "PASS" if result["ok"] else "FAIL"
        print(
            f"Submission Anonymity & Hygiene Check ({result['mode']}): {status} "
            f"(files={result['scanned_files']}, blockers={result['blocker_count']}, warnings={result['warning_count']})"
        )
        for item in result["findings"]:
            print(f"  [{item['severity'].upper()}] {item['file']}:{item['line']} ({item['kind']}): {item['detail']}")

    if not result["ok"]:
        return 1
    if args.strict_warnings and result["warning_count"] > 0:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
