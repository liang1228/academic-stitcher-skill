#!/usr/bin/env python3
"""Summarize a Ctx2Skill self-play JSONL result."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path


PASS_TOKENS = {"yes", "true", "pass", "passed", "1"}


def _is_pass_status(value: object) -> bool:
    if isinstance(value, bool):
        return value
    return str(value).strip().lower() in PASS_TOKENS


def _safe_int(value: object, default: int = 0) -> int:
    if isinstance(value, bool):
        return int(value)
    if value is None:
        return default
    try:
        num = float(str(value).strip())
        if math.isfinite(num):
            return int(num)
    except (TypeError, ValueError):
        pass
    return default


def _is_passing_score(value: object) -> bool:
    if isinstance(value, bool):
        return value
    if value is None:
        return False
    try:
        num = float(str(value).strip())
        return math.isfinite(num) and num >= 1.0
    except (TypeError, ValueError):
        return _is_pass_status(value)


def _normalize_status_list(raw: object) -> list[object]:
    if raw is None:
        return []
    if isinstance(raw, list):
        return raw
    if isinstance(raw, (str, bool, int, float)):
        return [raw]
    return []


def _evaluate_task(result: dict) -> tuple[bool, list[int]]:
    """Return (passed, failed_1based_indices) consistently for both counts and Failed Rubrics."""
    status = _normalize_status_list(result.get("requirement_status"))
    if status:
        failed_indices = [idx + 1 for idx, item in enumerate(status) if not _is_pass_status(item)]
        return (len(failed_indices) == 0), failed_indices
    return _is_passing_score(result.get("judge_score")), []


def load_records(path: Path) -> tuple[list[dict], list[str]]:
    records: list[dict] = []
    errors: list[str] = []
    if not path.is_file():
        return records, [f"missing input: {path}"]

    text = path.read_text(encoding="utf-8-sig", errors="replace")
    if not text.strip():
        return records, ["input is empty"]

    non_json_lines: list[str] = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if not stripped:
            continue
        try:
            value = json.loads(stripped)
        except json.JSONDecodeError as exc:
            non_json_lines.append(stripped)
            errors.append(f"line {line_no}: invalid JSONL record: {exc.msg}")
            continue
        if isinstance(value, dict):
            records.append(value)
        else:
            errors.append(f"line {line_no}: record is not a JSON object")

    # Only flag credential-configuration error on non-JSON error output (never inside valid JSONL rationale text)
    if non_json_lines:
        non_json_low = "\n".join(non_json_lines).lower()
        if "please set" in non_json_low and "--api-key" in non_json_low:
            errors.append("input appears to contain a credential-configuration error rather than a completed run")

    task_count = sum(
        1
        for record in records
        for result in (record.get("task_results") if isinstance(record.get("task_results"), list) else [])
        if isinstance(result, dict)
    )
    if records and task_count == 0:
        errors.append("run contains zero task results")

    return records, errors


def _short(value: object, width: int = 120) -> str:
    """CJK-safe text truncation (does not collapse spaceless text to '...')."""
    cleaned = " ".join(str(value).split())
    if len(cleaned) <= width:
        return cleaned
    if width <= 3:
        return "." * width
    return cleaned[: width - 3].rstrip() + "..."


def _md_cell(value: object, width: int = 120) -> str:
    return _short(value, width=width).replace("|", "\\|")


def summarize(records: list[dict], errors: list[str]) -> str:
    contexts = sorted({str(r.get("context_id", "unknown")) for r in records})
    task_results: list[tuple[dict, dict]] = []
    proposed: list[tuple[str, dict]] = []

    for record in records:
        raw_tr = record.get("task_results")
        if isinstance(raw_tr, list):
            for result in raw_tr:
                if isinstance(result, dict):
                    task_results.append((record, result))
        for key in ("proposed_reasoner_skill", "proposed_challenger_skill"):
            value = record.get(key)
            if isinstance(value, dict) and value:
                proposed.append((key, value))

    total_tasks = len(task_results)
    failed_tasks = 0
    failed_checks = 0
    failed_api = sum(_safe_int(r.get("failed_api"), 0) for r in records)
    passed_tasks = 0

    failed_rows: list[str] = []
    for record, result in task_results:
        passed, failed_indices = _evaluate_task(result)
        failed_checks += len(failed_indices)
        if passed:
            passed_tasks += 1
            continue
        failed_tasks += 1
        rubrics = result.get("rubrics") if isinstance(result.get("rubrics"), list) else []
        failed_text = "; ".join(_md_cell(rubrics[idx - 1], 90) for idx in failed_indices if idx - 1 < len(rubrics))
        failed_rows.append(
            "| "
            + " | ".join(
                [
                    _md_cell(record.get("context_id", "unknown"), 60),
                    _md_cell(record.get("iteration", result.get("iteration", "")), 20),
                    _md_cell(result.get("task_idx", ""), 20),
                    ", ".join(map(str, failed_indices)) or "score",
                    failed_text or _md_cell(result.get("judge_rationale", ""), 90),
                ]
            )
            + " |"
        )

    if errors:
        run_status = "not completed" if not records or total_tasks == 0 else "completed with warnings"
    elif failed_tasks or failed_api:
        run_status = "completed with failures"
    else:
        run_status = "completed"

    lines = [
        "# Ctx2Skill Run Summary",
        "",
        f"- Run status: {run_status}",
        f"- Records: {len(records)}",
        f"- Contexts: {', '.join(contexts) if contexts else 'none'}",
        f"- Total tasks: {total_tasks}",
        f"- Passed tasks: {passed_tasks}",
        f"- Failed tasks: {failed_tasks}",
        f"- Failed checks: {failed_checks}",
        f"- Failed API calls: {failed_api}",
    ]

    if errors:
        lines.extend(["", "## Warnings"])
        for error in errors:
            lines.append(f"- {error}")

    if failed_rows:
        lines.extend(
            [
                "",
                "## Failed Rubrics",
                "",
                "| Context | Iteration | Task | Failed checks | Rubric text |",
                "| --- | ---: | ---: | --- | --- |",
            ]
        )
        lines.extend(failed_rows)

    rationale_rows: list[str] = []
    for record, result in task_results:
        rationale = result.get("judge_rationale")
        if rationale:
            rationale_rows.append(
                "| "
                + " | ".join(
                    [
                        _md_cell(record.get("context_id", "unknown"), 60),
                        _md_cell(result.get("task_idx", ""), 20),
                        _md_cell(rationale, 180),
                    ]
                )
                + " |"
            )

    if rationale_rows:
        lines.extend(
            [
                "",
                "## Judge Rationales",
                "",
                "| Context | Task | Rationale |",
                "| --- | ---: | --- |",
            ]
        )
        lines.extend(rationale_rows)

    if proposed:
        lines.extend(["", "## Proposed Skills"])
        for kind, value in proposed:
            name = value.get("skill_name") or value.get("target_skill") or "unnamed"
            desc = value.get("skill_description") or value.get("description") or ""
            analysis = value.get("analysis") or value.get("justification") or ""
            lines.extend(
                [
                    "",
                    f"- Kind: {kind}",
                    f"- Name: {name}",
                    f"- Description: {_short(desc, 180)}",
                    f"- Rationale: {_short(analysis, 240)}",
                ]
            )

    lines.extend(
        [
            "",
            "## Replay Leads",
            "",
            "- Convert repeated failed checks into one bounded skill edit.",
            "- Re-run a hard task that failed and one easy task that should not change.",
            "- Mark model-dependent checks as not run when the run output is missing or only contains warnings.",
        ]
    )
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Summarize Ctx2Skill self-play JSONL results.")
    parser.add_argument("--input", required=True, help="Ctx2Skill self-play JSONL output path.")
    parser.add_argument("--output", help="Optional Markdown summary path.")
    parser.add_argument("--fail-on-warning", action="store_true", help="Exit nonzero when warnings are present.")
    args = parser.parse_args(argv)

    records, errors = load_records(Path(args.input))
    summary = summarize(records, errors)

    if args.output:
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(summary, encoding="utf-8")
        print(f"Wrote {output}")
    else:
        print(summary, end="")

    clean_run = "- Run status: completed\n" in summary
    return 1 if args.fail_on_warning and (errors or not clean_run) else 0


if __name__ == "__main__":
    raise SystemExit(main())
