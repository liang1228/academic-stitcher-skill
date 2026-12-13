#!/usr/bin/env python3
"""Deterministic numerical claim-to-log verification for academic papers.

Verifies that every claimed metric value exists in the cited raw result artifact
(JSON, JSONL, CSV, TSV, or plain log) inside the project root, catching hallucinated
or silently rounded paper numbers with zero model calls.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import re
import sys
from pathlib import Path
from typing import Any


# Mask ISO dates/timestamps, clock times, and semantic versions before plain-text number extraction.
ISO_DATE_RE = re.compile(
    r"\b\d{4}-\d{2}-\d{2}(?:[T\s]\d{2}:\d{2}(?::\d{2}(?:\.\d+)?)?(?:Z|[+-]\d{2}:?\d{2})?)?\b"
)
CLOCK_TIME_RE = re.compile(r"\b\d{1,2}:\d{2}:\d{2}(?:\.\d+)?\b")
SEMVER_RE = re.compile(r"\bv?\d+\.\d+\.\d+(?:[.-][A-Za-z0-9]+)*\b")

# LaTeX or Unicode scientific notation like 1.2 \times 10^{-3} or 1.2 × 10^-3
LATEX_SCI_RE = re.compile(
    r"(?<![A-Za-z0-9_.])"
    r"([-+]?\d+(?:,\d{3})*(?:\.\d+)?)\s*(?:\\times|×)\s*10\^\{?\s*([-+]?\d+)\s*\}?"
    r"(?![A-Za-z0-9_.])"
)

# Strict bounded numeric token (supports optional thousands grouping and scientific notation).
# Rejects digits glued to letters/underscores/dots (e.g. checkpoint_88.pt, v2, p99, sha9421).
BOUNDED_NUM_RE = re.compile(
    r"(?<![A-Za-z0-9_.])"
    r"([-+]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:[eE][-+]?\d+)?)"
    r"(?![A-Za-z0-9_.])"
)

# Mean +/- Std separator patterns: ±, \pm, +/-
PM_SPLIT_RE = re.compile(r"\s*(?:\\pm|±|\+/-)\s*")

# Plain-text key=value or key: value pattern for optional key binding
KV_SEP_RE_CACHE: dict[str, re.Pattern[str]] = {}


def resolve_safe_path(root: Path, rel_path: str) -> Path | None:
    """Resolve rel_path strictly inside root, blocking symlinks at every path component."""
    if not rel_path or "\x00" in rel_path:
        return None
    candidate = Path(rel_path)
    if candidate.is_absolute() or candidate.drive or candidate.root:
        return None
    cur = root
    for part in candidate.parts:
        if part in ("", "."):
            continue
        if part == "..":
            return None
        cur = cur / part
        if cur.is_symlink():
            return None
    resolved = cur.resolve()
    try:
        resolved.relative_to(root)
    except ValueError:
        return None
    if not resolved.is_file():
        return None
    return resolved


def _clean_text_for_number_scan(text: str) -> str:
    cleaned = ISO_DATE_RE.sub(" ", text)
    cleaned = CLOCK_TIME_RE.sub(" ", cleaned)
    cleaned = SEMVER_RE.sub(" ", cleaned)
    return cleaned


def extract_numbers_from_text(text: str, out: list[float]) -> None:
    """Extract bounded numbers from free text, excluding dates, timestamps, versions, and identifiers."""
    cleaned = _clean_text_for_number_scan(text)

    # First extract explicit LaTeX/Unicode scientific notation and mask them so parts are not double-counted
    def _replace_sci(m: re.Match[str]) -> str:
        try:
            mantissa = float(m.group(1).replace(",", ""))
            exp = int(m.group(2))
            val = mantissa * (10.0 ** exp)
            if math.isfinite(val):
                out.append(val)
        except (ValueError, OverflowError):
            pass
        return " "

    cleaned = LATEX_SCI_RE.sub(_replace_sci, cleaned)

    for m in BOUNDED_NUM_RE.finditer(cleaned):
        raw = m.group(1)
        start = m.start(1)
        # If leading '-' is glued to an immediately preceding identifier/digit (e.g. foo-21), skip the sign/token
        if raw.startswith(("-", "+")) and start > 0 and cleaned[start - 1] in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_":
            continue
        try:
            val = float(raw.replace(",", ""))
            if math.isfinite(val):
                out.append(val)
        except ValueError:
            pass


def extract_numbers_from_obj(obj: object, out: list[float]) -> None:
    if isinstance(obj, bool) or obj is None:
        return
    if isinstance(obj, (int, float)) and math.isfinite(obj):
        out.append(float(obj))
    elif isinstance(obj, dict):
        for v in obj.values():
            extract_numbers_from_obj(v, out)
    elif isinstance(obj, list):
        for item in obj:
            extract_numbers_from_obj(item, out)
    elif isinstance(obj, str):
        extract_numbers_from_text(obj, out)


def load_source_artifact(path: Path) -> dict[str, Any]:
    """Load raw text plus structured representation for JSON, JSONL, CSV, TSV, or plain logs."""
    raw_text = path.read_text(encoding="utf-8-sig", errors="replace")
    suffix = path.suffix.lower()
    artifact: dict[str, Any] = {
        "kind": "text",
        "raw_text": raw_text,
        "data": None,
        "rows": None,
        "all_numbers": [],
    }

    if suffix == ".json":
        try:
            data = json.loads(raw_text)
            artifact["kind"] = "json"
            artifact["data"] = data
            extract_numbers_from_obj(data, artifact["all_numbers"])
            return artifact
        except json.JSONDecodeError:
            pass
    elif suffix == ".jsonl":
        records: list[Any] = []
        for line in raw_text.splitlines():
            s = line.strip()
            if not s:
                continue
            try:
                records.append(json.loads(s))
            except json.JSONDecodeError:
                pass
        if records:
            artifact["kind"] = "jsonl"
            artifact["data"] = records
            extract_numbers_from_obj(records, artifact["all_numbers"])
            return artifact
    elif suffix in {".csv", ".tsv"}:
        delim = "\t" if suffix == ".tsv" else ","
        lines = raw_text.splitlines()
        raw_rows = list(csv.reader(lines, delimiter=delim))
        artifact["kind"] = "csv"
        artifact["rows"] = raw_rows
        if raw_rows:
            headers = [h.strip() for h in raw_rows[0]]
            dict_rows: list[dict[str, str]] = []
            for row in raw_rows[1:]:
                if not any(cell.strip() for cell in row):
                    continue
                rec = {headers[i]: row[i] for i in range(min(len(headers), len(row)))}
                dict_rows.append(rec)
            artifact["data"] = dict_rows
        for row in raw_rows:
            for cell in row:
                extract_numbers_from_text(cell, artifact["all_numbers"])
        return artifact

    extract_numbers_from_text(raw_text, artifact["all_numbers"])
    return artifact


def _row_matches_filter(record: dict[str, Any], row_filter: dict[str, Any]) -> bool:
    for fk, fv in row_filter.items():
        if fk not in record:
            return False
        actual = record[fk]
        if actual == fv:
            continue
        if str(actual).strip() == str(fv).strip():
            continue
        # Numeric equivalence (e.g. "100" vs 100)
        try:
            if not isinstance(actual, bool) and not isinstance(fv, bool):
                if float(str(actual).strip()) == float(str(fv).strip()):
                    continue
        except ValueError:
            pass
        return False
    return True


def _extract_by_json_path(obj: Any, path_expr: str) -> list[Any]:
    """Resolve simple dotted/indexed paths like 'metrics.acc', '$.runs[0].f1', 'epochs[-1].val_acc'."""
    expr = path_expr.strip()
    if expr.startswith("$."):
        expr = expr[2:]
    elif expr.startswith("$"):
        expr = expr[1:]
    if not expr:
        return [obj]

    tokens = re.findall(r"[^.\[\]]+|\[\s*-?\d+\s*\]", expr)
    current: list[Any] = [obj]
    for tok in tokens:
        next_items: list[Any] = []
        if tok.startswith("[") and tok.endswith("]"):
            idx = int(tok[1:-1].strip())
            for item in current:
                if isinstance(item, list) and -len(item) <= idx < len(item):
                    next_items.append(item[idx])
        else:
            for item in current:
                if isinstance(item, dict) and tok in item:
                    next_items.append(item[tok])
        current = next_items
        if not current:
            break
    return current


def _collect_key_values(obj: Any, target_key: str, out: list[Any]) -> None:
    if isinstance(obj, dict):
        if target_key in obj:
            out.append(obj[target_key])
        for v in obj.values():
            _collect_key_values(v, target_key, out)
    elif isinstance(obj, list):
        for item in obj:
            _collect_key_values(item, target_key, out)


def _extract_kv_from_text(raw_text: str, key: str, row_filter: dict[str, Any] | None) -> list[float]:
    pat = KV_SEP_RE_CACHE.get(key)
    if pat is None:
        pat = re.compile(rf"(?<![A-Za-z0-9_]){re.escape(key)}\s*[:=]\s*([^\s,;|]+)")
        KV_SEP_RE_CACHE[key] = pat
    nums: list[float] = []
    for line in raw_text.splitlines():
        if row_filter:
            ok_line = True
            for fk, fv in row_filter.items():
                if not re.search(rf"(?<![A-Za-z0-9_]){re.escape(str(fk))}\s*[:=]\s*{re.escape(str(fv))}(?![A-Za-z0-9_.])", line):
                    ok_line = False
                    break
            if not ok_line:
                continue
        for m in pat.finditer(line):
            extract_numbers_from_text(m.group(1), nums)
    return nums


def select_candidate_numbers(
    artifact: dict[str, Any],
    *,
    key: str | None = None,
    json_path: str | None = None,
    column: str | None = None,
    row_filter: dict[str, Any] | None = None,
) -> list[float]:
    """Select candidate numbers respecting optional structured bindings."""
    has_selector = any(x is not None for x in (key, json_path, column, row_filter))
    if not has_selector:
        return artifact["all_numbers"]

    kind = artifact["kind"]
    nums: list[float] = []

    if kind in {"json", "jsonl"}:
        data = artifact["data"]
        targets: list[Any]
        if isinstance(data, list):
            if row_filter:
                targets = [r for r in data if isinstance(r, dict) and _row_matches_filter(r, row_filter)]
            else:
                targets = data
        elif isinstance(data, dict):
            if row_filter and not _row_matches_filter(data, row_filter):
                targets = []
            else:
                targets = [data]
        else:
            targets = []

        if json_path:
            # First try resolving from root data if row_filter wasn't specified
            if not row_filter:
                for val in _extract_by_json_path(data, json_path):
                    extract_numbers_from_obj(val, nums)
            if not nums:
                for t in targets:
                    for val in _extract_by_json_path(t, json_path):
                        extract_numbers_from_obj(val, nums)
        elif key:
            for t in targets:
                if "." in key or "[" in key:
                    for val in _extract_by_json_path(t, key):
                        extract_numbers_from_obj(val, nums)
                else:
                    matched_vals: list[Any] = []
                    _collect_key_values(t, key, matched_vals)
                    for val in matched_vals:
                        extract_numbers_from_obj(val, nums)
        elif column:
            for t in targets:
                matched_vals = []
                _collect_key_values(t, column, matched_vals)
                for val in matched_vals:
                    extract_numbers_from_obj(val, nums)
        else:
            for t in targets:
                extract_numbers_from_obj(t, nums)
        return nums

    if kind == "csv":
        dict_rows: list[dict[str, str]] = artifact.get("data") or []
        filtered = [r for r in dict_rows if _row_matches_filter(r, row_filter)] if row_filter else dict_rows
        col = column or key
        for r in filtered:
            if col is not None:
                if col in r:
                    extract_numbers_from_text(r[col], nums)
            else:
                for v in r.values():
                    extract_numbers_from_text(v, nums)
        return nums

    # Plain-text fallback with optional key and/or row_filter
    target_key = key or column or json_path
    if target_key:
        return _extract_kv_from_text(artifact["raw_text"], target_key, row_filter)
    if row_filter:
        for line in artifact["raw_text"].splitlines():
            if all(
                re.search(rf"(?<![A-Za-z0-9_]){re.escape(str(fk))}\s*[:=]\s*{re.escape(str(fv))}(?![A-Za-z0-9_.])", line)
                for fk, fv in row_filter.items()
            ):
                extract_numbers_from_text(line, nums)
        return nums
    return artifact["all_numbers"]


def _parse_single_number(raw: str) -> tuple[float | None, bool]:
    s = raw.strip()
    if s.startswith("$") and s.endswith("$") and len(s) >= 2:
        s = s[1:-1].strip()
    is_pct = False
    if s.endswith(r"\%"):
        is_pct = True
        s = s[:-2].strip()
    elif s.endswith("%"):
        is_pct = True
        s = s[:-1].strip()

    # Check LaTeX/Unicode scientific notation e.g. 1.2 \times 10^{-3}
    sci_m = re.fullmatch(
        r"([-+]?\d+(?:,\d{3})*(?:\.\d+)?)\s*(?:\\times|×)\s*10\^\{?\s*([-+]?\d+)\s*\}?",
        s,
    )
    if sci_m:
        try:
            val = float(sci_m.group(1).replace(",", "")) * (10.0 ** int(sci_m.group(2)))
            return (val if math.isfinite(val) else None), is_pct
        except (ValueError, OverflowError):
            return None, False

    # Strip valid thousands separators (e.g. 1,234,567.89)
    if re.fullmatch(r"[-+]?\d{1,3}(?:,\d{3})+(?:\.\d+)?", s):
        s = s.replace(",", "")

    try:
        val = float(s)
        return (val if math.isfinite(val) else None), is_pct
    except ValueError:
        return None, False


def parse_claimed_components(value: object) -> list[tuple[float, bool]] | None:
    """Parse a claimed value into 1 component (scalar) or 2 components (mean ± std)."""
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, (int, float)):
        if not math.isfinite(value):
            return None
        return [(float(value), False)]
    if not isinstance(value, str):
        return None

    s = value.strip()
    if not s:
        return None
    if s.startswith("$") and s.endswith("$") and len(s) >= 2:
        s = s[1:-1].strip()

    parts = PM_SPLIT_RE.split(s)
    if len(parts) == 2:
        # Handle trailing % on whole expression like "(85.4 ± 0.3)%" or "85.4 ± 0.3%"
        p0, p1 = parts[0].strip().lstrip("("), parts[1].strip()
        trailing_group_pct = p1.endswith(")%") or p1.endswith(r")\%")
        if trailing_group_pct:
            p1 = re.sub(r"\)\\?%$", "", p1).strip()
            n0, _ = _parse_single_number(p0)
            n1, _ = _parse_single_number(p1)
            if n0 is None or n1 is None:
                return None
            return [(n0, True), (n1, True)]
        n0, pct0 = _parse_single_number(p0)
        n1, pct1 = _parse_single_number(p1)
        if n0 is None or n1 is None:
            return None
        return [(n0, pct0), (n1, pct1 or pct0)]
    if len(parts) > 2:
        return None

    num, is_pct = _parse_single_number(s)
    if num is None:
        return None
    return [(num, is_pct)]


def _parse_tolerance(item: dict[str, Any], default_tol: float) -> tuple[float | None, bool]:
    """Return (tolerance, is_explicit). Missing -> default_tol; None -> 0.0; invalid -> None."""
    if "tolerance" not in item:
        return default_tol, False
    raw = item["tolerance"]
    if raw is None:
        return 0.0, True
    if isinstance(raw, bool):
        return None, True
    try:
        tol = float(raw)
    except (TypeError, ValueError):
        return None, True
    if not math.isfinite(tol) or tol < 0.0:
        return None, True
    return tol, True


def _match_component(
    num: float,
    is_pct: bool,
    numbers: list[float],
    tol: float,
    explicit_tol: bool,
) -> str | None:
    def eff_tol(target: float, base_tol: float) -> float:
        # For default absolute tol=1e-6 on tiny numbers (< 1e-3), cap at 0.1% relative error
        # so 1e-7 never spuriously matches 9e-7.
        if not explicit_tol and 0.0 < abs(target) < 1e-3:
            return min(base_tol, abs(target) * 1e-3)
        return base_tol

    t_direct = eff_tol(num, tol)
    if any(abs(found - num) <= t_direct for found in numbers):
        return "numeric_exact" if any(found == num for found in numbers) else "numeric_tolerance"

    if is_pct:
        ratio_target = num / 100.0
        # Scale percentage-point tolerance by /100 when comparing against [0, 1] ratios!
        ratio_tol = eff_tol(ratio_target, tol / 100.0)
        if any(abs(found - ratio_target) <= ratio_tol for found in numbers):
            return "numeric_pct_ratio"

    return None


def verify_claims(root: Path, claims: list[dict], default_tol: float = 1e-6) -> dict[str, object]:
    results: list[dict[str, object]] = []
    summary = {"verified": 0, "value_not_found": 0, "path_missing": 0, "invalid_claim": 0}
    cache: dict[Path, dict[str, Any]] = {}

    for idx, item in enumerate(claims):
        if not isinstance(item, dict):
            summary["invalid_claim"] += 1
            results.append({"id": f"item_{idx}", "status": "invalid_claim", "detail": "claim is not an object"})
            continue

        cid = str(item.get("id") or f"claim_{idx + 1}")
        source = str(item.get("source") or "").strip()
        value = item.get("value")

        tol, explicit_tol = _parse_tolerance(item, default_tol)
        if tol is None:
            summary["invalid_claim"] += 1
            results.append(
                {
                    "id": cid,
                    "source": source,
                    "value": value,
                    "status": "invalid_claim",
                    "detail": "tolerance must be a finite non-negative number or null",
                }
            )
            continue

        components = parse_claimed_components(value)
        if not source or components is None:
            summary["invalid_claim"] += 1
            results.append(
                {
                    "id": cid,
                    "source": source,
                    "value": value,
                    "status": "invalid_claim",
                    "detail": "missing source or non-numeric claim value",
                }
            )
            continue

        row_filter = item.get("row_filter")
        if row_filter is not None and not isinstance(row_filter, dict):
            summary["invalid_claim"] += 1
            results.append(
                {
                    "id": cid,
                    "source": source,
                    "value": value,
                    "status": "invalid_claim",
                    "detail": "row_filter must be an object",
                }
            )
            continue

        key = str(item["key"]).strip() if item.get("key") is not None else None
        json_path = str(item["json_path"]).strip() if item.get("json_path") is not None else None
        column = str(item["column"]).strip() if item.get("column") is not None else None

        resolved = resolve_safe_path(root, source)
        if resolved is None:
            summary["path_missing"] += 1
            results.append(
                {
                    "id": cid,
                    "source": source,
                    "value": value,
                    "status": "path_missing",
                    "detail": "source file missing, symlink, or outside project root",
                }
            )
            continue

        if resolved not in cache:
            cache[resolved] = load_source_artifact(resolved)
        artifact = cache[resolved]

        numbers = select_candidate_numbers(
            artifact,
            key=key,
            json_path=json_path,
            column=column,
            row_filter=row_filter,
        )

        modes: list[str] = []
        all_matched = True
        for comp_num, comp_pct in components:
            mode = _match_component(comp_num, comp_pct, numbers, tol, explicit_tol)
            if mode is None:
                all_matched = False
                break
            modes.append(mode)

        if all_matched:
            summary["verified"] += 1
            match_mode = modes[0] if len(modes) == 1 else "+".join(modes)
            results.append({"id": cid, "source": source, "value": value, "status": "verified", "mode": match_mode})
        else:
            summary["value_not_found"] += 1
            results.append(
                {
                    "id": cid,
                    "source": source,
                    "value": value,
                    "status": "value_not_found",
                    "detail": f"value not matched in {source} (tolerance={tol})",
                }
            )

    ok = (
        summary["value_not_found"] == 0
        and summary["path_missing"] == 0
        and summary["invalid_claim"] == 0
        and summary["verified"] > 0
    )
    return {"ok": ok, "root": str(root), "total": len(claims), "summary": summary, "results": results}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="Project root directory containing raw result files.")
    parser.add_argument(
        "--claims",
        required=True,
        help="JSON file containing a list of {id, value, source[, tolerance, key, json_path, column, row_filter]} objects.",
    )
    parser.add_argument("--tolerance", type=float, default=1e-6, help="Default numeric tolerance when exact value differs.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = parser.parse_args(argv)

    if not math.isfinite(args.tolerance) or args.tolerance < 0.0:
        print(f"Invalid --tolerance value: {args.tolerance} (must be finite and >= 0)", file=sys.stderr)
        return 2

    root = Path(args.root).resolve()
    if not root.is_dir():
        print(f"Project root directory not found: {root}", file=sys.stderr)
        return 2

    claims_path = Path(args.claims).resolve()
    if not claims_path.is_file():
        print(f"Claims file not found: {claims_path}", file=sys.stderr)
        return 2

    try:
        claims = json.loads(claims_path.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as exc:
        print(f"Invalid claims JSON: {exc}", file=sys.stderr)
        return 2
    if not isinstance(claims, list):
        print("Claims file must contain a JSON array.", file=sys.stderr)
        return 2

    payload = verify_claims(root, claims, default_tol=args.tolerance)
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        status = "PASS" if payload["ok"] else "FAIL"
        s = payload["summary"]
        print(
            f"Paper Number Verification: {status} "
            f"(verified={s['verified']}, not_found={s['value_not_found']}, "
            f"path_missing={s['path_missing']}, invalid={s['invalid_claim']})"
        )
        for item in payload["results"]:
            if item["status"] != "verified":
                print(f"  [{item['status'].upper()}] {item['id']}: {item.get('value')} @ {item.get('source')}")
    return 0 if payload["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
