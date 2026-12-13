#!/usr/bin/env python3
"""Build a Ctx2Skill JSONL context pack for this skill."""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover - depends on caller environment
    print("PyYAML is required. Run this with the Ctx2Skill venv or install pyyaml.", file=sys.stderr)
    raise


DEFAULT_ROOT = Path(__file__).resolve().parents[1]


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def _unique_paths(paths: list[str]) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    for item in paths:
        normalized = Path(item).as_posix()
        if normalized not in seen:
            seen.add(normalized)
            out.append(normalized)
    return out


def resolve_pack_path(root: Path, rel_path: str) -> Path:
    """Resolve a manifest path and require it to stay inside the skill root without symlinks."""
    if not rel_path or "\x00" in rel_path:
        raise ValueError(f"Manifest path is empty or invalid: {rel_path!r}")
    candidate = Path(rel_path)
    if candidate.is_absolute() or candidate.drive or candidate.root:
        raise ValueError(f"Manifest path must be relative: {rel_path}")
    cur = root
    for part in candidate.parts:
        if part in ("", "."):
            continue
        if part == "..":
            raise ValueError(f"Manifest path escapes skill root: {rel_path}")
        cur = cur / part
        if cur.is_symlink():
            raise ValueError(f"Manifest path cannot be a symlink: {rel_path}")
    resolved = cur.resolve()
    try:
        resolved.relative_to(root)
    except ValueError as exc:
        raise ValueError(f"Manifest path escapes skill root: {rel_path}") from exc
    if not resolved.is_file():
        raise ValueError(f"Manifest path is not a file: {rel_path}")
    return resolved


def collect_manifest_paths(root: Path, manifest: dict, include_scripts: bool = True) -> list[str]:
    paths: list[str] = ["SKILL.md", "manifest.yaml"]
    always_load = manifest.get("always_load") or []
    if isinstance(always_load, list):
        paths.extend(str(p) for p in always_load if p)

    axes = manifest.get("axes") or {}
    if isinstance(axes, dict):
        for axis in axes.values():
            if not isinstance(axis, dict):
                continue
            values = axis.get("values") or {}
            if isinstance(values, dict):
                paths.extend(str(v) for v in values.values() if v)

    refs = manifest.get("references") or {}
    if isinstance(refs, dict):
        for entry in refs.get("on_demand") or []:
            if isinstance(entry, dict) and entry.get("path"):
                paths.append(str(entry["path"]))

    if include_scripts:
        scripts_dir = root / "scripts"
        if scripts_dir.exists():
            paths.extend(str(path.relative_to(root).as_posix()) for path in sorted(scripts_dir.glob("*.py")))

    return _unique_paths(paths)


def assert_clean_pack(files: list[tuple[str, str]]) -> None:
    forbidden_terms = [
        "SESS" + "DATA",
        "transcripts" + "_raw",
        "transcripts" + "_distilled",
    ]
    path_pattern = re.compile(
        r"(?:"
        r"\b[A-Za-z]:\\|"
        r"\b(?i:[A-Za-z]:/(?:Users|workspace|home|Documents|Desktop|BaiduNetdiskDownload)/)|"
        r"/(?:Users|home|root)/[A-Za-z0-9._-]+/"
        r")"
    )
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
    failures: list[str] = []

    for rel_path, text in files:
        for term in forbidden_terms:
            if term in text:
                failures.append(f"{rel_path}: contains forbidden acquisition artifact marker")
        if path_pattern.search(text):
            failures.append(f"{rel_path}: contains a local absolute path")
        if secret_pattern.search(text):
            failures.append(f"{rel_path}: contains possible credential/private key")

    if failures:
        joined = "\n".join(failures)
        raise ValueError(f"Refusing to build Ctx2Skill input:\n{joined}")


def build_prompt(skill_name: str, files: list[tuple[str, str]]) -> str:
    chunks = [
        f"You are evaluating and improving the Codex skill named {skill_name}.",
        "This context contains the skill router, manifest, core rules, fragments, references, and maintenance scripts.",
        "Generate hard Ctx2Skill-style challenger tasks, solve or judge them against the current skill behavior, and propose the smallest evidence-preserving skill update.",
        "Do not invent benchmark results. If an API-dependent self-play loop was not actually run, label that as not run.",
        "",
        "Use the following source files as the complete context pack.",
        "",
    ]

    for rel_path, text in files:
        chunks.append(f"--- FILE: {rel_path} ---")
        chunks.append(text.rstrip())
        chunks.append("")

    return "\n".join(chunks).rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build Ctx2Skill JSONL input from an academic-stitcher-skill repo.")
    parser.add_argument(
        "--root",
        default=str(DEFAULT_ROOT),
        help="Skill repository root. Defaults to the skill directory containing this script.",
    )
    parser.add_argument("--output", required=True, help="Output JSONL path.")
    parser.add_argument("--context-id", default="academic-stitcher-core", help="Ctx2Skill context_id metadata value.")
    parser.add_argument("--skip-clean-check", action="store_true", help="Skip local-artifact and local-path scan.")
    parser.add_argument("--no-include-scripts", action="store_true", help="Exclude scripts/*.py from the context pack.")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    manifest_path = root / "manifest.yaml"
    if not manifest_path.is_file():
        print(f"Missing manifest: {manifest_path}", file=sys.stderr)
        return 1

    try:
        manifest = yaml.safe_load(_read_text(manifest_path)) or {}
    except yaml.YAMLError as exc:
        print(f"Invalid manifest YAML: {exc}", file=sys.stderr)
        return 1
    if not isinstance(manifest, dict):
        print("Manifest must be a YAML mapping.", file=sys.stderr)
        return 1

    skill_name = str(manifest.get("name") or root.name)
    rel_paths = collect_manifest_paths(root, manifest, include_scripts=not args.no_include_scripts)

    files: list[tuple[str, str]] = []
    missing: list[str] = []
    for rel_path in rel_paths:
        try:
            path = resolve_pack_path(root, rel_path)
        except ValueError as exc:
            missing.append(str(exc))
            continue
        files.append((rel_path, _read_text(path)))

    if missing:
        print("Invalid manifest files:\n" + "\n".join(missing), file=sys.stderr)
        return 1

    if not args.skip_clean_check:
        try:
            assert_clean_pack(files)
        except ValueError as exc:
            print(str(exc), file=sys.stderr)
            return 1

    prompt = build_prompt(skill_name, files)
    record = {
        "messages": [{"role": "user", "content": prompt}],
        "metadata": {
            "source": f"local {skill_name} manifest files",
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "context_id": args.context_id,
            "included_files": [rel for rel, _ in files],
        },
    }

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(record, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {output} with {len(files)} files for context_id={args.context_id}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
