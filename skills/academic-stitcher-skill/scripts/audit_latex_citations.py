#!/usr/bin/env python3
"""Deterministic LaTeX citation, BibTeX metadata, and cross-reference auditor."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path


# Match standard LaTeX, natbib, and BibLaTeX citation commands (case-sensitive prefix + [Cc]ite...)
# Explicitly avoids matching \text{...}, \short{...}, \full{...}, \no{...}.
CITE_CMD_RE = re.compile(
    r"\\((?:(?:[Nn]o|[Ss]hort|[Ff]ull|[Tt]ext|[Pp]aren|[Aa]uto|[Ff]oot|[Ss]mart|[Ss]uper)?[Cc]ite[a-zA-Z]*)\*?)"
)
LABEL_RE = re.compile(r"\\label(?:\[[^\]]*\])?\{([^}]+)\}")
REF_RE = re.compile(
    r"\\(?:(?:eq|page|auto|name|c|C|cpage|Cpage|v|V|f|F|sub)?ref)\*?\{([^}]+)\}"
)
REFRANGE_RE = re.compile(
    r"\\(?:[cC](?:page)?ref)range\*?\{([^}]+)\}\{([^}]+)\}"
)
HYPERREF_RE = re.compile(r"\\hyperref\[([^\]]+)\]")

MACRO_DEF_RE = re.compile(
    r"\\(?:(?:re|provide)?newcommand|DeclareRobustCommand)\*?"
)
VERBATIM_BEGIN_RE = re.compile(r"\\begin\{(verbatim|lstlisting|minted|comment)\*?\}")

PLACEHOLDER_STRONG_RE = re.compile(r"(?i)(?:\b(?:TODO|TBD|XXX|FIXME)\b|anonymous\s+author)")
PLACEHOLDER_EXACT_RE = re.compile(r"(?i)^\[?\s*placeholder(?:\s*[:\-].*)?\]?$")

VERBATIM_INLINE_RE = re.compile(r"\\(?:verb|lstinline)\*?([^a-zA-Z\s]).*?\1")


def _skip_balanced(text: str, pos: int, open_ch: str, close_ch: str) -> tuple[str | None, int]:
    """Read a balanced delimiter group starting at pos; returns (inner, next_pos)."""
    if pos >= len(text) or text[pos] != open_ch:
        return None, pos
    depth = 0
    i = pos
    n = len(text)
    while i < n:
        ch = text[i]
        if ch == "\\" and i + 1 < n:
            i += 2
            continue
        if ch == open_ch:
            depth += 1
        elif ch == close_ch:
            depth -= 1
            if depth == 0:
                return text[pos + 1 : i], i + 1
        i += 1
    return None, pos


def _strip_macro_definitions(text: str) -> str:
    """Blank out \\newcommand/\\renewcommand/\\providecommand definition bodies to avoid #1 FPs."""
    out: list[str] = []
    pos = 0
    n = len(text)
    for m in MACRO_DEF_RE.finditer(text):
        if m.start() < pos:
            continue
        out.append(text[pos : m.start()])
        i = m.end()
        while i < n and text[i].isspace():
            i += 1
        # Command name: either {\cmd} or \cmd
        if i < n and text[i] == "{":
            _, i = _skip_balanced(text, i, "{", "}")
        elif i < n and text[i] == "\\":
            i += 1
            while i < n and text[i].isalpha():
                i += 1
        # Optional [nargs] and [default]
        for _ in range(2):
            j = i
            while j < n and text[j].isspace():
                j += 1
            if j < n and text[j] == "[":
                inner, next_i = _skip_balanced(text, j, "[", "]")
                if inner is not None:
                    i = next_i
                    continue
            break
        # Mandatory replacement body {...}
        while i < n and text[i].isspace():
            i += 1
        if i < n and text[i] == "{":
            inner, next_i = _skip_balanced(text, i, "{", "}")
            if inner is not None:
                # Preserve newlines for line-number stability
                out.append("\n" * text[m.start() : next_i].count("\n"))
                pos = next_i
                continue
        out.append(text[m.start() : m.end()])
        pos = m.end()
    out.append(text[pos:])
    return "".join(out)


