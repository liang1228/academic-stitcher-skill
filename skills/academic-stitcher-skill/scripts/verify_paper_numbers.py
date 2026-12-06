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


NUM_RE = re.compile(r"[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")


def resolve_safe_path(root: Path, rel_path: str) -> Path | None:
    candidate = Path(rel_path)
    if candidate.is_absolute():
        return None
    raw = root / candidate
    if raw.is_symlink():
        return None
    resolved = raw.resolve()
    try:
        resolved.relative_to(root)
    except ValueError:
        return None
    if resolved.is_symlink() or not resolved.is_file():
        return None
    return resolved


def extract_numbers_from_obj(obj: object, out: list[float]) -> None:
    if isinstance(obj, bool):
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
        for m in NUM_RE.findall(obj):
            try:
                val = float(m)
                if math.isfinite(val):
                    out.append(val)
            except ValueError:
                pass


def load_source_payload(path: Path) -> tuple[str, list[float]]:
    raw_text = path.read_text(encoding="utf-8", errors="replace")
    numbers: list[float] = []
    suffix = path.suffix.lower()

    if suffix == ".json":
        try:
            extract_numbers_from_obj(json.loads(raw_text), numbers)
            return raw_text, numbers
        except json.JSONDecodeError:
            pass
    elif suffix == ".jsonl":
        parsed_any = False
        for line in raw_text.splitlines():
            s = line.strip()
            if not s:
                continue
            try:
                extract_numbers_from_obj(json.loads(s), numbers)
                parsed_any = True
            except json.JSONDecodeError:
                pass
        if parsed_any:
            return raw_text, numbers
    elif suffix in {".csv", ".tsv"}:
        delim = "\t" if suffix == ".tsv" else ","
        for row in csv.reader(raw_text.splitlines(), delimiter=delim):
            for cell in row:
                extract_numbers_from_obj(cell, numbers)
        return raw_text, numbers

    extract_numbers_from_obj(raw_text, numbers)
    return raw_text, numbers


def parse_claimed_number(value: object) -> tuple[float | None, bool]:
    if isinstance(value, bool):
        return None, False
    if isinstance(value, (int, float)) and math.isfinite(value):
        return float(value), False
    s = str(value).strip()
    is_pct = s.endswith("%")
    if is_pct:
        s = s[:-1].strip()
    try:
        num = float(s)
        return (num if math.isfinite(num) else None), is_pct
    except ValueError:
        return None, False


def verify_claims(root: Path, claims: list[dict], default_tol: float = 1e-6) -> dict[str, object]:
    results: list[dict[str, object]] = []
    summary = {"verified": 0, "value_not_found": 0, "path_missing": 0, "invalid_claim": 0}
    cache: dict[Path, tuple[str, list[float]]] = {}

    for idx, item in enumerate(claims):
        if not isinstance(item, dict):
            summary["invalid_claim"] += 1
            results.append({"id": f"item_{idx}", "status": "invalid_claim", "detail": "claim is not an object"})
            continue

        cid = str(item.get("id") or f"claim_{idx + 1}")
        source = str(item.get("source") or "").strip()
        value = item.get("value")
        tol = float(item.get("tolerance", default_tol))

        if not source or value is None or str(value).strip() == "":
            summary["invalid_claim"] += 1
            results.append({"id": cid, "source": source, "value": value, "status": "invalid_claim"})
            continue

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
            cache[resolved] = load_source_payload(resolved)
        raw_text, numbers = cache[resolved]

        value_str = str(value).strip()
        matched = value_str in raw_text
        match_mode = "exact_text" if matched else None

        if not matched:
            num, is_pct = parse_claimed_number(value)
            if num is not None:
                candidates = [num]
                if is_pct:
                    candidates.append(num / 100.0)
                for target in candidates:
                    if any(abs(found - target) <= tol for found in numbers):
                        matched = True
                        match_mode = "numeric_pct_ratio" if (is_pct and target != num) else "numeric_tolerance"
                        break

        if matched:
            summary["verified"] += 1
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
    parser.add_argument("--claims", required=True, help="JSON file containing a list of {id, value, source[, tolerance]} objects.")
    parser.add_argument("--tolerance", type=float, default=1e-6, help="Default numeric tolerance when exact text differs.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    claims_path = Path(args.claims).resolve()
    if not claims_path.is_file():
        print(f"Claims file not found: {claims_path}", file=sys.stderr)
        return 2

    try:
        claims = json.loads(claims_path.read_text(encoding="utf-8"))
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
