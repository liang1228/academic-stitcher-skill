#!/usr/bin/env python3
"""Run a guarded local Ctx2Skill self-play pass for this skill."""

from __future__ import annotations

import argparse
import os
import re
import shlex
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from build_ctx2skill_input import main as build_input_main
from summarize_ctx2skill_run import load_records, summarize


DEFAULT_ROOT = Path(__file__).resolve().parents[1]

GENERIC_SECRET_PATTERNS = [
    re.compile(r"(?i)(authorization\s*[:=]\s*bearer\s+)[^\s,;'\"}\]]+"),
    re.compile(r"(?i)(\bbearer\s+)[^\s,;'\"}\]]+"),
    re.compile(r"(?i)((?:api[-_]?key|access[-_]?token|secret[-_]?key)\s*[:=]\s*)[^\s,;'\"}\]]+"),
    re.compile(r"(?i)(https?://)([^:@/\s]+):([^@/\s]+)@"),
    re.compile(r"(?<![A-Za-z0-9_-])(?i:sk-[A-Za-z0-9_-]{16,})"),
    re.compile(r"(?<![A-Za-z0-9_])gh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(r"(?<![A-Za-z0-9_])github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"(?<![A-Za-z0-9_])hf_[A-Za-z0-9]{20,}"),
    re.compile(r"(?<![A-Za-z0-9_])AIza[0-9A-Za-z_-]{35}"),
    re.compile(r"(?<![A-Za-z0-9_])AKIA[0-9A-Z]{16}"),
]


def _timestamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def sanitize_context_id(raw: str) -> str:
    """Sanitize context_id for safe cross-platform filenames (Windows/POSIX)."""
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "_", raw.strip())
    cleaned = re.sub(r"\.{2,}", "_", cleaned)
    cleaned = cleaned.strip("._-")
    return cleaned or "context"


def redact_url(url: str) -> str:
    """Strip embedded userinfo and sensitive query params from a URL for safe logging."""
    try:
        parts = urlsplit(url)
    except ValueError:
        return "<redacted-url>"
    netloc = parts.netloc
    if "@" in netloc:
        _, hostport = netloc.rsplit("@", 1)
        netloc = f"<redacted>@{hostport}"
    query = re.sub(r"(?i)((?:api[-_]?key|key|token|secret)=)[^&]+", r"\1<redacted>", parts.query)
    return urlunsplit((parts.scheme, netloc, parts.path, query, parts.fragment))


def redact_secrets(text: str, explicit_secrets: list[str] | None = None) -> str:
    """Redact explicit secret values, URL credentials, Bearer headers, and common API tokens."""
    out = text
    for secret in explicit_secrets or []:
        if secret and len(secret) >= 4:
            out = out.replace(secret, "<redacted>")
    out = GENERIC_SECRET_PATTERNS[0].sub(r"\1<redacted>", out)
    out = GENERIC_SECRET_PATTERNS[1].sub(r"\1<redacted>", out)
    out = GENERIC_SECRET_PATTERNS[2].sub(r"\1<redacted>", out)
    out = GENERIC_SECRET_PATTERNS[3].sub(r"\1<redacted>@", out)
    for pat in GENERIC_SECRET_PATTERNS[4:]:
        out = pat.sub("<redacted>", out)
    return out