def _strip_tex_line_comment(line: str) -> str:
    """Remove TeX comment starting at the first % preceded by an even number of backslashes."""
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
    """Strip TeX comments and verbatim/comment environments safely.

    Strips line comments BEFORE checking for \\begin{verbatim} so a commented
    '% \\begin{verbatim}' never swallows the rest of the file.
    """
    out: list[str] = []
    verbatim_env: str | None = None
    for line in text.splitlines():
        if verbatim_env is not None:
            end_re = re.compile(rf"\\end\{{{re.escape(verbatim_env)}\*?\}}")
            em = end_re.search(line)
            if em:
                remainder = _strip_tex_line_comment(line[em.end() :])
                verbatim_env = None
                out.append(VERBATIM_INLINE_RE.sub("", remainder))
            else:
                out.append("")
            continue

        cleaned = _strip_tex_line_comment(line)
        bm = VERBATIM_BEGIN_RE.search(cleaned)
        if bm:
            env = bm.group(1)
            before = cleaned[: bm.start()]
            after = cleaned[bm.end() :]
            end_re = re.compile(rf"\\end\{{{re.escape(env)}\*?\}}")
            em = end_re.search(after)
            if em:
                cleaned = before + after[em.end() :]
                out.append(VERBATIM_INLINE_RE.sub("", cleaned))
            else:
                verbatim_env = env
                out.append(VERBATIM_INLINE_RE.sub("", before))
            continue

        out.append(VERBATIM_INLINE_RE.sub("", cleaned))
    return _strip_macro_definitions("\n".join(out))


def extract_citations(cleaned_tex: str) -> list[str]:
    """Extract citation keys from cleaned TeX, supporting multi-args and plural multicite commands."""
    keys: list[str] = []
    n = len(cleaned_tex)
    pos = 0
    while pos < n:
        m = CITE_CMD_RE.search(cleaned_tex, pos)
        if not m:
            break
        cmd = m.group(1)
        cmd_lower = cmd.rstrip("*").lower()
        is_plural = cmd_lower.endswith("cites")
        is_nocite = cmd_lower == "nocite"
        i = m.end()

        # Skip whitespace between command and arguments
        def skip_ws(idx: int) -> int:
            while idx < n and cleaned_tex[idx].isspace():
                idx += 1
            return idx

        # Plural biblatex multicites may have up to two global (pre)(post) args
        if is_plural:
            for _ in range(2):
                j = skip_ws(i)
                if j < n and cleaned_tex[j] == "(":
                    inner, next_i = _skip_balanced(cleaned_tex, j, "(", ")")
                    if inner is not None:
                        i = next_i
                        continue
                break

        groups_found = 0
        while True:
            j = i
            # Consume up to two optional [pre][post] arguments
            for _ in range(2):
                k = skip_ws(j)
                if k < n and cleaned_tex[k] == "[":
                    inner, next_k = _skip_balanced(cleaned_tex, k, "[", "]")
                    if inner is not None:
                        j = next_k
                        continue
                break
            k = skip_ws(j)
            if k < n and cleaned_tex[k] == "{":
                inner, next_k = _skip_balanced(cleaned_tex, k, "{", "}")
                if inner is not None:
                    groups_found += 1
                    for raw_key in inner.split(","):
                        key = raw_key.strip()
                        if not key or "#" in key:
                            continue
                        if is_nocite and key == "*":
                            continue
                        keys.append(key)
                    i = next_k
                    if is_plural:
                        continue
            break

        pos = i if groups_found > 0 else m.end()
    return keys


def _parse_bib_value(text: str, pos: int, strings: dict[str, str]) -> tuple[str, int]:
    """Parse a BibTeX field value (braced of arbitrary depth, quoted, bare, or # concatenated)."""
    n = len(text)
    parts: list[str] = []

    while pos < n:
        while pos < n and text[pos].isspace():
            pos += 1
        if pos >= n:
            break

        ch = text[pos]
        if ch == "{":
            depth = 0
            start = pos + 1
            i = pos
            while i < n:
                if text[i] == "\\" and i + 1 < n:
                    i += 2
                    continue
                if text[i] == "{":
                    depth += 1
                elif text[i] == "}":
                    depth -= 1
                    if depth == 0:
                        parts.append(text[start:i])
                        pos = i + 1
                        break
                i += 1
            else:
                parts.append(text[start:])
                pos = n
        elif ch == '"':
            depth = 0
            start = pos + 1
            i = pos + 1
            while i < n:
                c = text[i]
                if c == "\\" and i + 1 < n:
                    i += 2
                    continue
                if c == "{":
                    depth += 1
                elif c == "}":
                    if depth > 0:
                        depth -= 1
                elif c == '"' and depth == 0:
                    parts.append(text[start:i])
                    pos = i + 1
                    break
                i += 1
            else:
                parts.append(text[start:])
                pos = n
        else:
            start = pos
            while pos < n and text[pos] not in ",}#)\r\n\t ":
                pos += 1
            token = text[start:pos].strip()
            if token:
                parts.append(strings.get(token.lower(), token))

        while pos < n and text[pos].isspace():
            pos += 1
        if pos < n and text[pos] == "#":
            pos += 1
            continue
        break

    return "".join(parts).strip(), pos


