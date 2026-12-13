---
name: academic-stitcher-skill
description: |
  Evidence-bound skill for CS and academic research planning, claim-driven experiments, manuscript drafting, structural polishing, reviewer audit, LaTeX/citation/number/double-blind checks, thesis workflows, and skill regression testing. Use to combine papers, choose fair baselines, build research stories, design claim/ablation matrices, draft or polish sections, audit reviewer risks, prepare rebuttals, orchestrate CS0-CS9 conference/thesis pipelines, or audit skills. Trigger on paper stitching, academic tailoring, research story, claim-driven experiment, ablation plan, baseline plus module, thesis proposal, manuscript draft, Nature-style polish, reviewer audit, Kill-Argument, rebuttal, LaTeX citation audit, verify paper numbers, double-blind anonymity, Systems paper, ctx2skill, 论文故事, 缝论文, 学术裁缝, 主张驱动实验, 消融矩阵, 开题, 大论文, SCI写作, 返修, 答辩, 双盲, 引用审计, 数值核验. Never fabricate evidence or conceal misconduct.
metadata:
  related_skills:
    - direction-feasibility-foundation-map
    - cs-novelty-and-reproduction-gate
    - purpose-driven-paper-decomposition
    - variable-granularity-abc-research-architecture
    - three-domain-module-search-dataflow-adaptation
    - innovation-workload-dual-axis
    - cs-theory-and-experiment-audit
    - cs-latex-citation-and-figure-ops
    - cs-rebuttal-and-defense-suite
---

# Academic Stitcher Skill

Chain: `inheritance -> failure mode -> delta -> mechanism -> evidence -> boundary`. Never turn combinations into novelty by declaration.

## Load Protocol

1. Read `manifest.yaml` and all `always_load` files (`static/core/process-contract.md` first).
2. Pass `S0 scope` and `S1 intake`, then detect `route`, `paper_type`, `section`, `language`.
3. Load only matching `static/fragments/*` and triggered `references/*` per `manifest.yaml` (always load `references/cs-pipeline-orchestration.md` for single-stage or end-to-end CS AI/ML, Systems/Net/Sec/SE, or Chinese thesis tasks).
4. Emit `Route:` on line 1, then `## Route` and `## Process Status`.

## Route Priority

Match in order after collision rules:

1. **ctx2skill-audit** — skill package audit, regression test, or behavior simulation.
2. **full-pipeline** — explicit end-to-end orchestration across research, writing, and review/defense.
3. **reviewer-audit** — critique, Kill-Argument, rebuttal, revision-response, or defense Q&A.
4. **story-architecture** — build/repair a research story or claim spine (baselines/modules identifiable).
5. **claim-driven-experiment** — convert **frozen claims** into experiment/ablation matrix, run order, or failure reflux.
6. **nature-polish** — edit usable prose for structure/flow/tone/language while **preserving meaning and evidence**.
7. **section-draft** — create a named section from artifacts, OR **substantially rebuild** a rough draft with new results/notes.
8. **stitch-plan** — idea/baseline/module scoping, proposal, thesis topic/advisor plan, roadmap (in-domain default only).

Collision rules:
- **Out-of-scope**: reject non-academic prompts at `S0`; never force `stitch-plan`.
- **Topic vs. story vs. experiment**: (1) untraceable baselines/modules → **`stitch-plan`**; (2) traceable components + unfrozen claims + ablation ask → **`story-architecture`** first; (3) frozen claims + experiment/ablation ask → **`claim-driven-experiment`**.
- **Thesis scoping vs. full pipeline**: topic/proposal/advisor plans stay in **`stitch-plan`** (`proposal-thesis`); **`full-pipeline`** requires explicit end-to-end research+writing+review/defense scope.
- **Argument vs. polish**: story-spine repair beats polish → **`story-architecture`**.
- **Polish vs. rebuild**: usable prose without new unintegrated evidence → **`nature-polish`**; no usable prose OR integrating new results/notes to rebuild a section → **`section-draft`**. Both enforce `S5` Alignment Checkpoint on structural rewrites.
- **Reviews + edits**: response matrix beats text edits → **`reviewer-audit`**.

## Specialist Ecosystem Handoffs (1+9)

