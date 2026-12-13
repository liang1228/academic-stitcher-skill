from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"


def _clean_env(base: dict[str, str] | None = None) -> dict[str, str]:
    env = (base if base is not None else os.environ).copy()
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env.setdefault("PYTHONUTF8", "1")
    env.setdefault("PYTHONIOENCODING", "utf-8")
    return env


def run_script(
    name: str,
    *args: str,
    env: dict[str, str] | None = None,
    cwd: Path | None = None,
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-B", str(SCRIPTS / name), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=_clean_env(env),
        cwd=str(cwd) if cwd else None,
    )


def _try_symlink(target: Path, link: Path, *, is_dir: bool = False) -> bool:
    try:
        os.symlink(target, link, target_is_directory=is_dir)
        return True
    except OSError:
        return False


class DeterministicReleaseTests(unittest.TestCase):
    # ------------------------------------------------------------------
    # Group A: Core package, context pack, manifest & contract checks
    # ------------------------------------------------------------------
    def test_context_pack_builds_from_manifest(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "input.jsonl"
            result = run_script(
                "build_ctx2skill_input.py", "--root", str(ROOT), "--output", str(output)
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            record = json.loads(output.read_text(encoding="utf-8"))
            included = record["metadata"]["included_files"]
            self.assertIn("SKILL.md", included)
            self.assertIn("static/core/stance.md", included)
            self.assertNotIn("references/transcript-derived-playbook.md", included)

    def test_context_pack_rejects_root_escape_and_absolute_path(self) -> None:
        bad_paths = ("../outside.md", str(Path(tempfile.gettempdir()) / "outside.md"))
        for bad_path in bad_paths:
            with self.subTest(path=bad_path), tempfile.TemporaryDirectory() as tmp:
                tmp_path = Path(tmp)
                copied = tmp_path / "skill"
                shutil.copytree(ROOT, copied, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
                manifest_path = copied / "manifest.yaml"
                manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
                manifest["always_load"].append(bad_path)
                manifest_path.write_text(
                    yaml.safe_dump(manifest, allow_unicode=True, sort_keys=False), encoding="utf-8"
                )
                output = tmp_path / "escaped.jsonl"
                result = subprocess.run(
                    [
                        sys.executable,
                        "-B",
                        str(copied / "scripts/build_ctx2skill_input.py"),
                        "--root",
                        str(copied),
                        "--output",
                        str(output),
                    ],
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    env=_clean_env(),
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse(output.exists())
                self.assertIn("manifest path", (result.stdout + result.stderr).lower())

    def test_context_pack_rejects_unix_paths_modern_tokens_and_handles_null_always_load(self) -> None:
        cases = [
            ("unix_path", "See " + "/" + "Users" + "/alice/work/secret.py\n"),
            ("win_fwd_path", "See " + "C:" + "/" + "Users" + "/alice/work/secret.py\n"),
            ("ghp_token", "token = " + "ghp_" + "1234567890abcdefghij1234567890\n"),
            ("hf_token", "token = " + "hf_" + "1234567890abcdefghij1234567890\n"),
            ("gh_pat", "token = " + "github_pat_" + "11ABCDEFG_1234567890abcdef123456\n"),
        ]
        for label, body in cases:
            with self.subTest(label=label), tempfile.TemporaryDirectory() as tmp:
                sk = Path(tmp) / "skill"
                sk.mkdir()
                (sk / "SKILL.md").write_text("---\nname: test\ndescription: test\n---\n" + body, encoding="utf-8")
                (sk / "manifest.yaml").write_text("name: test\nalways_load:\n", encoding="utf-8")
                out = Path(tmp) / "out.jsonl"
                res = run_script("build_ctx2skill_input.py", "--root", str(sk), "--output", str(out))
                self.assertNotEqual(res.returncode, 0)
                self.assertFalse(out.exists())
                self.assertNotIn("TypeError", res.stderr)

    def test_context_pack_handles_null_always_load_cleanly(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sk = Path(tmp) / "skill"
            sk.mkdir()
            (sk / "SKILL.md").write_text("---\nname: test\ndescription: ok\n---\nClean text.\n", encoding="utf-8")
            (sk / "manifest.yaml").write_text("name: test\nalways_load:\naxes:\nreferences:\n", encoding="utf-8")
            out = Path(tmp) / "out.jsonl"
            res = run_script("build_ctx2skill_input.py", "--root", str(sk), "--output", str(out))
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertTrue(out.is_file())

    def test_package_validator_passes(self) -> None:
        result = run_script("validate_package.py", str(ROOT), "--json")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        payload = json.loads(result.stdout)
        self.assertTrue(payload["ok"])
        self.assertEqual(payload["version"], "2.9.0")

    def test_package_validator_default_root_from_external_cwd(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            result = run_script("validate_package.py", "--json", cwd=Path(tmp))
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            payload = json.loads(result.stdout)
            self.assertTrue(payload["ok"])
            self.assertEqual(payload["version"], "2.9.0")

    def test_package_validator_rejects_pycache_and_symlinks_and_accepts_bom(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            copied = Path(tmp) / "skill"
            shutil.copytree(ROOT, copied, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))

            # 1. UTF-8 BOM on SKILL.md should not break frontmatter parsing
            skill_md = copied / "SKILL.md"
            orig_bytes = skill_md.read_bytes()
            skill_md.write_bytes(b"\xef\xbb\xbf" + orig_bytes)
            r_bom = run_script("validate_package.py", str(copied), "--json")
            p_bom = json.loads(r_bom.stdout)
            self.assertFalse(
                any("frontmatter" in i for i in p_bom["issues"]),
                p_bom["issues"],
            )
            skill_md.write_bytes(orig_bytes)

            # 2. __pycache__ or .pyc MUST fail validation
            cache_dir = copied / "scripts" / "__pycache__"
            cache_dir.mkdir()
            (cache_dir / "x.cpython-310.pyc").write_bytes(b"fake")
            r_cache = run_script("validate_package.py", str(copied), "--json")
            self.assertNotEqual(r_cache.returncode, 0)
            p_cache = json.loads(r_cache.stdout)
            self.assertTrue(any("__pycache__" in i for i in p_cache["issues"]), p_cache["issues"])
            shutil.rmtree(cache_dir)

            # 3. Symlinks (both manifested intra-root and unmanifested) MUST fail validation
            outside = Path(tmp) / "outside.md"
            outside.write_text("external", encoding="utf-8")
            unmanifested_link = copied / "references" / "sneaky.md"
            if _try_symlink(outside, unmanifested_link):
                r_sym = run_script("validate_package.py", str(copied), "--json")
                self.assertNotEqual(r_sym.returncode, 0)
                p_sym = json.loads(r_sym.stdout)
                self.assertTrue(any("symlink" in i for i in p_sym["issues"]), p_sym["issues"])
                unmanifested_link.unlink()

                stance = copied / "static" / "core" / "stance.md"
                stance_orig = stance.read_bytes()
                stance.unlink()
                _try_symlink(copied / "static" / "core" / "workflow.md", stance)
                r_intra = run_script("validate_package.py", str(copied), "--json")
                self.assertNotEqual(r_intra.returncode, 0)
                p_intra = json.loads(r_intra.stdout)
                self.assertTrue(any("symlink" in i for i in p_intra["issues"]), p_intra["issues"])
                stance.unlink()
                stance.write_bytes(stance_orig)

    def test_process_contract_is_always_loaded_and_has_strict_lifecycle(self) -> None:
        manifest = yaml.safe_load((ROOT / "manifest.yaml").read_text(encoding="utf-8-sig"))
        self.assertEqual(manifest["always_load"][0], "static/core/process-contract.md")
        process_file = ROOT / manifest["always_load"][0]
        self.assertTrue(process_file.is_file())
        process_text = process_file.read_text(encoding="utf-8-sig")
        for required in (
            "S0 scope",
            "S1 intake",
            "S2 route-lock",
            "S3 evidence-ledger",
            "S4 integrity-gate",
            "S5 architecture",
            "S6 authorized-work",
            "S7 independent-audit",
            "S8 delivery-stop",
            "Alignment Checkpoint",
        ):
            self.assertIn(required, process_text)

    def test_manifest_route_priority_matches_skill_md(self) -> None:
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8-sig")
        manifest = yaml.safe_load((ROOT / "manifest.yaml").read_text(encoding="utf-8-sig"))
        prio_block = re.search(r"## Route Priority(.*?)(?=\n## |\Z)", skill_text, re.DOTALL)
        self.assertIsNotNone(prio_block)
        skill_routes = re.findall(r"^\d+\.\s+\*\*([a-z0-9-]+)\*\*", prio_block.group(1), re.MULTILINE)
        detect = str(manifest["axes"]["route"]["detect"])
        positions = []
        for r in skill_routes:
            m = re.search(rf"(?<![a-z0-9-]){re.escape(r)}(?![a-z0-9-])", detect)
            positions.append((m.start() if m else -1, r))
        self.assertTrue(all(pos >= 0 for pos, _ in positions), positions)
        self.assertEqual([r for _, r in sorted(positions)], skill_routes)

    def test_ctx2skill_evaluation_includes_process_status(self) -> None:
        eval_text = (ROOT / "references/ctx2skill-evaluation.md").read_text(encoding="utf-8-sig")
        m = re.search(r"Required heading order:([^\n]+)", eval_text)
        self.assertIsNotNone(m)
        self.assertIn("## Process Status", m.group(1))
        output_text = (ROOT / "static/core/output-format.md").read_text(encoding="utf-8-sig")
        self.assertIn("Compliance:", output_text)

    def test_core_stance_has_anti_rationalization_red_flags(self) -> None:
        stance_text = (ROOT / "static/core/stance.md").read_text(encoding="utf-8-sig")
        self.assertIn("Rationalizations", stance_text)
        self.assertIn("REPORTED_DONE_UNVERIFIED", stance_text)

    def test_manuscript_control_reference_is_declared_and_bounded(self) -> None:
        manifest = yaml.safe_load((ROOT / "manifest.yaml").read_text(encoding="utf-8-sig"))
        entries = manifest["references"]["on_demand"]
        paths = {entry["path"] for entry in entries}
        self.assertIn("references/manuscript-control.md", paths)
        control = ROOT / "references/manuscript-control.md"
        self.assertTrue(control.is_file())
        text = control.read_text(encoding="utf-8-sig")
        for required in (
            "Alignment checkpoint",
            "Terminology ledger",
            "Result allocation",
            "Consistency sweep",
            "Independent review and synthesis boundary",
            "Revision action and readiness tracker",
        ):
            self.assertIn(required, text)
        self.assertIn("not journal policy", text)

    def test_every_declared_route_has_contract_and_boundary(self) -> None:
        manifest = yaml.safe_load((ROOT / "manifest.yaml").read_text(encoding="utf-8-sig"))
        for route, rel in manifest["axes"]["route"]["values"].items():
            route_text = (ROOT / rel).read_text(encoding="utf-8-sig")
            with self.subTest(route=route):
                self.assertIn("## Contract", route_text)
                self.assertIn("## Boundary", route_text)
        output_text = (ROOT / "static/core/output-format.md").read_text(encoding="utf-8-sig")
        self.assertIn("## Process Status", output_text)

    def test_story_architecture_route_is_declared(self) -> None:
        manifest = yaml.safe_load((ROOT / "manifest.yaml").read_text(encoding="utf-8-sig"))
        route_path = manifest["axes"]["route"]["values"]["story-architecture"]
        story_file = ROOT / route_path
        self.assertTrue(story_file.is_file())
        story_text = story_file.read_text(encoding="utf-8-sig")
        for required in ("Story Spine", "Claim-Evidence-Boundary Map", "Reviewer Stress Test"):
            self.assertIn(required, story_text)

    def test_claim_driven_experiment_route_is_declared(self) -> None:
        manifest = yaml.safe_load((ROOT / "manifest.yaml").read_text(encoding="utf-8-sig"))
        route_path = manifest["axes"]["route"]["values"]["claim-driven-experiment"]
        route_file = ROOT / route_path
        self.assertTrue(route_file.is_file())
        route_text = route_file.read_text(encoding="utf-8-sig")
        for required in (
            "### Claim Ladder",
            "### Claim-Evidence-Experiment Matrix",
            "### Run Order And Decision Gates",
            "### Analysis And Failure Reflux",
        ):
            self.assertIn(required, route_text)

    def test_fixtures_cover_all_axes_and_normalize_negative_routes(self) -> None:
        cases = json.loads((ROOT / "tests/test-prompts.json").read_text(encoding="utf-8-sig"))
        self.assertGreaterEqual(len(cases), 66)
        for case in cases:
            if not case.get("should_trigger"):
                self.assertIsNone(case.get("expected_route"), f"{case['id']} must use null expected_route")

    def test_cs_pipeline_orchestration_reference_is_declared_and_bounded(self) -> None:
        manifest = yaml.safe_load((ROOT / "manifest.yaml").read_text(encoding="utf-8-sig"))
        paths = {entry["path"] for entry in manifest["references"]["on_demand"]}
        self.assertIn("references/cs-pipeline-orchestration.md", paths)
        text = (ROOT / "references/cs-pipeline-orchestration.md").read_text(encoding="utf-8-sig")
        for required in (
            "CS0",
            "CS9",
            "Track A",
            "Track B",
            "Track C",
            "audit_latex_citations.py",
            "verify_paper_numbers.py",
            "check_submission_anonymity.py",
        ):
            self.assertIn(required, text)

    def test_cs_audit_scripts_included_in_context_pack(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "pack.jsonl"
            result = run_script("build_ctx2skill_input.py", "--root", str(ROOT), "--output", str(output))
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            included = json.loads(output.read_text(encoding="utf-8"))["metadata"]["included_files"]
            for rel in (
                "references/cs-pipeline-orchestration.md",
                "scripts/audit_latex_citations.py",
                "scripts/verify_paper_numbers.py",
                "scripts/check_submission_anonymity.py",
            ):
                self.assertIn(rel, included)

    # ------------------------------------------------------------------
    # Group B: summarize_ctx2skill_run.py & run_ctx2skill_selfplay.py
    # ------------------------------------------------------------------
    def test_zero_task_run_is_not_completed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            run_file = Path(tmp) / "zero.jsonl"
            run_file.write_text(
                json.dumps({"context_id": "zero", "task_results": []}) + "\n", encoding="utf-8"
            )
            result = run_script("summarize_ctx2skill_run.py", "--input", str(run_file), "--fail-on-warning")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Run status: not completed", result.stdout)
            self.assertIn("zero task results", result.stdout)

    def test_malformed_and_empty_runs_fail_with_warning_gate(self) -> None:
        for content in ("", "{not-json}\n", "Please set --api-key first\n"):
            with self.subTest(content=content), tempfile.TemporaryDirectory() as tmp:
                run_file = Path(tmp) / "bad.jsonl"
                run_file.write_text(content, encoding="utf-8")
                result = run_script("summarize_ctx2skill_run.py", "--input", str(run_file), "--fail-on-warning")
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("Run status: not completed", result.stdout)

    def test_failed_judge_is_nonzero_with_warning_gate(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            run_file = Path(tmp) / "failed.jsonl"
            record = {
                "context_id": "failed",
                "task_results": [{"task_idx": 0, "requirement_status": ["yes", "no"], "judge_score": 0}],
            }
            run_file.write_text(json.dumps(record) + "\n", encoding="utf-8")
            result = run_script("summarize_ctx2skill_run.py", "--input", str(run_file), "--fail-on-warning")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Run status: completed with failures", result.stdout)

    def test_summarize_escapes_pipes_and_rejects_fail_status(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            run_file = Path(tmp) / "pipe_fail.jsonl"
            record = {
                "context_id": "pipe|ctx",
                "task_results": [
                    {
                        "task_idx": 0,
                        "requirement_status": ["yes", "fail", False],
                        "rubrics": ["ok", "check A | B", "check C"],
                        "judge_rationale": "missed A | B gate",
                        "judge_score": 0,
                    }
                ],
            }
            run_file.write_text(json.dumps(record) + "\n", encoding="utf-8")
            result = run_script("summarize_ctx2skill_run.py", "--input", str(run_file), "--fail-on-warning")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Failed checks: 2", result.stdout)
            self.assertIn("check A \\| B", result.stdout)
            self.assertIn("missed A \\| B gate", result.stdout)

    def test_summarize_passed_requirement_status_omits_failed_rubrics(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            run_file = Path(tmp) / "pass_no_score.jsonl"
            record = {
                "context_id": "ctx1",
                "iteration": 1,
                "task_results": [{"task_idx": 0, "requirement_status": ["pass", "yes"], "rubrics": ["r1", "r2"]}],
            }
            run_file.write_text(json.dumps(record) + "\n", encoding="utf-8")
            res = run_script("summarize_ctx2skill_run.py", "--input", str(run_file), "--fail-on-warning")
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
            self.assertIn("Passed tasks: 1", res.stdout)
            self.assertIn("Failed tasks: 0", res.stdout)
            self.assertNotIn("## Failed Rubrics", res.stdout)

    def test_summarize_cjk_truncation_does_not_collapse_to_ellipsis(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            run_file = Path(tmp) / "cjk.jsonl"
            long_cjk = "无空格中文审稿意见测试截断逻辑保留核心前缀内容" * 8
            record = {
                "context_id": "cjk",
                "task_results": [{"task_idx": 0, "judge_score": 0, "judge_rationale": long_cjk}],
            }
            run_file.write_text(json.dumps(record, ensure_ascii=False) + "\n", encoding="utf-8")
            res = run_script("summarize_ctx2skill_run.py", "--input", str(run_file))
            self.assertEqual(res.returncode, 0)
            self.assertIn("无空格中文审稿意见测试截断", res.stdout)
            self.assertNotIn("| score | ... |", res.stdout)

    def test_summarize_handles_float_string_score_string_status_and_bom(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "edge.jsonl"
            rec1 = {"context_id": "c1", "task_results": [{"task_idx": 0, "judge_score": "1.0"}]}
            rec2 = {"context_id": "c2", "task_results": [{"task_idx": 1, "requirement_status": "pass"}]}
            f.write_bytes(("\ufeff" + json.dumps(rec1) + "\n" + json.dumps(rec2) + "\n").encode("utf-8"))
            res = run_script("summarize_ctx2skill_run.py", "--input", str(f), "--fail-on-warning")
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
            self.assertIn("Passed tasks: 2", res.stdout)
            self.assertIn("Failed tasks: 0", res.stdout)

    def test_summarize_valid_jsonl_mentioning_api_key_not_false_positive(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "ok_mention.jsonl"
            rec = {
                "context_id": "c1",
                "task_results": [
                    {
                        "task_idx": 0,
                        "judge_score": 1,
                        "judge_rationale": "Verified guard rejects output saying please set --api-key",
                    }
                ],
            }
            f.write_text(json.dumps(rec) + "\n", encoding="utf-8")
            res = run_script("summarize_ctx2skill_run.py", "--input", str(f), "--fail-on-warning")
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
            self.assertIn("Run status: completed", res.stdout)

    def test_custom_key_is_forwarded_without_log_leak(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            fake = tmp_path / "fake_selfplay.py"
            fake_lines = [
                "import argparse, json, os",
                "from pathlib import Path",
                "p=argparse.ArgumentParser()",
                "p.add_argument('--input'); p.add_argument('--output'); p.add_argument('--skills-dir')",
                "p.add_argument('--max-samples'); p.add_argument('--num-iterations'); p.add_argument('--num-tasks'); p.add_argument('--workers')",
                "p.add_argument('--base-url'); p.add_argument('--challenger-model'); p.add_argument('--reasoner-model')",
                "p.add_argument('--judge-model'); p.add_argument('--proposer-model'); p.add_argument('--generator-model')",
                "p.add_argument('--skip-skill-selection', action='store_true')",
                "a=p.parse_args()",
                "assert os.environ.get('OPENAI_API_KEY') == os.environ.get('CUSTOM_TEST_KEY')",
                "Path(a.output).parent.mkdir(parents=True, exist_ok=True)",
                "record={'context_id':'fake','task_results':[{'task_idx':0,'requirement_status':['yes'],'judge_score':1}]}",
                "Path(a.output).write_text(json.dumps(record)+'\\n', encoding='utf-8')",
            ]
            fake.write_text("\n".join(fake_lines) + "\n", encoding="utf-8")
            secret = "unit-test-secret-value"
            env = _clean_env()
            env.pop("OPENAI_API_KEY", None)
            env["CUSTOM_TEST_KEY"] = secret
            work = tmp_path / "work"
            result = run_script(
                "run_ctx2skill_selfplay.py",
                "--root",
                str(ROOT),
                "--work-dir",
                str(work),
                "--selfplay-cmd",
                str(fake),
                "--api-key-env",
                "CUSTOM_TEST_KEY",
                env=env,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            combined = result.stdout + result.stderr
            for path in work.rglob("*"):
                if path.is_file():
                    combined += path.read_text(encoding="utf-8", errors="replace")
            self.assertNotIn(secret, combined)
            self.assertIn("Run status: completed", combined)

    def test_selfplay_redacts_stderr_secret_and_base_url_password(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            fake = tmp_path / "leaky_selfplay.py"
            fake.write_text(
                "import os, sys\n"
                "print('Authorization: Bearer ' + os.getenv('OPENAI_API_KEY', ''), file=sys.stderr)\n"
                "sys.exit(1)\n",
                encoding="utf-8",
            )
            secret = "sk-" + "proj-" + "SUPER_SECRET_LEAK_TEST_9876543210"
            pw = "my_secret_proxy_pw_999"
            env = _clean_env()
            env["OPENAI_API_KEY"] = secret
            env["OPENAI_BASE_URL"] = f"https://alice:{pw}@proxy.example.com/v1"
            work = tmp_path / "work"
            res = run_script(
                "run_ctx2skill_selfplay.py",
                "--root",
                str(ROOT),
                "--work-dir",
                str(work),
                "--selfplay-cmd",
                str(fake),
                env=env,
            )
            self.assertEqual(res.returncode, 1)
            all_text = res.stdout + res.stderr
            for p in work.rglob("*"):
                if p.is_file():
                    all_text += p.read_text(encoding="utf-8", errors="replace")
            self.assertNotIn(secret, all_text)
            self.assertNotIn(pw, all_text)
            self.assertIn("<redacted>", all_text)

    def test_selfplay_whitespace_api_key_returns_rc2(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            env = _clean_env()
            env["OPENAI_API_KEY"] = "   \t  "
            work = Path(tmp) / "work"
            res = run_script(
                "run_ctx2skill_selfplay.py",
                "--root",
                str(ROOT),
                "--work-dir",
                str(work),
                "--selfplay-cmd",
                "nonexistent_cmd_xyz",
                env=env,
            )
            self.assertEqual(res.returncode, 2)
            self.assertFalse((work / "logs").exists())

    def test_selfplay_sanitizes_context_id_and_handles_timeout(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            sleeper = tmp_path / "slow.py"
            sleeper.write_text("import time\ntime.sleep(5)\n", encoding="utf-8")
            env = _clean_env()
            env["OPENAI_API_KEY"] = "sk-" + "timeout-test-1234567890abcdef"
            work = tmp_path / "work"
            res = run_script(
                "run_ctx2skill_selfplay.py",
                "--root",
                str(ROOT),
                "--work-dir",
                str(work),
                "--context-id",
                "ctx:bad?name*v1",
                "--selfplay-cmd",
                str(sleeper),
                "--timeout",
                "0.3",
                env=env,
            )
            self.assertEqual(res.returncode, 1)
            logs = list((work / "logs").glob("*.log"))
            self.assertEqual(len(logs), 1)
            self.assertIn("returncode: timeout", logs[0].read_text(encoding="utf-8"))

    # ------------------------------------------------------------------
    # Group C: audit_latex_citations.py
    # ------------------------------------------------------------------
    def test_audit_latex_citations_pass_and_detect_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ok_dir = Path(tmp) / "clean_paper"
            ok_dir.mkdir()
            (ok_dir / "main.tex").write_text(
                "\\section{Intro}\\label{sec:intro}\nSee \\cite{smith2025} and Section~\\ref{sec:intro}.\n",
                encoding="utf-8",
            )
            (ok_dir / "refs.bib").write_text(
                "@inproceedings{smith2025,\n  author={Alice Smith},\n  title={Fast Systems},\n  year={2025}\n}\n",
                encoding="utf-8",
            )
            r_ok = run_script("audit_latex_citations.py", str(ok_dir), "--json")
            self.assertEqual(r_ok.returncode, 0, r_ok.stdout + r_ok.stderr)
            self.assertTrue(json.loads(r_ok.stdout)["ok"])

            bad_dir = Path(tmp) / "broken_paper"
            bad_dir.mkdir()
            (bad_dir / "main.tex").write_text(
                "\\cite{smith2025,ghost2026} \\ref{fig:missing}\n", encoding="utf-8"
            )
            (bad_dir / "refs.bib").write_text(
                "@article{smith2025, author={A}, title={T}, year={2025}}\n"
                "@article{smith2025, author={A}, title={TODO}, year={2025}}\n",
                encoding="utf-8",
            )
            r_bad = run_script("audit_latex_citations.py", str(bad_dir), "--json")
            self.assertNotEqual(r_bad.returncode, 0)
            payload = json.loads(r_bad.stdout)
            self.assertFalse(payload["ok"])
            self.assertIn("ghost2026", payload["missing_citations"])
            self.assertIn("fig:missing", payload["missing_refs"])
            self.assertTrue(any("duplicate BibTeX key" in e for e in payload["errors"]))

    def test_audit_latex_ignores_math_text_macro_no_false_positive(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "main.tex").write_text(
                r"$\mathcal{L}_{\text{total}} = \text{MSE}(y, \hat{y}) + \text{TopK}(x)$" "\n"
                r"\short{ok} \full{ok} \no{ok} \cite{k2025}" "\n",
                encoding="utf-8",
            )
            (d / "refs.bib").write_text(
                "@article{k2025, author={A}, title={Valid}, year={2025}}\n", encoding="utf-8"
            )
            res = run_script("audit_latex_citations.py", str(d), "--json")
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
            payload = json.loads(res.stdout)
            self.assertEqual(payload["missing_citations"], [])

    def test_audit_latex_detects_natbib_biblatex_multicite_and_skips_nocite_star(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "main.tex").write_text(
                r"\nocite{*}" "\n"
                r"\textcite[p. 1]{m_textcite} \nocite{m_nocite} \shortcite{m_shortcite} \fullcite{m_fullcite}" "\n"
                r"\Citep[see][p. 2]{m_Citep} \Citet{m_Citet} \Parencite{m_Parencite} \Autocite{m_Autocite}" "\n"
                r"\parencites(See)(for details)[p. 3]{m_multi1}[p. 4]{m_multi2}" "\n",
                encoding="utf-8",
            )
            (d / "refs.bib").write_text("", encoding="utf-8")
            res = run_script("audit_latex_citations.py", str(d), "--json")
            self.assertNotEqual(res.returncode, 0)
            missing = set(json.loads(res.stdout)["missing_citations"])
            expected = {
                "m_textcite",
                "m_nocite",
                "m_shortcite",
                "m_fullcite",
                "m_Citep",
                "m_Citet",
                "m_Parencite",
                "m_Autocite",
                "m_multi1",
                "m_multi2",
            }
            self.assertEqual(missing, expected)
            self.assertNotIn("*", missing)

    def test_audit_latex_comment_stripping_linebreak_and_commented_verbatim(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "main.tex").write_text(
                r"94.2\% & 88.1\% \\% \cite{commented_out_after_linebreak}" "\n"
                r"% \begin{verbatim}" "\n"
                r"\cite{real_missing_key} \ref{real_missing_ref}" "\n"
                r"\begin{verbatim}" "\n"
                r"\cite{inside_real_verbatim}" "\n"
                r"\end{verbatim}" "\n",
                encoding="utf-8",
            )
            (d / "refs.bib").write_text("", encoding="utf-8")
            res = run_script("audit_latex_citations.py", str(d), "--json")
            payload = json.loads(res.stdout)
            self.assertEqual(payload["missing_citations"], ["real_missing_key"])
            self.assertEqual(payload["missing_refs"], ["real_missing_ref"])

    def test_audit_latex_bibtex_nested_braces_single_line_date_and_comment_isolation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "main.tex").write_text(
                "\\cite{nested2025,oneline2025,dated2025,clean2025,placeholder_title}\n",
                encoding="utf-8",
            )
            bib = (
                "\ufeff@string{yr = {2025}}\n"
                "@inproceedings{nested2025,\n"
                "  author = {{J{\\\"o}rg} M{\\\"u}ller},\n"
                "  title = {{Scaling Laws for {LLM}s and {\\LaTeX}}},\n"
                "  year = yr\n"
                "}\n"
                "@article{oneline2025, author={A. One}, title={Single Line}, year={2025}}\n"
                "@article{dated2025, author={B. Two}, title={BibLaTeX Date}, date={2025-05-01}}\n"
                "@article{clean2025, author={C. Three}, title={Clean Entry}, year={2025}}\n"
                "@comment{TODO: do not bleed into clean2025}\n"
                "@preamble{\"\\newcommand{\\noop}[1]{}\"}\n"
                "@article{placeholder_title, author={D. Four}, title={Placeholder Tokens for Diffusion}, year={2025}}\n"
            )
            (d / "refs.bib").write_bytes(bib.encode("utf-8"))
            res = run_script("audit_latex_citations.py", str(d), "--strict-warnings", "--json")
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
            payload = json.loads(res.stdout)
            self.assertEqual(payload["warnings"], [])
            self.assertEqual(payload["bib_entry_count"], 5)

    def test_audit_latex_cleveref_optarg_newcommand_and_refrange(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "main.tex").write_text(
                r"\newcommand{\figref}[1]{Fig.~\ref{#1}}" "\n"
                r"\begin{theorem}\label[theorem]{thm:main} x \end{theorem}" "\n"
                r"\section{A}\label{sec:a}\section{B}\label{sec:b}" "\n"
                r"See \cref{thm:main}, \Cref{sec:a,sec:b}, \crefrange{sec:a}{sec:missing_end}, \hyperref[sec:missing_h]{link}." "\n",
                encoding="utf-8",
            )
            (d / "refs.bib").write_text("", encoding="utf-8")
            res = run_script("audit_latex_citations.py", str(d), "--json")
            payload = json.loads(res.stdout)
            self.assertEqual(payload["missing_refs"], ["sec:missing_end", "sec:missing_h"])

    def test_audit_latex_blocks_symlinks_and_fails_empty_dir(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            empty = Path(tmp) / "empty"
            empty.mkdir()
            r_empty = run_script("audit_latex_citations.py", str(empty), "--json")
            self.assertNotEqual(r_empty.returncode, 0)
            self.assertFalse(json.loads(r_empty.stdout)["ok"])

            outside = Path(tmp) / "outside.tex"
            outside.write_text(r"\cite{secret_external_key}", encoding="utf-8")
            paper = Path(tmp) / "paper"
            paper.mkdir()
            (paper / "main.tex").write_text(r"\cite{ok2025}", encoding="utf-8")
            (paper / "refs.bib").write_text("@article{ok2025, author={A}, title={T}, year={2025}}\n", encoding="utf-8")
            if _try_symlink(outside, paper / "link.tex"):
                r_sym = run_script("audit_latex_citations.py", str(paper), "--json")
                self.assertNotEqual(r_sym.returncode, 0)
                payload = json.loads(r_sym.stdout)
                self.assertNotIn("secret_external_key", payload["missing_citations"])
                self.assertTrue(any("symlink" in e for e in payload["errors"]))

    def test_audit_latex_include_uncited_and_strict_warnings(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "main.tex").write_text(r"\cite{used2025}", encoding="utf-8")
            (d / "refs.bib").write_text(
                "@article{used2025, author={A}, title={Used}, year={2025}}\n"
                "@article{unused2025, author={B}, title={Unused}, year={2025}}\n",
                encoding="utf-8",
            )
            res = run_script("audit_latex_citations.py", str(d), "--include-uncited", "--strict-warnings", "--json")
            self.assertEqual(res.returncode, 1)
            payload = json.loads(res.stdout)
            self.assertTrue(payload["ok"])
            self.assertEqual(payload["uncited_key_count"], 1)

    # ------------------------------------------------------------------
    # Group D: verify_paper_numbers.py
    # ------------------------------------------------------------------
    def test_verify_paper_numbers_verified_and_hallucinated(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            proj = Path(tmp)
            res_dir = proj / "results"
            res_dir.mkdir()
            (res_dir / "eval.json").write_text(
                json.dumps({"acc": 0.8471, "p99_ms": 12.4}), encoding="utf-8"
            )
            (res_dir / "ablation.csv").write_text("variant,f1\nours,91.2\n", encoding="utf-8")

            good_claims = proj / "good.json"
            good_claims.write_text(
                json.dumps(
                    [
                        {"id": "c1", "value": "84.71%", "source": "results/eval.json", "tolerance": 1e-4},
                        {"id": "c2", "value": "12.4", "source": "results/eval.json"},
                        {"id": "c3", "value": "91.2", "source": "results/ablation.csv"},
                    ]
                ),
                encoding="utf-8",
            )
            r_ok = run_script("verify_paper_numbers.py", "--root", str(proj), "--claims", str(good_claims), "--json")
            self.assertEqual(r_ok.returncode, 0, r_ok.stdout + r_ok.stderr)
            self.assertEqual(json.loads(r_ok.stdout)["summary"]["verified"], 3)

            bad_claims = proj / "bad.json"
            bad_claims.write_text(
                json.dumps(
                    [
                        {"id": "h1", "value": "85.3%", "source": "results/eval.json", "tolerance": 1e-4},
                        {"id": "h2", "value": "99.0", "source": "../escape.json"},
                    ]
                ),
                encoding="utf-8",
            )
            r_bad = run_script("verify_paper_numbers.py", "--root", str(proj), "--claims", str(bad_claims), "--json")
            self.assertNotEqual(r_bad.returncode, 0)
            summary = json.loads(r_bad.stdout)["summary"]
            self.assertEqual(summary["value_not_found"], 1)
            self.assertEqual(summary["path_missing"], 1)

    def test_verify_paper_numbers_blocks_substring_wrong_sign_date_and_filename(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            proj = Path(tmp)
            (proj / "run.log").write_text(
                "2026-08-21T12:34:56.851 INFO v1.2.85 epoch=185 val_acc=85.2 delta=-91.2 loss=0.0085\n",
                encoding="utf-8",
            )
            (proj / "metrics.json").write_text(
                json.dumps({"ckpt": "checkpoint_88.pt", "flag": "True", "val_acc": 71.2}),
                encoding="utf-8",
            )
            claims = proj / "claims.json"
            claims.write_text(
                json.dumps(
                    [
                        {"id": "sub_85_vs_185_85.2", "value": 85, "source": "run.log"},
                        {"id": "wrong_sign_pos_vs_neg", "value": 91.2, "source": "run.log"},
                        {"id": "timestamp_12", "value": 12, "source": "run.log"},
                        {"id": "date_neg21", "value": -21, "source": "run.log"},
                        {"id": "ckpt_88", "value": 88.0, "source": "metrics.json"},
                        {"id": "bool_true", "value": True, "source": "metrics.json"},
                        {"id": "text_INFO", "value": "INFO", "source": "run.log"},
                    ]
                ),
                encoding="utf-8",
            )
            res = run_script("verify_paper_numbers.py", "--root", str(proj), "--claims", str(claims), "--json")
            self.assertNotEqual(res.returncode, 0)
            payload = json.loads(res.stdout)
            self.assertEqual(payload["summary"]["verified"], 0, payload["results"])
            self.assertEqual(payload["summary"]["value_not_found"], 5)
            self.assertEqual(payload["summary"]["invalid_claim"], 2)

    def test_verify_paper_numbers_scales_percentage_tolerance_and_tiny_sci(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            proj = Path(tmp)
            (proj / "low.json").write_text(json.dumps({"acc_low": 0.76, "p_val": 9e-7}), encoding="utf-8")
            (proj / "ok.json").write_text(json.dumps({"acc_ok": 0.8524}), encoding="utf-8")
            claims = proj / "claims.json"
            claims.write_text(
                json.dumps(
                    [
                        {"id": "inflated_85_vs_76", "value": "85.2%", "source": "low.json", "tolerance": 0.1},
                        {"id": "valid_round_85.2_vs_85.24", "value": "85.2%", "source": "ok.json", "tolerance": 0.05},
                        {"id": "tiny_sci_9x_off", "value": "1e-7", "source": "low.json"},
                    ]
                ),
                encoding="utf-8",
            )
            res = run_script("verify_paper_numbers.py", "--root", str(proj), "--claims", str(claims), "--json")
            self.assertNotEqual(res.returncode, 0)
            by_id = {r["id"]: r["status"] for r in json.loads(res.stdout)["results"]}
            self.assertEqual(by_id["inflated_85_vs_76"], "value_not_found")
            self.assertEqual(by_id["valid_round_85.2_vs_85.24"], "verified")
            self.assertEqual(by_id["tiny_sci_9x_off"], "value_not_found")

    def test_verify_paper_numbers_commas_pm_latex_sci_and_bom(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            proj = Path(tmp)
            (proj / "res.json").write_bytes(
                ("\ufeff" + json.dumps({"params": 1234567, "mean": 85.4, "std": 0.3, "lr": 0.0012})).encode("utf-8")
            )
            (proj / "table.csv").write_text('variant,params\nours,"1,234,567"\n', encoding="utf-8")
            claims = proj / "claims.json"
            claims.write_bytes(
                (
                    "\ufeff"
                    + json.dumps(
                        [
                            {"id": "comma_claim", "value": "1,234,567", "source": "res.json"},
                            {"id": "comma_csv", "value": 1234567, "source": "table.csv"},
                            {"id": "pm_latex", "value": r"85.4 \pm 0.3", "source": "res.json"},
                            {"id": "pm_unicode", "value": "85.4 ± 0.3", "source": "res.json"},
                            {"id": "sci_latex", "value": r"1.2 \times 10^{-3}", "source": "res.json"},
                        ]
                    )
                ).encode("utf-8")
            )
            res = run_script("verify_paper_numbers.py", "--root", str(proj), "--claims", str(claims), "--json")
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
            self.assertEqual(json.loads(res.stdout)["summary"]["verified"], 5)

    def test_verify_paper_numbers_field_binding_key_json_path_column_and_row_filter(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            proj = Path(tmp)
            (proj / "epochs.jsonl").write_text(
                json.dumps({"epoch": 1, "val_acc": 88.5}) + "\n"
                + json.dumps({"epoch": 100, "val_acc": 71.2}) + "\n",
                encoding="utf-8",
            )
            (proj / "nested.json").write_text(
                json.dumps({"baseline": {"acc": 91.25}, "ours": {"acc": 84.10}}),
                encoding="utf-8",
            )
            (proj / "ablation.csv").write_text(
                "variant,acc,loss\nbaseline,91.25,0.40\nours,84.10,0.22\n",
                encoding="utf-8",
            )
            claims = proj / "claims.json"
            claims.write_text(
                json.dumps(
                    [
                        {"id": "epoch100_ok", "value": 71.2, "source": "epochs.jsonl", "key": "val_acc", "row_filter": {"epoch": 100}},
                        {"id": "epoch100_wrong_row", "value": 88.5, "source": "epochs.jsonl", "key": "val_acc", "row_filter": {"epoch": 100}},
                        {"id": "ours_path_ok", "value": 84.10, "source": "nested.json", "json_path": "$.ours.acc"},
                        {"id": "ours_path_steals_baseline", "value": 91.25, "source": "nested.json", "json_path": "$.ours.acc"},
                        {"id": "csv_ours_ok", "value": 84.10, "source": "ablation.csv", "column": "acc", "row_filter": {"variant": "ours"}},
                        {"id": "csv_ours_wrong_col", "value": 91.25, "source": "ablation.csv", "column": "acc", "row_filter": {"variant": "ours"}},
                    ]
                ),
                encoding="utf-8",
            )
            res = run_script("verify_paper_numbers.py", "--root", str(proj), "--claims", str(claims), "--json")
            self.assertNotEqual(res.returncode, 0)
            by_id = {r["id"]: r["status"] for r in json.loads(res.stdout)["results"]}
            self.assertEqual(by_id["epoch100_ok"], "verified")
            self.assertEqual(by_id["epoch100_wrong_row"], "value_not_found")
            self.assertEqual(by_id["ours_path_ok"], "verified")
            self.assertEqual(by_id["ours_path_steals_baseline"], "value_not_found")
            self.assertEqual(by_id["csv_ours_ok"], "verified")
            self.assertEqual(by_id["csv_ours_wrong_col"], "value_not_found")

    def test_verify_paper_numbers_tolerance_validation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            proj = Path(tmp)
            (proj / "r.json").write_text(json.dumps({"x": 70.0}), encoding="utf-8")
            claims = proj / "claims.json"
            claims.write_text(
                json.dumps(
                    [
                        {"id": "tol_null_exact", "value": 70.0, "source": "r.json", "tolerance": None},
                        {"id": "tol_null_off", "value": 70.0000001, "source": "r.json", "tolerance": None},
                        {"id": "tol_inf", "value": 999.0, "source": "r.json", "tolerance": "inf"},
                        {"id": "tol_nan", "value": 70.0, "source": "r.json", "tolerance": "nan"},
                        {"id": "tol_neg", "value": 70.0, "source": "r.json", "tolerance": -0.1},
                    ]
                ),
                encoding="utf-8",
            )
            res = run_script("verify_paper_numbers.py", "--root", str(proj), "--claims", str(claims), "--json")
            self.assertEqual(res.returncode, 1)
            by_id = {r["id"]: r["status"] for r in json.loads(res.stdout)["results"]}
            self.assertEqual(by_id["tol_null_exact"], "verified")
            self.assertEqual(by_id["tol_null_off"], "value_not_found")
            self.assertEqual(by_id["tol_inf"], "invalid_claim")
            self.assertEqual(by_id["tol_nan"], "invalid_claim")
            self.assertEqual(by_id["tol_neg"], "invalid_claim")

            r_cli = run_script("verify_paper_numbers.py", "--root", str(proj), "--claims", str(claims), "--tolerance", "-1")
            self.assertEqual(r_cli.returncode, 2)

    def test_verify_paper_numbers_blocks_intermediate_directory_symlinks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            proj = base / "proj"
            real_sub = proj / "real"
            real_sub.mkdir(parents=True)
            (real_sub / "a.json").write_text(json.dumps({"acc": 88.8}), encoding="utf-8")
            if _try_symlink(real_sub, proj / "sym_dir", is_dir=True):
                claims = base / "c.json"
                claims.write_text(
                    json.dumps([{"id": "s1", "value": 88.8, "source": "sym_dir/a.json"}]),
                    encoding="utf-8",
                )
                res = run_script("verify_paper_numbers.py", "--root", str(proj), "--claims", str(claims), "--json")
                self.assertEqual(res.returncode, 1)
                self.assertEqual(json.loads(res.stdout)["summary"]["path_missing"], 1)

    # ------------------------------------------------------------------
    # Group E: check_submission_anonymity.py
    # ------------------------------------------------------------------
    def test_check_submission_anonymity_double_blind_vs_camera_ready(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sub = Path(tmp)
            (sub / "main.tex").write_text(
                "\\author{Alice Smith}\n"
                "\\affiliation{Example University}\n"
                "Contact: alice@uni.edu\n"
                "Code: https://github.com/alice/myrepo\n"
                "\\section*{Acknowledgments}\nThanks.\n"
                "Result: [missing: runtime]\n",
                encoding="utf-8",
            )
            r_blind = run_script("check_submission_anonymity.py", str(sub), "--json")
            self.assertNotEqual(r_blind.returncode, 0)
            p_blind = json.loads(r_blind.stdout)
            kinds = {f["kind"] for f in p_blind["findings"]}
            self.assertIn("anonymity_author", kinds)
            self.assertIn("anonymity_affiliation", kinds)
            self.assertIn("anonymity_email", kinds)
            self.assertIn("anonymity_repo_url", kinds)
            self.assertIn("anonymity_acks", kinds)
            self.assertIn("draft_placeholder", kinds)

            (sub / "main.tex").write_text(
                "\\author{Alice Smith}\n\\section*{Acknowledgments}\nThanks.\n", encoding="utf-8"
            )
            r_cam = run_script("check_submission_anonymity.py", str(sub), "--camera-ready", "--json")
            self.assertEqual(r_cam.returncode, 0, r_cam.stdout + r_cam.stderr)
            self.assertTrue(json.loads(r_cam.stdout)["ok"])
            r_blind2 = run_script("check_submission_anonymity.py", str(sub), "--json")
            self.assertNotEqual(r_blind2.returncode, 0)

    def test_check_submission_anonymity_conference_toggles_and_pdf_metadata(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sub = Path(tmp)
            (sub / "main.tex").write_text(
                r"\documentclass[sigconf]{acmart}" "\n"
                r"\usepackage[final]{neurips_2025}" "\n"
                r"\usepackage[accepted]{icml2025}" "\n"
                r"\iclrfinalcopy" "\n"
                r"\cvprfinalcopy" "\n"
                r"\def\isaccepted{1}" "\n"
                r"\hypersetup{pdfauthor={Zhang San}, pdfcreator={Lab TeX}}" "\n"
                r"\shortauthors{Zhang et al.}" "\n"
                r"\authorrunning{Z. San}" "\n",
                encoding="utf-8",
            )
            res = run_script("check_submission_anonymity.py", str(sub), "--json")
            self.assertEqual(res.returncode, 1)
            findings = json.loads(res.stdout)["findings"]
            venue_flags = [f for f in findings if f["kind"] == "anonymity_venue_flag"]
            meta_flags = [f for f in findings if f["kind"] == "anonymity_metadata"]
            self.assertGreaterEqual(len(venue_flags), 6)
            self.assertGreaterEqual(len(meta_flags), 4)

    def test_check_submission_anonymity_secrets_and_paths_in_comments_and_extra_exts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sub = Path(tmp)
            (sub / "main.tex").write_text(
                "\\author{Alice}\n"
                + "% " + "sk-" + "proj-COMMENT_SECRET_KEY_1234567890abcdef\n"
                + "% " + "E:" + "/" + "workspace" + "/alice/figs/\n"
                + "% " + "/" + "Users" + "/alice/private/\n",
                encoding="utf-8",
            )
            (sub / ".env").write_text("HF_TOKEN=" + "hf_" + "abcdefghijklmnopqrstuvwxyz1234\n", encoding="utf-8")
            (sub / "config.json").write_text(
                json.dumps(
                    {
                        "aws": "AKIA" + "IOSFODNN7EXAMPLE",
                        "pat": "github_pat_" + "11ABCDEFG_1234567890abcdef123456",
                    }
                ),
                encoding="utf-8",
            )
            # Even in --camera-ready mode, secrets & local paths (including inside comments) MUST block!
            res = run_script("check_submission_anonymity.py", str(sub), "--camera-ready", "--json")
            self.assertEqual(res.returncode, 1)
            findings = json.loads(res.stdout)["findings"]
            files_hit = {f["file"] for f in findings}
            self.assertIn("main.tex", files_hit)
            self.assertIn(".env", files_hit)
            self.assertIn("config.json", files_hit)
            self.assertTrue(any(f["kind"] == "secret" and f["file"] == "main.tex" for f in findings))
            self.assertTrue(any(f["kind"] == "local_path" and f["file"] == "main.tex" for f in findings))

    def test_check_submission_anonymity_icml_acks_thanks_and_cn_thesis(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sub = Path(tmp)
            (sub / "main.tex").write_text(
                r"\icmlauthor{Alice Smith}{mit}" "\n"
                r"\icmlaffiliation{mit}{MIT}" "\n"
                r"\begin{ack}We thank our advisor.\end{ack}" "\n"
                r"\acks{Funded by NSF Grant 1234567.}" "\n"
                r"\thanks{Supported by NSFC Grant No. 62371234.}" "\n"
                r"\section*{致谢}" "\n"
                "学号：2023010234\n"
                "指导教师：张伟教授\n"
                "攻读博士学位期间发表的学术论文\n",
                encoding="utf-8",
            )
            res = run_script("check_submission_anonymity.py", str(sub), "--json")
            self.assertEqual(res.returncode, 1)
            kinds = {f["kind"] for f in json.loads(res.stdout)["findings"]}
            for expected in (
                "anonymity_author",
                "anonymity_affiliation",
                "anonymity_acks",
                "anonymity_funding",
                "anonymity_thesis_cn",
            ):
                self.assertIn(expected, kinds)

    def test_check_submission_anonymity_brace_matched_author_email_and_urls(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sub = Path(tmp)
            (sub / "main.tex").write_text(
                r"\author{\ifanonymous Anonymous \else Alice Smith, MIT \fi}" "\n"
                "Contact for anonymous review: zhangsan@tsinghua.edu.cn\n"
                "Logs: https://wandb.ai/zhangsan/icml25\n"
                "Page: https://zhangsan-lab.github.io/our-method\n"
                "Model: https://huggingface.co/zhangsan\n"
                "Anon local real domain: anonymous@tsinghua.edu.cn\n"
                "Same line wandb+repo: https://wandb.ai/zhangsan/r2 and https://github.com/zhangsan/code1\n"
                "Same line 4open+repo: https://anonymous.4open.science/r/demo-1 and https://github.com/zhangsan/code2\n"
                "Safe placeholder email: anonymous@anonymous.org\n",
                encoding="utf-8",
            )
            res = run_script("check_submission_anonymity.py", str(sub), "--json")
            self.assertEqual(res.returncode, 1)
            findings = json.loads(res.stdout)["findings"]
            kinds = {f["kind"] for f in findings}
            self.assertIn("anonymity_author", kinds)
            self.assertIn("anonymity_email", kinds)
            self.assertIn("anonymity_wandb_url", kinds)
            self.assertIn("anonymity_repo_url", kinds)
            email_lines = {f["line"] for f in findings if f["kind"] == "anonymity_email"}
            self.assertEqual(email_lines, {2, 6})
            wandb_lines = {f["line"] for f in findings if f["kind"] == "anonymity_wandb_url"}
            repo_lines = {f["line"] for f in findings if f["kind"] == "anonymity_repo_url"}
            self.assertIn(7, wandb_lines)
            self.assertIn(7, repo_lines)
            self.assertIn(8, repo_lines)

    def test_check_submission_anonymity_self_citation_warning_and_safe_phrases(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sub = Path(tmp)
            (sub / "main.tex").write_text(
                r"\author{Anonymous Author(s)}" "\n"
                "Anonymous code: https://anonymous.4open.science/r/demo-1234\n"
                "As shown in our previous section, accuracy improves.\n"
                "In our previous work~\\cite{x}, we proposed Foo.\n",
                encoding="utf-8",
            )
            res = run_script("check_submission_anonymity.py", str(sub), "--json")
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
            payload = json.loads(res.stdout)
            self.assertEqual(payload["blocker_count"], 0)
            self.assertEqual(payload["warning_count"], 1)
            self.assertEqual(payload["findings"][0]["kind"], "anonymity_self_citation")
            self.assertEqual(payload["findings"][0]["line"], 4)

    def test_check_submission_anonymity_no_fp_linebreak_todo_macro_and_bib_warning(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sub = Path(tmp)
            (sub / "main.tex").write_text(
                r"\newcommand{\todo}[1]{}" "\n"
                r"\author{Anonymous Submission}" "\n"
                r"Table row \\% TODO: check spacing later" "\n",
                encoding="utf-8",
            )
            (sub / "refs.bib").write_text(
                "@misc{ds2025, author={Ext}, note={dataset@stanford.edu, 0000-0002-1825-0097}, year={2025}}\n",
                encoding="utf-8",
            )
            res = run_script("check_submission_anonymity.py", str(sub), "--json")
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
            payload = json.loads(res.stdout)
            self.assertEqual(payload["blocker_count"], 0)
            self.assertEqual(payload["warning_count"], 2)

            res_strict = run_script("check_submission_anonymity.py", str(sub), "--strict-warnings", "--json")
            self.assertEqual(res_strict.returncode, 1)

    def test_check_submission_anonymity_fails_empty_directory(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            res = run_script("check_submission_anonymity.py", tmp, "--json")
            self.assertEqual(res.returncode, 1)
            payload = json.loads(res.stdout)
            self.assertFalse(payload["ok"])
            self.assertEqual(payload["findings"][0]["kind"], "empty_submission_dir")


if __name__ == "__main__":
    unittest.main()