def _parse_bib_fields(body: str, strings: dict[str, str]) -> dict[str, str]:
    """Parse key = value fields inside an isolated BibTeX entry body (single-line or multi-line)."""
    fields: dict[str, str] = {}
    i = 0
    n = len(body)
    while i < n:
        while i < n and (body[i].isspace() or body[i] == ","):
            i += 1
        if i >= n:
            break
        if body[i] == "%":
            nl = body.find("\n", i)
            i = n if nl == -1 else nl + 1
            continue
        name_start = i
        while i < n and (body[i].isalnum() or body[i] in "_-:"):
            i += 1
        fname = body[name_start:i].strip().lower()
        while i < n and body[i].isspace():
            i += 1
        if not fname or i >= n or body[i] != "=":
            # Skip to next comma or newline to resync safely
            while i < n and body[i] not in ",\n":
                i += 1
            i += 1
            continue
        i += 1  # skip '='
        val, i = _parse_bib_value(body, i, strings)
        fields[fname] = val
    return fields


def _iter_bib_records(text: str) -> list[tuple[str, str]]:
    """Yield (entry_type_lower, inner_body) for each brace/paren-matched top-level @entry."""
    records: list[tuple[str, str]] = []
    i = 0
    n = len(text)
    while i < n:
        at = text.find("@", i)
        if at == -1:
            break
        # Ignore @ inside BibTeX line comments
        line_start = text.rfind("\n", 0, at) + 1
        prefix = text[line_start:at]
        if "%" in prefix:
            nl = text.find("\n", at)
            i = n if nl == -1 else nl + 1
            continue

        j = at + 1
        while j < n and text[j].isalpha():
            j += 1
        entry_type = text[at + 1 : j].lower()
        if not entry_type:
            i = at + 1
            continue
        while j < n and text[j].isspace():
            j += 1
        if j >= n or text[j] not in "{(":
            i = j
            continue

        open_ch = text[j]
        close_ch = "}" if open_ch == "{" else ")"
        depth = 0
        in_quote = False
        brace_in_quote = 0
        k = j
        body_end = -1
        while k < n:
            c = text[k]
            if in_quote:
                if c == "\\" and k + 1 < n:
                    k += 2
                    continue
                if c == "{":
                    brace_in_quote += 1
                elif c == "}":
                    if brace_in_quote > 0:
                        brace_in_quote -= 1
                elif c == '"' and brace_in_quote == 0:
                    in_quote = False
            else:
                if c == "\\" and k + 1 < n:
                    k += 2
                    continue
                if c == '"' and depth == 1:
                    in_quote = True
                    brace_in_quote = 0
                elif c == open_ch:
                    depth += 1
                elif c == close_ch:
                    depth -= 1
                    if depth == 0:
                        body_end = k
                        break
            k += 1

        if body_end == -1:
            break
        records.append((entry_type, text[j + 1 : body_end]))
        i = body_end + 1
    return records


def _has_placeholder(fields: dict[str, str]) -> bool:
    for fname, fval in fields.items():
        if fname.startswith("_") or not fval:
            continue
        if PLACEHOLDER_STRONG_RE.search(fval):
            return True
        if PLACEHOLDER_EXACT_RE.fullmatch(fval.strip()):
            return True
    return False