def _write_summary(input_path: Path, output_path: Path) -> tuple[str, list[str]]:
    records, errors = load_records(input_path)
    text = summarize(records, errors)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")
    return text, errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build input, run Ctx2Skill self-play, and summarize the result.")
    parser.add_argument(
        "--root",
        default=str(DEFAULT_ROOT),
        help="Skill repository root. Defaults to the skill directory containing this script.",
    )
    parser.add_argument("--work-dir", required=True, help="Local output directory for generated inputs, runs, logs, and summaries.")
    parser.add_argument("--context-id", default="academic-stitcher-core", help="Ctx2Skill context_id.")
    parser.add_argument("--selfplay-cmd", default="ctx2skill-selfplay", help="Ctx2Skill self-play command.")
    parser.add_argument("--api-key-env", default="OPENAI_API_KEY", help="Environment variable that holds the API key.")
    parser.add_argument("--base-url-env", default="OPENAI_BASE_URL", help="Optional environment variable that holds the API base URL.")
    parser.add_argument("--model", default=os.getenv("OPENAI_MODEL"), help="Model name for all Ctx2Skill roles. Defaults to OPENAI_MODEL.")
    parser.add_argument("--challenger-model", help="Model name for the challenger role.")
    parser.add_argument("--reasoner-model", help="Model name for the reasoner role.")
    parser.add_argument("--judge-model", help="Model name for the judge role.")
    parser.add_argument("--proposer-model", help="Model name for the proposer role.")
    parser.add_argument("--generator-model", help="Model name for the generator role.")
    parser.add_argument("--max-samples", type=int, default=1)
    parser.add_argument("--num-iterations", type=int, default=1)
    parser.add_argument("--num-tasks", type=int, default=1)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--timeout", type=float, default=600.0, help="Subprocess timeout in seconds (must be > 0).")
    parser.add_argument("--skip-skill-selection", action="store_true")
    parser.add_argument("--allow-missing-key", action="store_true", help="Build input and summary but return success when the API key is missing.")
    args = parser.parse_args(argv)

    if args.timeout <= 0:
        print(f"Invalid --timeout value: {args.timeout} (must be > 0)", file=sys.stderr)
        return 2

    root = Path(args.root).resolve()
    work_dir = Path(args.work_dir).resolve()
    stamp = _timestamp()
    safe_context = sanitize_context_id(args.context_id)
    input_path = work_dir / "inputs" / f"{safe_context}_{stamp}.jsonl"
    run_path = work_dir / "runs" / f"{safe_context}_{stamp}.jsonl"
    skills_dir = work_dir / "skills" / f"{safe_context}_{stamp}"
    log_path = work_dir / "logs" / f"{safe_context}_{stamp}.log"
    summary_path = work_dir / "summaries" / f"{safe_context}_{stamp}.md"

    build_rc = build_input_main(
        [
            "--root",
            str(root),
            "--output",
            str(input_path),
            "--context-id",
            args.context_id,
        ]
    )
    if build_rc != 0:
        return build_rc

    api_key_value = (os.getenv(args.api_key_env) or "").strip()
    api_key_present = bool(api_key_value)
    base_url = (os.getenv(args.base_url_env) or "").strip() or None
    if not api_key_present:
        warning = (
            "# Ctx2Skill Run Summary\n\n"
            "- Run status: not completed\n"
            "- Records: 0\n"
            "- Contexts: none\n"
            "- Total tasks: 0\n"
            "- Passed tasks: 0\n"
            "- Failed tasks: 0\n"
            "- Failed checks: 0\n"
            "- Failed API calls: 0\n\n"
            "## Warnings\n"
            f"- missing API key environment variable: {args.api_key_env}\n\n"
            "## Generated Artifacts\n"
            f"- Input: {input_path}\n"
            f"- Intended run output: {run_path}\n"
            f"- Intended log: {log_path}\n"
        )
        summary_path.parent.mkdir(parents=True, exist_ok=True)
        summary_path.write_text(warning, encoding="utf-8")
        print(f"Wrote {summary_path}")
        print(f"Missing API key environment variable: {args.api_key_env}", file=sys.stderr)
        return 0 if args.allow_missing_key else 2

    explicit_secrets: list[str] = [api_key_value]
    if base_url:
        try:
            parsed_url = urlsplit(base_url)
            if parsed_url.password:
                explicit_secrets.append(parsed_url.password)
        except ValueError:
            pass

    selfplay_cmd = shutil.which(args.selfplay_cmd) or args.selfplay_cmd
    command_prefix = [sys.executable, "-B", selfplay_cmd] if str(selfplay_cmd).lower().endswith(".py") else [selfplay_cmd]
    command = command_prefix + [
        "--input",
        str(input_path),
        "--output",
        str(run_path),
        "--skills-dir",
        str(skills_dir),
        "--max-samples",
        str(args.max_samples),
        "--num-iterations",
        str(args.num_iterations),
        "--num-tasks",
        str(args.num_tasks),
        "--workers",
        str(args.workers),
    ]
    logged_command = list(command)
    if base_url:
        command.extend(["--base-url", base_url])
        logged_command.extend(["--base-url", redact_url(base_url)])
    model_flags = [
        ("--challenger-model", args.challenger_model or args.model),
        ("--reasoner-model", args.reasoner_model or args.model),
        ("--judge-model", args.judge_model or args.model),
        ("--proposer-model", args.proposer_model or args.model),
        ("--generator-model", args.generator_model or args.model),
    ]
    for flag, value in model_flags:
        if value:
            command.extend([flag, value])
            logged_command.extend([flag, value])
    if args.skip_skill_selection:
        command.append("--skip-skill-selection")
        logged_command.append("--skip-skill-selection")

    log_path.parent.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env.setdefault("PYTHONUTF8", "1")
    env.setdefault("PYTHONIOENCODING", "utf-8")
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    # Forward credentials via environment only so secrets never appear in command logs.
    env["OPENAI_API_KEY"] = api_key_value
    if base_url:
        env["OPENAI_BASE_URL"] = base_url

    formatted_cmd = redact_secrets(shlex.join(logged_command), explicit_secrets)
    try:
        completed = subprocess.run(
            command,
            cwd=str(root),
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=args.timeout,
        )
    except (FileNotFoundError, PermissionError, OSError, subprocess.TimeoutExpired) as exc:
        err_kind = "timeout" if isinstance(exc, subprocess.TimeoutExpired) else "exec-error"
        log_text = [
            "command: " + formatted_cmd,
            f"returncode: {err_kind}",
            "",
            "## stdout",
            redact_secrets(getattr(exc, "stdout", "") or "", explicit_secrets),
            "",
            "## stderr",
            redact_secrets(str(exc), explicit_secrets),
        ]
        log_path.write_text("\n".join(log_text), encoding="utf-8")
        summary_text, _summary_errors = _write_summary(run_path, summary_path)
        print(f"Wrote {summary_path}")
        print(summary_text, end="")
        return 1

    redacted_stdout = redact_secrets(completed.stdout, explicit_secrets)
    redacted_stderr = redact_secrets(completed.stderr, explicit_secrets)
    log_text = [
        "command: " + formatted_cmd,
        f"returncode: {completed.returncode}",
        "",
        "## stdout",
        redacted_stdout,
        "",
        "## stderr",
        redacted_stderr,
    ]
    log_path.write_text("\n".join(log_text), encoding="utf-8")

    summary_text, summary_errors = _write_summary(run_path, summary_path)
    print(f"Wrote {summary_path}")
    print(summary_text, end="")

    stdout_lower = redacted_stdout.lower()
    stderr_lower = redacted_stderr.lower()
    credential_error = "please set" in stdout_lower + stderr_lower and "--api-key" in stdout_lower + stderr_lower
    clean_run = "- Run status: completed\n" in summary_text
    if completed.returncode != 0 or credential_error or summary_errors or not run_path.exists() or not clean_run:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