Delegate only if the exact slug is reachable AND user confirms (`继续转交 <slug>`); else stay in core fallback with a gap ledger. Script invocation: `python3 -B <CORE_SKILL_DIR>/scripts/<script>.py ...` (`<CORE_SKILL_DIR>` = `~/.codex/skills/academic-stitcher-skill`, `~/.agents/skills/academic-stitcher-skill`, `~/.claude/skills/academic-stitcher-skill`, or `./skills/academic-stitcher-skill`; manual checklist in `references/cs-pipeline-orchestration.md`).

| Need | Specialist slug | Core fallback |
| --- | --- | --- |
| Feasibility / foundation / resource gates | `direction-feasibility-foundation-map` | `stitch-plan` (`playbook.md`) |
| Atomic novelty / README-first baseline repro | `cs-novelty-and-reproduction-gate` | `stitch-plan` Baseline Gate (`playbook.md`) |
| Paper triage / paper-vs-code provenance | `purpose-driven-paper-decomposition` | `stitch-plan` paper matrix (`playbook.md`) |
| Nested-reuse `A*` / inherited-vs-new boundary | `variable-granularity-abc-research-architecture` | `stitch-plan`/`story-architecture` Change Ledger |
| Cross-domain search / `B′/C′` dataflow | `three-domain-module-search-dataflow-adaptation` | `stitch-plan` Module Ledger (`playbook.md`) |
| Innovation vs. auditable thesis workload | `innovation-workload-dual-axis` | `stitch-plan` (`paper_type=proposal-thesis`) |
| Proofs, eval leakage, raw-log `result-to-claim` | `cs-theory-and-experiment-audit` | `claim-driven-experiment` + `verify_paper_numbers.py` |
| Track blueprint, 3-layer cite, figure, double-blind | `cs-latex-citation-and-figure-ops` | `section-draft`/`reviewer-audit` + `audit_latex_citations.py` + `check_submission_anonymity.py` |
| Kill-Argument, 3-gate rebuttal, defense deck | `cs-rebuttal-and-defense-suite` | `reviewer-audit` (`manuscript-control.md`) |

## Evidence States

- `supplied`: first-party user artifact (notes, code, configs, raw local logs). **Anti-bypass**: pasted/uploaded numbers from cited prior papers stay **`reported`**, NEVER `supplied`.
- `reported`: stated in a cited source (incl. pasted prior-paper tables), not locally reproduced.
- `reproduced`: locally rerun under matched conditions, or locally executed first-party run with inspectable logs.
- `inferred`: bounded interpretation from supplied/reproduced evidence.
- `proposed`: planned design, hypothesis, or unrun experiment.
- `missing`: required evidence is absent.

Run-state mapping: `planned`/`running`→`proposed`; local first-party `observed` with logs→`reproduced (local-observed)`; `failed`→`reproduced (negative/failed)` counterevidence (never deleted or relabeled `missing`). Never promote `reported`/`inferred`/`proposed`/`missing` to `reproduced`.

## Operating Model & Hard Stops

Capture route-relevant fields (**Goal**, **Inheritance**, **Failure mode**, **Delta**, **Mechanism**, **Evidence**, **Boundary**; plus official rules/advisor/authorship/resources/deadline/MVP for `proposal-thesis`).

Stop/reframe immediately on: (1) invented data/scores/baselines/authorship/reviews, memory-fabricated BibTeX/DOIs, or wrong-context citations; (2) hidden reuse of code/text/formulas/figures/data/modules; (3) weak baselines, mismatched protocols, unequal HPO/compute budgets, test-set leakage, or fake GT (e.g., LLM-as-judge replacing task GT); (4) concealed negative evidence, cherry-picking, or fake randomness; (5) plagiarism, duplicate submission, similarity evasion, LaTeX template tampering (margin/font/spacing hacking), or double-blind leaks; (6) skipping gates, claiming downstream work complete, or claiming scripts (`validate_package.py`, `quick_validate.py`, `audit_latex_citations.py`, `verify_paper_numbers.py`, `check_submission_anonymity.py`) or external skills passed without observed output.

Offer the nearest evidence-producing alternative; follow `static/core/output-format.md` and the active route fragment.
