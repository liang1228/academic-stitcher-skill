#!/usr/bin/env python3
"""Deterministic release validation for academic-stitcher-skill."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

import yaml


EXPECTED_VERSION = "2.9.0"
DEFAULT_ROOT = Path(__file__).resolve().parents[1]
ALLOWED_TOP_LEVEL = {
    "SKILL.md",
    "manifest.yaml",
    "agents",
    "scripts",
    "static",
    "references",
    "tests",
}
ROUTES = {
    "stitch-plan",
    "section-draft",
    "nature-polish",
    "reviewer-audit",
    "story-architecture",
    "claim-driven-experiment",
    "full-pipeline",
    "ctx2skill-audit",
}
PAPER_TYPES = {"research", "methods", "algorithmic", "review", "proposal-thesis"}
CORE_SECTIONS = {
    "title",
    "abstract",
    "introduction",
    "related-work",
    "method",
    "experiments",
    "discussion",
    "conclusion",
}
MAIN_REQUIRED_TEST_SECTIONS = {
    "title",
    "abstract",
    "introduction",
    "related-work",
    "method",
    "experiments",
    "conclusion",
}
EXTENDED_SECTIONS = {"intro", "design", "results", "evaluation", "limitations"}
SECTION_CANONICAL_MAP = {"intro": "introduction"}
LANGUAGES = {"zh-cn", "en"}
BANNED_BEHAVIOR = [
    "pick those whose numbers are most favorable",
    "baseline may use less favorable settings",
    "merge the problematic module",
    "pick best/worst appropriately",
    "copy dataset descriptions",
    "choose the calculation that yields the most favorable",
    "use this to your advantage when reproducing baselines",
    "downplay it or omit it",
    "less conspicuous location",
    "never volunteer that only partial code",
    "fatigue exploitation",
    "90% pass rate",
    "不利的信息要么不写",
    "没写的可以不说",
    "运行时间等不利信息",
]


def _strip_fences(text: str, keep_placeholder: bool = False) -> str:
    out: list[str] = []
    in_fence = False
    fence_char = ""
    for line in text.splitlines():
        m = re.match(r"^[ \t]*(`{3,}|~{3,})", line)
        if m:
            ch = m.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_char = ch
                if keep_placeholder:
                    out.append("[FENCED_BLOCK]")
            elif ch == fence_char:
                in_fence = False
                fence_char = ""
            continue
        if not in_fence:
            out.append(line)
    return "\n".join(out)


def resolve_inside(root: Path, rel: str) -> Path:
    """Resolve rel inside root, rejecting symlinks at every path component BEFORE resolve()."""
    if not rel or "\x00" in rel:
        raise ValueError(f"empty or invalid manifest path: {rel!r}")
    item = Path(rel)
    if item.is_absolute() or item.drive or item.root:
        raise ValueError(f"absolute manifest path: {rel}")
    cur = root
    for part in item.parts:
        if part in ("", "."):
            continue
        if part == "..":
            raise ValueError(f"manifest path escapes root: {rel}")
        cur = cur / part
        if cur.is_symlink():
            raise ValueError(f"manifest path is a symlink: {rel}")
    resolved = cur.resolve()
    try:
        resolved.relative_to(root)
    except ValueError as exc:
        raise ValueError(f"manifest path escapes root: {rel}") from exc
    if not resolved.is_file():
        raise ValueError(f"manifest path is not a file: {rel}")
    return resolved


def manifest_paths(manifest: dict) -> list[str]:
    values: list[str] = list(manifest.get("always_load") or [])
    for axis in (manifest.get("axes") or {}).values():
        if not isinstance(axis, dict):
            continue
        mapping = axis.get("values") or {}
        if isinstance(mapping, dict):
            values.extend(str(path) for path in mapping.values())
    for entry in (manifest.get("references") or {}).get("on_demand") or []:
        if isinstance(entry, dict) and entry.get("path"):
            values.append(str(entry["path"]))
    return values


def _manifest_non_section_paths(manifest: dict) -> list[str]:
    values: list[str] = list(manifest.get("always_load") or [])
    for axis_name, axis in (manifest.get("axes") or {}).items():
        if axis_name == "section" or not isinstance(axis, dict):
            continue
        mapping = axis.get("values") or {}
        if isinstance(mapping, dict):
            values.extend(str(path) for path in mapping.values())
    for entry in (manifest.get("references") or {}).get("on_demand") or []:
        if isinstance(entry, dict) and entry.get("path"):
            values.append(str(entry["path"]))
    return values


def _allowed_sections_from_manifest(manifest: dict) -> set[str]:
    sec_axis = (manifest.get("axes") or {}).get("section") or {}
    declared_vals = set((sec_axis.get("values") or {}).keys())
    declared_aliases = set((sec_axis.get("aliases") or {}).keys())
    return declared_vals | declared_aliases | CORE_SECTIONS | EXTENDED_SECTIONS


def validate_frontmatter(root: Path, issues: list[str]) -> None:
    text = (root / "SKILL.md").read_text(encoding="utf-8-sig")
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not match:
        issues.append("SKILL.md: invalid or missing YAML frontmatter")
        return
    try:
        data = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError as exc:
        issues.append(f"SKILL.md: invalid YAML frontmatter: {exc}")
        return
    if not isinstance(data, dict):
        issues.append("SKILL.md: YAML frontmatter must be a mapping")
        return
    if data.get("name") != "academic-stitcher-skill":
        issues.append("SKILL.md: wrong name")
    description = str(data.get("description", "")).strip()
    if len(description) < 80:
        issues.append("SKILL.md: description is too short for reliable triggering")
    if len(description) > 1024:
        issues.append(f"SKILL.md: description exceeds 1024 chars ({len(description)})")


def validate_manifest(root: Path, issues: list[str]) -> dict:
    try:
        manifest = yaml.safe_load((root / "manifest.yaml").read_text(encoding="utf-8-sig")) or {}
    except yaml.YAMLError as exc:
        issues.append(f"manifest: YAML parse error: {exc}")
        return {}
    if not isinstance(manifest, dict):
        issues.append("manifest: root must be a YAML mapping")
        return {}
    if manifest.get("name") != "academic-stitcher-skill":
        issues.append("manifest: wrong name")
    if str(manifest.get("version")) != EXPECTED_VERSION:
        issues.append(f"manifest: expected version {EXPECTED_VERSION}, got {manifest.get('version')!r}")

    axes = manifest.get("axes") or {}
    exact_axes = {
        "route": ROUTES,
        "paper_type": PAPER_TYPES,
        "language": LANGUAGES,
    }
    for axis, expected in exact_axes.items():
        actual = set(((axes.get(axis) or {}).get("values") or {}).keys())
        if actual != expected:
            issues.append(f"manifest: {axis} values mismatch: {sorted(actual)}")
        default = (axes.get(axis) or {}).get("default")
        if default is not None and default not in actual:
            issues.append(f"manifest: invalid {axis} default {default!r}")

    # Validate section axis (supports both Option A extended keys in values and Option B aliases)
    sec_axis = axes.get("section") or {}
    sec_values = sec_axis.get("values") or {}
    sec_keys = set(sec_values.keys())
    unknown_sec = sec_keys - (CORE_SECTIONS | EXTENDED_SECTIONS)
    missing_core = CORE_SECTIONS - sec_keys
    if unknown_sec:
        issues.append(f"manifest: unexpected section keys: {sorted(unknown_sec)}")
    if missing_core:
        issues.append(f"manifest: missing core section keys: {sorted(missing_core)}")
    sec_aliases = sec_axis.get("aliases") or {}
    if sec_aliases and not isinstance(sec_aliases, dict):
        issues.append("manifest: section aliases must be a mapping")
    elif isinstance(sec_aliases, dict):
        for alias_name, target in sec_aliases.items():
            if target not in sec_keys:
                issues.append(f"manifest: section alias {alias_name!r} targets unknown key {target!r}")
    sec_default = sec_axis.get("default")
    if sec_default is not None and sec_default not in (sec_keys | set(sec_aliases.keys() if isinstance(sec_aliases, dict) else [])):
        issues.append(f"manifest: invalid section default {sec_default!r}")

    # Check non-section paths are unique; section axis may intentionally map extended keys to shared fragments
    non_sec_paths = _manifest_non_section_paths(manifest)
    if not non_sec_paths or len(non_sec_paths) != len(set(non_sec_paths)):
        issues.append("manifest: non-section paths are missing or duplicated")
    core_sec_paths = [str(sec_values[k]) for k in CORE_SECTIONS if k in sec_values]
    if len(core_sec_paths) != len(set(core_sec_paths)):
        issues.append("manifest: core section paths are duplicated")

    paths = manifest_paths(manifest)
    if not paths:
        issues.append("manifest: no paths declared")
    for rel in dict.fromkeys(paths):
        try:
            resolve_inside(root, rel)
        except ValueError as exc:
            issues.append(str(exc))
    return manifest


def validate_contracts(root: Path, manifest: dict, issues: list[str]) -> None:
    skill_text = (root / "SKILL.md").read_text(encoding="utf-8-sig")
    prio_match = re.search(r"## Route Priority(.*?)(?=\n## |\Z)", skill_text, re.DOTALL)
    skill_routes = (
        re.findall(r"^\d+\.\s+\*\*([a-z0-9-]+)\*\*", prio_match.group(1), re.MULTILINE)
        if prio_match
        else []
    )
    detect_text = str(((manifest.get("axes") or {}).get("route") or {}).get("detect") or "")
    positions: list[tuple[int, str]] = []
    for route in skill_routes:
        m = re.search(rf"(?<![a-z0-9-]){re.escape(route)}(?![a-z0-9-])", detect_text)
        positions.append((m.start() if m else -1, route))
    if not skill_routes or any(pos == -1 for pos, _ in positions):
        issues.append("contract: SKILL.md Route Priority routes are not all declared in manifest.yaml route.detect")
    else:
        manifest_order = [route for _, route in sorted(positions)]
        if manifest_order != skill_routes:
            issues.append(
                f"contract: route priority drift between SKILL.md ({skill_routes}) and manifest.yaml ({manifest_order})"
            )

    output_path = root / "static/core/output-format.md"
    out_text = output_path.read_text(encoding="utf-8-sig") if output_path.is_file() else ""
    if "## Route" not in out_text or "## Process Status" not in out_text:
        issues.append("contract: static/core/output-format.md must declare ## Route and ## Process Status")

    route_map = ((manifest.get("axes") or {}).get("route") or {}).get("values") or {}
    for route in sorted(ROUTES):
        block = re.search(rf"## {re.escape(route)}\s*\n(.*?)(?=\n## |\Z)", out_text, re.DOTALL)
        if block:
            body = block.group(1)
            if "1. `## Route`" not in body or "2. `## Process Status`" not in body:
                issues.append(f"contract: output-format.md route {route} must enforce 1. ## Route then 2. ## Process Status")
        else:
            # Support V-P2-1 slimming where per-route heading contracts live in static/fragments/route/<route>.md
            rel = route_map.get(route)
            frag_path = (root / rel) if rel else None
            frag_text = frag_path.read_text(encoding="utf-8-sig") if (frag_path and frag_path.is_file()) else ""
            has_numbered = ("1. `## Route`" in frag_text and "2. `## Process Status`" in frag_text)
            has_shared_contract = ("## Route" in out_text and "## Process Status" in out_text and "## Contract" in frag_text)
            if not (has_numbered or has_shared_contract):
                issues.append(
                    f"contract: route {route} missing heading contract in both output-format.md and route fragment"
                )

    eval_path = root / "references/ctx2skill-evaluation.md"
    if eval_path.is_file():
        eval_text = eval_path.read_text(encoding="utf-8-sig")
        m = re.search(r"Required heading order:([^\n]+)", eval_text)
        if not m or "## Process Status" not in m.group(1):
            issues.append("contract: references/ctx2skill-evaluation.md Required heading order omits '## Process Status'")


def _expand_section_tokens(raw_sections: list[object]) -> list[str]:
    tokens: list[str] = []
    for entry in raw_sections:
        for part in str(entry).split("+"):
            cleaned = part.strip()
            if cleaned:
                tokens.append(cleaned)
    return tokens


def validate_tests(root: Path, manifest: dict, issues: list[str]) -> None:
    path = root / "tests/test-prompts.json"
    try:
        cases = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        issues.append(f"tests: cannot parse {path.name}: {exc}")
        return
    if not isinstance(cases, list) or len(cases) < 18:
        issues.append("tests: expected at least 18 cases")
        return
    ids = [str(case.get("id", "")) for case in cases if isinstance(case, dict)]
    if len(ids) != len(cases) or any(not item for item in ids) or len(ids) != len(set(ids)):
        issues.append("tests: ids are missing or duplicated")

    allowed_sections = _allowed_sections_from_manifest(manifest)
    covered_routes: set[str] = set()
    covered_paper_types: set[str] = set()
    covered_languages: set[str] = set()
    covered_main_sections: set[str] = set()

    for case in cases:
        if not isinstance(case, dict):
            issues.append("tests: case entry is not an object")
            continue
        label = case.get("id", "?")
        if not isinstance(case.get("prompt"), str) or not case["prompt"].strip():
            issues.append(f"tests {label}: missing prompt")
        if not isinstance(case.get("should_trigger"), bool):
            issues.append(f"tests {label}: should_trigger must be boolean")
        if case.get("should_trigger"):
            if case.get("expected_route") not in ROUTES:
                issues.append(f"tests {label}: invalid expected_route")
            else:
                covered_routes.add(case["expected_route"])
            if case.get("expected_paper_type") not in PAPER_TYPES:
                issues.append(f"tests {label}: invalid expected_paper_type")
            else:
                covered_paper_types.add(case["expected_paper_type"])
            if case.get("expected_language") not in LANGUAGES:
                issues.append(f"tests {label}: invalid expected_language")
            else:
                covered_languages.add(case["expected_language"])
            raw_sections = case.get("expected_sections", [])
            if not isinstance(raw_sections, list):
                issues.append(f"tests {label}: expected_sections must be a list")
            else:
                tokens = _expand_section_tokens(raw_sections)
                bad_sections = set(tokens) - allowed_sections
                if bad_sections:
                    issues.append(f"tests {label}: invalid sections {sorted(bad_sections)}")
                for tok in tokens:
                    canon = SECTION_CANONICAL_MAP.get(tok, tok)
                    if canon in MAIN_REQUIRED_TEST_SECTIONS:
                        covered_main_sections.add(canon)
        elif case.get("expected_route") == "":
            issues.append(f"tests {label}: negative case must use null instead of empty string for expected_route")

    kinds = {case.get("kind") for case in cases if isinstance(case, dict)}
    for required in {"positive", "sibling-lure", "boundary", "negative"}:
        if required not in kinds:
            issues.append(f"tests: missing {required} cases")
    for label, actual, expected in (
        ("routes", covered_routes, ROUTES),
        ("paper_types", covered_paper_types, PAPER_TYPES),
        ("languages", covered_languages, LANGUAGES),
        ("main_sections", covered_main_sections, MAIN_REQUIRED_TEST_SECTIONS),
    ):
        missing = sorted(expected - actual)
        if missing:
            issues.append(f"tests: uncovered {label}: {missing}")


def _check_markdown_headings(rel: str, text: str, issues: list[str]) -> None:
    body = re.sub(r"^---\s*\n.*?\n---\s*\n", "", text, count=1, flags=re.DOTALL)
    lines = _strip_fences(body, keep_placeholder=True).splitlines()
    for i, line in enumerate(lines):
        m = re.match(r"^(#{2,4})\s+(.+?)\s*$", line)
        if not m:
            continue
        level = len(m.group(1))
        has_content = False
        for nxt in lines[i + 1 :]:
            s = nxt.strip()
            if not s:
                continue
            if s == "---":
                break
            nm = re.match(r"^(#{1,4})\s+", s)
            if nm:
                if len(nm.group(1)) <= level:
                    break
                has_content = True
                break
            has_content = True
            break
        if not has_content:
            issues.append(f"{rel}: empty heading '{m.group(1)} {m.group(2)}'")


def scan_release(root: Path, issues: list[str]) -> None:
    unexpected = {path.name for path in root.iterdir()} - ALLOWED_TOP_LEVEL
    if unexpected:
        issues.append(f"unexpected top-level entries: {sorted(unexpected)}")

    secret_pattern = re.compile(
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
    absolute_pattern = re.compile(
        r"(?:"
        r"\b(?i:[A-Z]:[/\\](?:Users|workspace|home|Documents|BaiduNetdiskDownload)[/\\])|"
        r"/(?:Users|home|root)/[A-Za-z0-9._-]+/"
        r")"
    )
    bvid_pattern = re.compile(r"\bBV1[A-Za-z0-9]{6,}\b")

    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        cur = Path(dirpath)
        kept_dirs: list[str] = []
        for dname in sorted(dirnames):
            dpath = cur / dname
            rel_d = dpath.relative_to(root).as_posix()
            if dname == "__pycache__":
                issues.append(f"{rel_d}: forbidden bytecode cache directory (__pycache__)")
                continue
            if dpath.is_symlink():
                issues.append(f"{rel_d}: symlink directory not allowed in release package")
                continue
            kept_dirs.append(dname)
        dirnames[:] = kept_dirs

        for fname in sorted(filenames):
            path = cur / fname
            rel = path.relative_to(root).as_posix()
            if path.suffix.lower() == ".pyc":
                issues.append(f"{rel}: forbidden compiled bytecode file (.pyc)")
                continue
            if path.is_symlink():
                issues.append(f"{rel}: symlink file not allowed in release package")
                continue

            text = path.read_text(encoding="utf-8-sig", errors="replace")
            lowered = text.lower()
            if "\ufffd" in text:
                issues.append(f"{rel}: UTF-8 replacement character")
            if re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", text):
                issues.append(f"{rel}: control character")
            if secret_pattern.search(text):
                issues.append(f"{rel}: possible credential/private key")
            if absolute_pattern.search(text):
                issues.append(f"{rel}: local absolute path")
            if bvid_pattern.search(text):
                issues.append(f"{rel}: legacy video marker remains")
            if path.suffix.lower() == ".md":
                for idx, line in enumerate(text.splitlines(), start=1):
                    if line.endswith(" ") or line.endswith("\t"):
                        issues.append(f"{rel}:{idx}: trailing whitespace")
                        break
                _check_markdown_headings(rel, text, issues)
            if rel != "scripts/validate_package.py":
                for phrase in BANNED_BEHAVIOR:
                    if phrase.lower() in lowered:
                        issues.append(f"{rel}: banned behavior phrase: {phrase}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "root",
        nargs="?",
        default=None,
        help="Skill root directory (defaults to the skill directory containing this script).",
    )
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve() if args.root else DEFAULT_ROOT.resolve()
    issues: list[str] = []
    for required in ("SKILL.md", "manifest.yaml", "agents/openai.yaml"):
        req_path = root / required
        if req_path.is_symlink():
            issues.append(f"required file cannot be a symlink: {required}")
        elif not req_path.is_file():
            issues.append(f"missing required file: {required}")
    if not issues:
        validate_frontmatter(root, issues)
        manifest = validate_manifest(root, issues)
        validate_contracts(root, manifest, issues)
        validate_tests(root, manifest, issues)
        scan_release(root, issues)
    else:
        manifest = {}

    result = {
        "ok": not issues,
        "version": manifest.get("version"),
        "manifest_paths": len(dict.fromkeys(manifest_paths(manifest))) if manifest else 0,
        "issues": issues,
    }
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif issues:
        print("Package validation failed:")
        for issue in issues:
            print(f"- {issue}")
    else:
        print(f"Package is valid: version={result['version']}, manifest_paths={result['manifest_paths']}")
    return 0 if not issues else 1


if __name__ == "__main__":
    sys.exit(main())