def parse_bib_file(path: Path) -> tuple[dict[str, dict[str, str]], list[str], list[str]]:
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    entries: dict[str, dict[str, str]] = {}
    duplicates: list[str] = []
    warnings: list[str] = []
    strings: dict[str, str] = {}

    for entry_type, body in _iter_bib_records(text):
        if entry_type in {"comment", "preamble"}:
            continue
        if entry_type == "string":
            parsed_str = _parse_bib_fields(body, strings)
            strings.update(parsed_str)
            continue

        comma_idx = body.find(",")
        if comma_idx == -1:
            continue
        key = body[:comma_idx].strip()
        if not key or any(ch.isspace() for ch in key):
            continue

        if key in entries:
            duplicates.append(f"{path.name}: duplicate BibTeX key '{key}'")
            continue

        fields: dict[str, str] = {"_type": entry_type, "_file": path.name}
        fields.update(_parse_bib_fields(body[comma_idx + 1 :], strings))
        entries[key] = fields

        if not fields.get("title"):
            warnings.append(f"{path.name} [{key}]: missing required field 'title'")
        if entry_type not in {"misc", "online", "software"}:
            if not (fields.get("author") or (entry_type in {"book", "proceedings"} and fields.get("editor"))):
                warnings.append(f"{path.name} [{key}]: missing required field 'author'")

        year_raw = fields.get("year") or fields.get("date") or ""
        if not year_raw:
            warnings.append(f"{path.name} [{key}]: missing required field 'year'")
        else:
            cleaned_year = re.sub(r"[{}]", "", year_raw).strip()
            if not re.fullmatch(r"(?:19|20)\d{2}(?:-\d{2}(?:-\d{2})?)?", cleaned_year):
                warnings.append(f"{path.name} [{key}]: unusual year value '{year_raw}'")

        if _has_placeholder(fields):
            warnings.append(f"{path.name} [{key}]: contains placeholder text (TODO/TBD/Anonymous)")

    return entries, duplicates, warnings


def _collect_safe_files(paper_dir: Path) -> tuple[list[Path], list[Path], list[str]]:
    """Walk paper_dir without following symlinks; reject any symlinked .tex/.bib or escaping symlink."""
    tex_files: list[Path] = []
    bib_files: list[Path] = []
    errors: list[str] = []

    for dirpath, dirnames, filenames in os.walk(paper_dir, followlinks=False):
        cur = Path(dirpath)
        kept_dirs: list[str] = []
        for dname in sorted(dirnames):
            if dname in {".git", "__pycache__"}:
                continue
            dpath = cur / dname
            if dpath.is_symlink():
                rel = dpath.relative_to(paper_dir).as_posix()
                errors.append(f"symlink directory not allowed in paper directory: '{rel}'")
                continue
            kept_dirs.append(dname)
        dirnames[:] = kept_dirs

        for fname in sorted(filenames):
            fpath = cur / fname
            suffix = fpath.suffix.lower()
            if suffix not in {".tex", ".bib"}:
                continue
            rel = fpath.relative_to(paper_dir).as_posix()
            if fpath.is_symlink():
                errors.append(f"symlink file not allowed in paper directory: '{rel}'")
                continue
            resolved = fpath.resolve()
            try:
                resolved.relative_to(paper_dir)
            except ValueError:
                errors.append(f"path escapes paper directory: '{rel}'")
                continue
            if suffix == ".tex":
                tex_files.append(fpath)
            else:
                bib_files.append(fpath)

    return sorted(tex_files), sorted(bib_files), errors


def audit_paper_dir(paper_dir: Path, include_uncited: bool = False) -> dict[str, object]:
    tex_files, bib_files, errors = _collect_safe_files(paper_dir)

    cited_keys: dict[str, list[str]] = {}
    labels: set[str] = set()
    refs: dict[str, list[str]] = {}

    if not tex_files:
        errors.append("no .tex files found in paper directory")

    for tf in tex_files:
        rel = tf.relative_to(paper_dir).as_posix()
        cleaned = strip_tex_comments(tf.read_text(encoding="utf-8-sig", errors="replace"))
        for key in extract_citations(cleaned):
            cited_keys.setdefault(key, []).append(rel)
        for lm in LABEL_RE.finditer(cleaned):
            lkey = lm.group(1).strip()
            if lkey and "#" not in lkey:
                labels.add(lkey)
        for rm in REF_RE.finditer(cleaned):
            for raw_ref in rm.group(1).split(","):
                rkey = raw_ref.strip()
                if rkey and "#" not in rkey:
                    refs.setdefault(rkey, []).append(rel)
        for rrm in REFRANGE_RE.finditer(cleaned):
            for grp in (rrm.group(1), rrm.group(2)):
                rkey = grp.strip()
                if rkey and "#" not in rkey:
                    refs.setdefault(rkey, []).append(rel)
        for hm in HYPERREF_RE.finditer(cleaned):
            rkey = hm.group(1).strip()
            if rkey and "#" not in rkey:
                refs.setdefault(rkey, []).append(rel)

    bib_entries: dict[str, dict[str, str]] = {}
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
