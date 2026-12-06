#!/usr/bin/env python3
"""Deterministic LaTeX citation, BibTeX metadata, and cross-reference auditor."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


CITE_RE = re.compile(
    r"\\(?:no|short|full|text|parencite|autocite|footcite|smartcite|cite[a-zA-Z]*)\*?"
    r"(?:\[[^\]]*\]){0,2}\{([^}]+)\}"
)
LABEL_RE = re.compile(r"\\label\{([^}]+)\}")
REF_RE = re.compile(r"\\(?:eq|page|auto|name|c|C)?ref\*?\{([^}]+)\}")
BIB_ENTRY_RE = re.compile(r"@([a-zA-Z]+)\s*[{(]\s*([^,\s]+)\s*,", re.MULTILINE)
FIELD_RE = re.compile(r"(?im)^\s*([a-zA-Z][a-zA-Z0-9_-]*)\s*=\s*(?:\{((?:[^{}]|\{[^{}]*\})*)\}|\"([^\"]*)\"|(\d{4}))")
PLACEHOLDER_RE = re.compile(r"(?i)\b(?:todo|tbd|placeholder|xxx|anonymous\s+author)\b")


def strip_tex_comments(text: str) -> str:
    out: list[str] = []
    in_verbatim = False
    for line in text.splitlines():
        if re.search(r"\\begin\{(?:verbatim|lstlisting|minted)\}", line):
            in_verbatim = True
        if in_verbatim:
            if re.search(r"\\end\{(?:verbatim|lstlisting|minted)\}", line):
                in_verbatim = False
            continue
        # Remove unescaped % comments
        cleaned = re.sub(r"(?<!\\)%.*$", "", line)
        out.append(cleaned)
    return "\n".join(out)


def parse_bib_file(path: Path) -> tuple[dict[str, dict[str, str]], list[str], list[str]]:
    text = path.read_text(encoding="utf-8", errors="replace")
    entries: dict[str, dict[str, str]] = {}
    duplicates: list[str] = []
    warnings: list[str] = []

    matches = list(BIB_ENTRY_RE.finditer(text))
    for idx, match in enumerate(matches):
        entry_type = match.group(1).lower()
        if entry_type in {"comment", "preamble", "string"}:
            continue
        key = match.group(2).strip()
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        chunk = text[start:end]

        if key in entries:
            duplicates.append(f"{path.name}: duplicate BibTeX key '{key}'")
            continue

        fields: dict[str, str] = {"_type": entry_type, "_file": path.name}
        for fm in FIELD_RE.finditer(chunk):
            fname = fm.group(1).lower()
            fval = (fm.group(2) or fm.group(3) or fm.group(4) or "").strip()
            fields[fname] = fval
        entries[key] = fields

        for req in ("title", "author", "year"):
            if entry_type in {"misc", "online"} and req == "author":
                continue
            if not fields.get(req):
                warnings.append(f"{path.name} [{key}]: missing required field '{req}'")
        year = fields.get("year", "")
        if year and not re.fullmatch(r"(?:19|20)\d{2}", year):
            warnings.append(f"{path.name} [{key}]: unusual year value '{year}'")
        if PLACEHOLDER_RE.search(chunk):
            warnings.append(f"{path.name} [{key}]: contains placeholder text (TODO/TBD/Anonymous)")

    return entries, duplicates, warnings


def audit_paper_dir(paper_dir: Path, include_uncited: bool = False) -> dict[str, object]:
    tex_files = sorted(p for p in paper_dir.rglob("*.tex") if ".git" not in p.parts)
    bib_files = sorted(p for p in paper_dir.rglob("*.bib") if ".git" not in p.parts)

    cited_keys: dict[str, list[str]] = {}
    labels: set[str] = set()
    refs: dict[str, list[str]] = {}

    for tf in tex_files:
        rel = tf.relative_to(paper_dir).as_posix()
        cleaned = strip_tex_comments(tf.read_text(encoding="utf-8", errors="replace"))
        for cm in CITE_RE.finditer(cleaned):
            for raw_key in cm.group(1).split(","):
                key = raw_key.strip()
                if key:
                    cited_keys.setdefault(key, []).append(rel)
        for lm in LABEL_RE.finditer(cleaned):
            labels.add(lm.group(1).strip())
        for rm in REF_RE.finditer(cleaned):
            for raw_ref in rm.group(1).split(","):
                rkey = raw_ref.strip()
                if rkey:
                    refs.setdefault(rkey, []).append(rel)

    bib_entries: dict[str, dict[str, str]] = {}
    errors: list[str] = []
    warnings: list[str] = []

    for bf in bib_files:
        parsed, dups, warns = parse_bib_file(bf)
        errors.extend(dups)
        warnings.extend(warns)
        for key, data in parsed.items():
            if key in bib_entries:
                errors.append(f"duplicate BibTeX key across files: '{key}'")
            else:
                bib_entries[key] = data

    missing_citations = sorted(k for k in cited_keys if k not in bib_entries)
    for key in missing_citations:
        files_str = ", ".join(sorted(set(cited_keys[key])))
        errors.append(f"undefined citation key '{key}' (cited in: {files_str})")

    missing_refs = sorted(k for k in refs if k not in labels)
    for key in missing_refs:
        files_str = ", ".join(sorted(set(refs[key])))
        errors.append(f"undefined label reference '{key}' (referenced in: {files_str})")

    uncited_keys = sorted(k for k in bib_entries if k not in cited_keys)
    if include_uncited:
        for key in uncited_keys:
            warnings.append(f"uncited BibTeX key: '{key}'")

    return {
        "ok": not errors,
        "paper_dir": str(paper_dir),
        "tex_files": len(tex_files),
        "bib_files": len(bib_files),
        "cited_key_count": len(cited_keys),
        "bib_entry_count": len(bib_entries),
        "uncited_key_count": len(uncited_keys),
        "missing_citations": missing_citations,
        "missing_refs": missing_refs,
        "errors": errors,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper_dir", help="Directory containing LaTeX (.tex) and BibTeX (.bib) files.")
    parser.add_argument("--include-uncited", action="store_true", help="List uncited BibTeX keys as warnings.")
    parser.add_argument("--strict-warnings", action="store_true", help="Exit nonzero when metadata warnings exist.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = parser.parse_args(argv)

    paper_dir = Path(args.paper_dir).resolve()
    if not paper_dir.is_dir():
        print(f"Paper directory not found: {paper_dir}", file=sys.stderr)
        return 2

    result = audit_paper_dir(paper_dir, include_uncited=args.include_uncited)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        status = "PASS" if result["ok"] else "FAIL"
        print(
            f"LaTeX Citation Audit: {status} "
            f"(tex={result['tex_files']}, bib={result['bib_files']}, "
            f"cited={result['cited_key_count']}, entries={result['bib_entry_count']}, "
            f"errors={len(result['errors'])}, warnings={len(result['warnings'])})"
        )
        for err in result["errors"]:
            print(f"  [ERROR] {err}")
        for warn in result["warnings"]:
            print(f"  [WARN]  {warn}")

    if not result["ok"]:
        return 1
    if args.strict_warnings and result["warnings"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
