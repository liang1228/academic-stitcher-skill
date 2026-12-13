# Route: full-pipeline

Use ONLY when the user explicitly requests end-to-end orchestration spanning research planning, writing, and review/defense (do not route single-checkpoint thesis scoping or opening-report planning here—use `stitch-plan` with `paper_type=proposal-thesis`). This route coordinates checkpoints across routes; it never marks downstream stages complete merely because an upstream plan exists.

## Unified Stage Alignment (`S0–S8` ↔ `Stage 1–9` ↔ `CS0–CS9`)

Every turn passes the per-turn execution contract `S0–S8` (`static/core/process-contract.md`). Track macro progress via the aligned lifecycle below; for CS conference (AI/ML or Systems) or Chinese graduate thesis pipelines, load `references/cs-pipeline-orchestration.md` for full `CS0–CS9` ownership, script gates, and reflux rules:

| Macro Stage | Core Focus | CS Lifecycle (`CS0–CS9`) | Primary Owner / Route |
| --- | --- | --- | --- |
| Stage 1 | Intake, track/venue rules, direction & resource gates | `CS0` Direction | `stitch-plan` / `direction-feasibility-foundation-map` |
| Stage 2 | Atomic novelty, baseline repo repro, comparable-paper matrix | `CS1` Novelty & Repro + `CS2` Paper Evidence | `stitch-plan` / `cs-novelty-and-reproduction-gate` + `purpose-driven-paper-decomposition` |
| Stage 3 | Inheritance/failure/delta/mechanism & `B′/C′` transfer | `CS3` Architecture & Transfer | `stitch-plan` / `variable-granularity-abc-*` + `three-domain-module-*` |
| Stage 4 | Story spine, claim boundary & innovation/workload gate | `CS4` Story & Workload | `story-architecture` + `innovation-workload-dual-axis` |
| Stage 5 | Experiment matrix (M0–M4), run order & failure reflux | `CS5` Experiment Plan | `claim-driven-experiment` |
| Stage 6 | Proof/code leakage audit & pre-writing log verification | `CS6` Theory & Result Audit | `cs-theory-and-experiment-audit` + `verify_paper_numbers.py` |
| Stage 7 | Section architecture, source trace, drafting & polishing | `CS7` Venue Writing & Polish | `section-draft` / `nature-polish` + `references/manuscript-control.md` |
| Stage 8 | Pre-submission adversarial review, LaTeX, post-writing number re-audit & anonymity gate | `CS8` Pre-Submit Audit, LaTeX, Numbers & Anonymity | `reviewer-audit` + `cs-latex-citation-and-figure-ops` + all 3 scripts |
| Stage 9 | Post-review rebuttal, revision verification, talk/defense & final camera-ready check | `CS9` Rebuttal, Defense & Camera-Ready | `cs-rebuttal-and-defense-suite` + `reviewer-audit` |

## Gate Rules

- For CS pipelines, run all 3 bundled deterministic scripts via `python3 -B <CORE_SKILL_DIR>/scripts/{audit_latex_citations.py,verify_paper_numbers.py,check_submission_anonymity.py}` (including post-writing `verify_paper_numbers.py` re-audit at Stage 8/`CS8`), or apply the manual fallback checklist in `references/cs-pipeline-orchestration.md`.
- A later stage never repairs an upstream failed evidence, integrity, provenance, or fairness gate by rhetoric; failed gates reflux upstream (e.g., `CS8`/`CS9` numeric or fatal flaw → `CS5`/`CS6`/`CS7`, then re-run `CS8`).
- Venue and institutional rules must be current and explicitly sourced; baselines must be fair and comparable.
- Stop at the user's named checkpoint (if none named, complete the current macro stage and name the next observable gate).

## Contract

Exact heading order (per `static/core/output-format.md`):
1. `## Route` | 2. `## Process Status` | 3. `## Current Stage` | 4. `## Evidence Ledger` | 5. `## Work Plan` | 6. `## Quality Gates` | 7. `## Next Checkpoint`

`## Current Stage` states both the macro stage (`Stage 1–9` / `CS0–CS9`) and what has vs. has not been executed. `## Quality Gates` includes `Compliance:` whenever a Hard Stop or embedded `🔴 CHECKPOINT` triggers. `## Next Checkpoint` names one observable artifact or user decision.

## Boundary

- Coordinates stages; never turns unrun stages into completed work by emitting a plan.
- Any held evidence, integrity, provenance, fairness, or anonymity gate blocks downstream drafting and `ready_to_submit` language.
- Stop at the authorized checkpoint and expose the next observable artifact.
