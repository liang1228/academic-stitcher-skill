#!/usr/bin/env python3
"""Deterministic double-blind anonymity, placeholder, and secret-leak checker for CS submissions."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path


SCAN_EXTENSIONS = {
    ".tex",
    ".bib",
    ".md",
    ".txt",
    ".py",
    ".sh",
    ".yaml",
    ".yml",
    ".env",
    ".json",
    ".toml",
    ".ipynb",
    ".cls",
    ".sty",
}

SECRET_RE = re.compile(
    r"(?:"
    r"(?<![A-Za-z0-9_-])(?i:sk-[A-Za-z0-9_-]{16,})|"
    r"(?<![A-Za-z0-9_])gh[pousr]_[A-Za-z0-9]{20,}|"
    r"(?<![A-Za-z0-9_])github_pat_[A-Za-z0-9_]{20,}|"
    r"(?<![A-Za-z0-9_])hf_[A-Za-z0-9]{20,}|"
    r"(?<![A-Za-z0-9_])AIza[0-9A-Za-z_-]{35}|"
    r"(?<![A-Za-z0-9_])AKIA[0-9A-Z]{16}|"
    r"(?i:BEGIN (?:RSA |OPENSSH |EC |DSA |PGP )?PRIVATE KEY)"
    r")"
)
ABS_PATH_RE = re.compile(
    r"(?:"
    r"(?i:[A-Za-z]:[/\\](?:Users|workspace|home|Documents|Desktop)[/\\])|"
    r"/(?:Users|home|root)/[A-Za-z0-9._-]+/"
    r")"
)
DRAFT_MARKER_RE = re.compile(r"(?i)(?:\\todo(?:\[[^\]]*\])?\{|\[missing:|\[unverified\]|\b(?:TODO|FIXME|XXX)\b)")
TODO_MACRO_DEF_RE = re.compile(r"\\(?:(?:re|provide)?newcommand|def)\*?\s*\{?\s*\\todo\b")

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
ORCID_RE = re.compile(r"\b\d{4}-\d{4}-\d{4}-\d{3}[0-9X]\b")

# Conference camera-ready / de-anonymization toggles
VENUE_FINAL_RE = re.compile(
    r"(?:"
    r"\\(?:iclr|cvpr|iccv|eccv|acl|emnlp)finalcopy\b|"
    r"\\def\\isaccepted\s*\{?\s*1\s*\}?|"
    r"\\isacceptedtrue\b|"
    r"\\usepackage\[[^\]]*\b(?:final|preprint|accepted|camera[-_]?ready)\b[^\]]*\]\{[^}]*(?:neurips|icml|iclr|acl|emnlp|cvpr|iccv|eccv|aaai)[^}]*\}"
    r")",
    re.IGNORECASE,
)
ACMART_CLASS_RE = re.compile(r"\\documentclass(?:\[([^\]]*)\])?\{acmart\}", re.IGNORECASE)

# PDF metadata & running author headers
PDFINFO_AUTHOR_RE = re.compile(r"\\pdfinfo\s*\{[^}]*/(?:Author|Creator)\s*\(([^)]*)\)", re.IGNORECASE | re.DOTALL)
HYPERS_CMD_RE = re.compile(r"\\hypersetup\s*\{", re.IGNORECASE)
RUNNING_AUTHOR_CMD_RE = re.compile(r"\\(?:shortauthors|authorrunning)(?:\[[^\]]*\])?\s*\{", re.IGNORECASE)

# Author & affiliation commands (parsed with balanced braces)
AUTHOR_CMD_START_RE = re.compile(
    r"\\(?:author|icmlauthor|icmlcorrespondingauthor|IEEEauthorblockN)(?:\[[^\]]*\])?\s*\{"
)
AFFIL_CMD_START_RE = re.compile(
    r"\\(?:affil|affiliation|institute|institution|icmlaffiliation|IEEEauthorblockA)\*?(?:\[[^\]]*\])?\s*\{"
)
THANKS_CMD_START_RE = re.compile(r"\\thanks\s*\{")
THANKS_LEAK_RE = re.compile(
    r"(?i)(?:\b(?:grant|nsfc|nsf|darpa|nih|erc|funded\s+by|supported\s+by|sponsored\s+by|work\s+done\s+at|university|institute|lab|laboratory|google|microsoft|meta|amazon|alibaba|tencent|bytedance|huawei)\b|"
    r"国家自然科学基金|基金|资助|项目编号|导师|感谢|致谢|大学|实验室)"
)

# Acknowledgments & funding (EN + CN)
ACK_SECTION_RE = re.compile(
    r"(?i)(?:"
    r"\\(?:(?:sub)*section|chapter|paragraph)\*?\{(?:acknowledg(?:e)?ments?|acks?|funding|致谢|鸣谢)\}|"
    r"\\begin\{(?:acknowledg(?:e)?ments?|acks?|funding)\}|"
    r"\\(?:acks|acknowledg(?:e)?ments)\s*\{|"
    r"^\s*#+\s*(?:acknowledg(?:e)?ments?|funding|致谢|鸣谢)\b"
    r")"
)
GRANT_ID_RE = re.compile(
    r"(?i)(?:\b(?:NSFC|NSF|DARPA|ERC)\s*(?:Grant|Award|No\.?|#)?\s*[A-Z0-9-]{5,}|"
    r"国家自然科学基金(?:项目)?(?:编号)?\s*[：:#No.\s]*\d{6,})"
)

# Chinese thesis blind-review leaks (student ID, advisor, publications during degree)
CN_THESIS_LEAK_RE = re.compile(
    r"(?:"
    r"(?:学号|学生证号)\s*[：:]\s*(?!X+|匿名|\*+)[A-Za-z0-9]{5,}|"
    r"(?:指导教师|导师姓名|导师)\s*[：:]\s*(?!X+|匿名|\*+|某+)[\u4e00-\u9fff]{2,5}(?:教授|副教授|研究员|博士)?|"
    r"(?:攻读(?:硕士|博士)学位期间(?:发表|取得)的(?:学术论文|研究成果|科研成果)|在读期间发表(?:论文|成果))"
    r")"
)

# Non-anonymous repository / hosting URLs (explicitly exempts anonymous.4open.science & anonymous user)
REPO_URL_RE = re.compile(
    r"(?i)(?:"
    r"(?:https?://|(?:^|[\s{(]))(?:www\.)?(?:github\.com|gitlab\.com|bitbucket\.org)/(?!anonymous\b)[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+|"
    r"https?://(?!anonymous\.)[A-Za-z0-9_-]+\.github\.io(?:/[^\s}\])\"']*)?|"
    r"https?://(?:www\.)?huggingface\.co/(?!anonymous\b)[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)?"
    r")"
)
WANDB_URL_RE = re.compile(
    r"(?i)https?://(?:www\.)?wandb\.ai/(?!anonymous\b)[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)?"
)

# Self-identifying citation prose (warning only; intentionally avoids 'our previous section')
SELF_CITE_PROSE_RE = re.compile(
    r"(?i)(?:"
    r"\bin\s+our\s+(?:previous|prior|earlier)\s+(?:work|paper|study|method|framework|system)\b|"
    r"\bwe\s+(?:extend|build\s+upon|continue)\s+our\s+(?:previous|prior|earlier)\s+(?:work|paper|method|framework|system)\b|"
    r"\bour\s+(?:lab|group|team)'s\s+(?:previous|prior|earlier)\b|"
    r"在我们(?:之前|先前|前期|已有)的(?:工作|研究|论文|方法)中"
    r")"
)

ANON_EMAIL_DOMAINS = {"example.com", "example.org", "example.edu", "anonymous.org", "anonymous.com"}


def _strip_tex_line_comment(line: str) -> str:
    """Strip TeX comment starting at the first % preceded by an even number of backslashes."""
    i = 0
    n = len(line)
    while i < n:
        if line[i] == "%":
            bs = 0
            j = i - 1
            while j >= 0 and line[j] == "\\":
                bs += 1
                j -= 1
            if bs % 2 == 0:
                return line[:i]
        i += 1
    return line


def strip_tex_comments(text: str) -> str:
    return "\n".join(_strip_tex_line_comment(line) for line in text.splitlines())


def _extract_balanced_brace(text: str, open_idx: int) -> tuple[str | None, int]:
    """Given index of '{', return (inner_content, next_index) supporting nested braces."""
    if open_idx >= len(text) or text[open_idx] != "{":
        return None, open_idx
    depth = 0
    i = open_idx
    n = len(text)
    while i < n:
        ch = text[i]
        if ch == "\\" and i + 1 < n:
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return text[open_idx + 1 : i], i + 1
        i += 1
    return None, open_idx


def _is_truly_anonymous_value(val: str) -> bool:
    """Return True only if the entire block represents an anonymous placeholder (not a mixed/conditional leak)."""
    stripped = val.strip()
    if not stripped:
        return True
    # Conditional blocks containing \else (e.g. \ifanonymous Anonymous \else Alice Smith \fi) leak the real name in source!
    if re.search(r"\\else\b", stripped):
        return False
    # Remove harmless LaTeX formatting macros while keeping their text
    plain = re.sub(r"\\(?:textbf|textit|emph|texttt|textrm|sc|small|large|normalsize|centering|protect|and|quad|qquad|newline|\\)\b", " ", stripped)
    plain = re.sub(r"[{}\[\](),.;:~_\\/-]", " ", plain)
    plain = re.sub(r"\s+", " ", plain).strip().lower()
    if not plain:
        return True
    # Allow only anonymous placeholder words and paper IDs
    residual = re.sub(
        r"\b(?:anonymous|author|authors|submission|submissions|paper|id|number|no|under|review|double|blind|for|reviewers?|tbd|n/a|\d+|s)\b",
        " ",
        plain,
    )
    residual = re.sub(r"\s+", "", residual)
    return len(residual) == 0


def _is_placeholder_email(email: str) -> bool:
    low = email.lower()
    _local, _, domain = low.partition("@")
    if domain in ANON_EMAIL_DOMAINS:
        return True
    if "anonymous" in domain or "example." in domain:
        return True
    return False


def _should_scan_file(path: Path) -> bool:
    name_low = path.name.lower()
    if name_low == ".env" or name_low.startswith(".env."):
        return True
    return path.suffix.lower() in SCAN_EXTENSIONS


def scan_submission(submission_dir: Path, camera_ready: bool = False) -> dict[str, object]:
    findings: list[dict[str, object]] = []
    scanned_files = 0

    for dirpath, dirnames, filenames in os.walk(submission_dir, followlinks=False):
        cur = Path(dirpath)
        kept_dirs: list[str] = []
        for dname in sorted(dirnames):
            if dname in {".git", "__pycache__"}:
                continue
            dpath = cur / dname
            if dpath.is_symlink():
                rel_d = dpath.relative_to(submission_dir).as_posix()
                findings.append(
                    {
                        "severity": "warning",
                        "kind": "symlink_skipped",
                        "file": rel_d,
                        "line": 1,
                        "detail": "symlink directory skipped (verify bundle does not dereference external files)",
                    }
                )
                continue
            kept_dirs.append(dname)
        dirnames[:] = kept_dirs

        for fname in sorted(filenames):
            path = cur / fname
            if path.is_symlink():
                rel_f = path.relative_to(submission_dir).as_posix()
                findings.append(
                    {
                        "severity": "warning",
                        "kind": "symlink_skipped",
                        "file": rel_f,
                        "line": 1,
                        "detail": "symlink file skipped (verify bundle does not dereference external files)",
                    }
                )
                continue
            if not _should_scan_file(path):
                continue

            scanned_files += 1
            rel = path.relative_to(submission_dir).as_posix()
            suffix = path.suffix.lower()
            raw = path.read_text(encoding="utf-8-sig", errors="replace")

            # Phase 1: Scan RAW text BEFORE stripping TeX comments so secrets and local paths
            # hidden in '% ...' comments cannot escape source-bundle hygiene checks.
            for line_no, raw_line in enumerate(raw.splitlines(), start=1):
                if SECRET_RE.search(raw_line):
                    findings.append(
                        {
                            "severity": "blocker",
                            "kind": "secret",
                            "file": rel,
                            "line": line_no,
                            "detail": "possible API key, token, or private key (including comments)",
                        }
                    )
                if ABS_PATH_RE.search(raw_line):
                    findings.append(
                        {
                            "severity": "blocker",
                            "kind": "local_path",
                            "file": rel,
                            "line": line_no,
                            "detail": "local absolute filesystem path (including comments)",
                        }
                    )

            # Phase 2: Strip TeX comments for body-level draft and double-blind checks
            text = strip_tex_comments(raw) if suffix == ".tex" else raw
            is_bib = suffix == ".bib"
            is_tex = suffix == ".tex"

            for line_no, line in enumerate(text.splitlines(), start=1):
                if DRAFT_MARKER_RE.search(line):
                    if not (is_tex and TODO_MACRO_DEF_RE.search(line)):
                        findings.append(
                            {
                                "severity": "blocker",
                                "kind": "draft_placeholder",
                                "file": rel,
                                "line": line_no,
                                "detail": "unfinished TODO/FIXME/missing/unverified marker",
                            }
                        )

                if not camera_ready:
                    # Check each email address individually (never waive real email due to 'anonymous' elsewhere on line)
                    for em in EMAIL_RE.finditer(line):
                        if not _is_placeholder_email(em.group(0)):
                            findings.append(
                                {
                                    "severity": "warning" if is_bib else "blocker",
                                    "kind": "anonymity_email",
                                    "file": rel,
                                    "line": line_no,
                                    "detail": (
                                        "email in .bib entry (verify third-party reference)"
                                        if is_bib
                                        else "author or contact email exposed in double-blind mode"
                                    ),
                                }
                            )
                            break

                    if ORCID_RE.search(line):
                        findings.append(
                            {
                                "severity": "warning" if is_bib else "blocker",
                                "kind": "anonymity_orcid",
                                "file": rel,
                                "line": line_no,
                                "detail": (
                                    "ORCID in .bib entry (verify third-party reference)"
                                    if is_bib
                                    else "ORCID exposed in double-blind mode"
                                ),
                            }
                        )

                    if not is_bib:
                        if WANDB_URL_RE.search(line):
                            findings.append(
                                {
                                    "severity": "blocker",
                                    "kind": "anonymity_wandb_url",
                                    "file": rel,
                                    "line": line_no,
                                    "detail": "non-anonymous Weights & Biases URL exposed in double-blind mode",
                                }
                            )
                        for rm in REPO_URL_RE.finditer(line):
                            if "anonymous.4open.science" in rm.group(0).lower():
                                continue
                            findings.append(
                                {
                                    "severity": "warning",
                                    "kind": "anonymity_repo_url",
                                    "file": rel,
                                    "line": line_no,
                                    "detail": "non-anonymous repository/project/model URL (verify whether third-party or self-identifying)",
                                }
                            )
                            break

                    if is_tex and VENUE_FINAL_RE.search(line):
                        findings.append(
                            {
                                "severity": "blocker",
                                "kind": "anonymity_venue_flag",
                                "file": rel,
                                "line": line_no,
                                "detail": "camera-ready/final/accepted conference toggle enabled in double-blind mode",
                            }
                        )

                    if is_tex:
                        acm_m = ACMART_CLASS_RE.search(line)
                        if acm_m:
                            opts = (acm_m.group(1) or "").lower()
                            if "anonymous" not in opts:
                                findings.append(
                                    {
                                        "severity": "blocker",
                                        "kind": "anonymity_venue_flag",
                                        "file": rel,
                                        "line": line_no,
                                        "detail": "\\documentclass{acmart} missing 'anonymous' option in double-blind mode",
                                    }
                                )

                    if suffix in {".tex", ".md", ".txt"}:
                        if ACK_SECTION_RE.search(line):
                            findings.append(
                                {
                                    "severity": "blocker",
                                    "kind": "anonymity_acks",
                                    "file": rel,
                                    "line": line_no,
                                    "detail": "acknowledgments/funding block present in double-blind mode",
                                }
                            )
                        if GRANT_ID_RE.search(line):
                            findings.append(
                                {
                                    "severity": "blocker",
                                    "kind": "anonymity_funding",
                                    "file": rel,
                                    "line": line_no,
                                    "detail": "funding/grant identifier exposed in double-blind mode",
                                }
                            )
                        if CN_THESIS_LEAK_RE.search(line):
                            findings.append(
                                {
                                    "severity": "blocker",
                                    "kind": "anonymity_thesis_cn",
                                    "file": rel,
                                    "line": line_no,
                                    "detail": "Chinese thesis blind-review identifier (student ID / advisor / degree publication list)",
                                }
                            )
                        if SELF_CITE_PROSE_RE.search(line):
                            findings.append(
                                {
                                    "severity": "warning",
                                    "kind": "anonymity_self_citation",
                                    "file": rel,
                                    "line": line_no,
                                    "detail": "first-person self-identifying citation phrasing (use third-person phrasing)",
                                }
                            )

            # Phase 3: Multi-line brace-balanced TeX command checks (double-blind)
            if not camera_ready and is_tex:
                for m in AUTHOR_CMD_START_RE.finditer(text):
                    val, _ = _extract_balanced_brace(text, m.end() - 1)
                    if val is not None and not _is_truly_anonymous_value(val):
                        findings.append(
                            {
                                "severity": "blocker",
                                "kind": "anonymity_author",
                                "file": rel,
                                "line": text[: m.start()].count("\n") + 1,
                                "detail": "non-anonymous author block",
                            }
                        )

                for m in AFFIL_CMD_START_RE.finditer(text):
                    val, _ = _extract_balanced_brace(text, m.end() - 1)
                    if val is not None and not _is_truly_anonymous_value(val):
                        findings.append(
                            {
                                "severity": "blocker",
                                "kind": "anonymity_affiliation",
                                "file": rel,
                                "line": text[: m.start()].count("\n") + 1,
                                "detail": "non-anonymous affiliation/institute block",
                            }
                        )

                for m in RUNNING_AUTHOR_CMD_RE.finditer(text):
                    val, _ = _extract_balanced_brace(text, m.end() - 1)
                    if val is not None and not _is_truly_anonymous_value(val):
                        findings.append(
                            {
                                "severity": "blocker",
                                "kind": "anonymity_metadata",
                                "file": rel,
                                "line": text[: m.start()].count("\n") + 1,
                                "detail": "non-anonymous running author header (\\shortauthors / \\authorrunning)",
                            }
                        )

                for m in HYPERS_CMD_RE.finditer(text):
                    val, _ = _extract_balanced_brace(text, m.end() - 1)
                    if val is not None:
                        for pm in re.finditer(
                            r"(?i)\b(pdfauthor|pdfcreator)\s*=\s*(?:\{([^}]*)\}|([^,}\n]*))",
                            val,
                        ):
                            meta_val = (pm.group(2) if pm.group(2) is not None else pm.group(3) or "").strip()
                            if meta_val and not _is_truly_anonymous_value(meta_val):
                                findings.append(
                                    {
                                        "severity": "blocker",
                                        "kind": "anonymity_metadata",
                                        "file": rel,
                                        "line": text[: m.start()].count("\n") + 1,
                                        "detail": f"non-anonymous PDF metadata ({pm.group(1)}) in \\hypersetup",
                                    }
                                )

                for m in PDFINFO_AUTHOR_RE.finditer(text):
                    meta_val = m.group(1).strip()
                    if meta_val and not _is_truly_anonymous_value(meta_val):
                        findings.append(
                            {
                                "severity": "blocker",
                                "kind": "anonymity_metadata",
                                "file": rel,
                                "line": text[: m.start()].count("\n") + 1,
                                "detail": "non-anonymous PDF metadata in \\pdfinfo",
                            }
                        )

                for m in THANKS_CMD_START_RE.finditer(text):
                    val, _ = _extract_balanced_brace(text, m.end() - 1)
                    if val is not None and THANKS_LEAK_RE.search(val):
                        findings.append(
                            {
                                "severity": "blocker",
                                "kind": "anonymity_acks",
                                "file": rel,
                                "line": text[: m.start()].count("\n") + 1,
                                "detail": "identifying funding/institution/acknowledgment inside \\thanks{}",
                            }
                        )

    if scanned_files == 0:
        findings.append(
            {
                "severity": "blocker",
                "kind": "empty_submission_dir",
                "file": ".",
                "line": 0,
                "detail": "no scannable submission files found in directory",
            }
        )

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
    parser.add_argument(
        "--camera-ready",
        action="store_true",
        help="Allow author/affiliation/acknowledgments while still checking secrets, paths, and placeholders.",
    )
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
