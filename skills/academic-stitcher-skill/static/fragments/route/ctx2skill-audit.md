# Route: ctx2skill-audit

Use to evaluate, distill, regression-test, or improve a skill package. The skill repository is the artifact under test, not source material for an academic paper. Load `references/ctx2skill-evaluation.md` for detailed challenger, rubric, self-play, and replay procedures.

## Modes

- **Deterministic audit** — inspect files, manifest paths, frontmatter, scripts, banned artifacts, and static route fixtures.
- **Behavior simulation** — answer a sample prompt exactly as the target route should answer it.
- **Model evaluation** — run challenger/reasoner/judge/replay only when the required framework and model API are actually available.

## Procedure

1. Build a context pack from `SKILL.md`, `manifest.yaml`, core rules, matching fragments, references, and relevant scripts.
2. Generate hard tasks requiring skill-specific routing or contracts, plus easy regressions and sibling-route lures.
3. Define binary rubrics for trigger, route, evidence state, compliance, output headings, and progressive disclosure.
4. Keep evaluators blind to the intended fix when possible.
5. Classify each failed check using one primary label from the canonical 7-category Failure Taxonomy (aligned with `references/ctx2skill-evaluation.md`): `routing`, `content-gap`, `output-contract`, `constraint-violation`, `reasoning-error`, `task-understanding`, or `evaluation-integrity`.
6. Make the smallest reusable update; never patch only the expected answer.
7. Re-run hard tasks, easy regressions, package validation (`python3 -B <CORE_SKILL_DIR>/scripts/validate_package.py`), and artifact scans.

## Behavior Simulation Contract

When asked how this skill should respond to a sample request:

1. Output the simulated route's compact `Route:` detection line first.
2. Immediately follow with that route's exact English heading sequence from `static/core/output-format.md`, starting with `## Route` then `## Process Status`.
3. Write the simulated response body in the target user's language (`zh-cn` or `en`) while keeping exact English contract headings and `## Process Status` field labels.
4. Place any compliance refusal or embedded `🔴 CHECKPOINT` strictly **inside** the target contract (`- Compliance:` under `## Route` and, when present, `## Quality Gates`)—never before `Route:` or between `Route:` and `## Route`.
5. Add `## Behavior Notes` only after the simulated response and only when requested, written in the meta-prompt's language and citing exact skill source files (`SKILL.md`, `static/core/output-format.md`, `static/fragments/language/zh-cn.md`, `references/playbook.md`).

## Contract

Exact heading order for audit mode (per `static/core/output-format.md`):
1. `## Route` | 2. `## Process Status` | 3. `## Ctx2Skill Audit` | 4. `## Failure Taxonomy` | 5. `## Replay Gate`

For behavior simulation mode, use the simulated route's contract instead.

## Boundary

Do not claim full self-play, judge success, or replay selection unless actual model calls and valid JSONL outputs exist. Process exit code alone is not a behavioral pass. Deterministic validation (`validate_package.py`, `quick_validate.py`, `unittest`) remains a separate evidence state from model evaluation.
