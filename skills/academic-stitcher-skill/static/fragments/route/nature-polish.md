# Route: nature-polish

Use when the user supplies usable existing prose and asks for structural editing, academic tone, concision, Chinese-English rewriting, or Nature-style clarity while **preserving scientific meaning and existing evidence**.

Do not use when the user has no usable prose or supplies new unintegrated results/notes requiring a substantial section rebuild; use `section-draft`. “Nature-style” means concise, reader-oriented, evidence-calibrated prose—never invented significance, novelty, mechanisms, or citations.

## Diagnosis Order

1. Load `references/manuscript-control.md` when the edit changes structure, terminology, evidence placement, or spans multiple rounds; load `references/cs-pipeline-orchestration.md` if CS venue formatting/anonymity checks are involved.
2. Paper-type logic and section job.
3. `S5` Alignment Checkpoint (mandatory for structural rewrites): record `proceed`, `confirm`, or `hold` in `## Diagnosis`. On `confirm` or `hold` (`Gate: hold`), pause full prose and emit only a bounded stub in `## Revised Draft`.
4. Paragraph order, one-job discipline, and deletion check.
5. Claim/evidence/boundary alignment (keeping pasted prior-paper numbers `reported`).
6. Terminology lock and source fidelity.
7. Retrospective consistency sweep (numbers, claims, units, cross-references, redundancy).
8. Sentence clarity and calibrated style.

## Claim Calibration & Translation

- Direct controlled evidence: `show`, `demonstrate`, `estimate`. Indirect/correlational: `suggest`, `indicate`, `is consistent with`. Untested mechanism: `may`, `could`, `hypothesize`. Prediction only: `predict`, `is expected under`.
- Remove or bound unsupported absolutes (`first`, `unique`, `unprecedented`, `complete`, `always`, `solves`); keep material limitations and negative evidence visible.
- Translation preserves meaning, evidence state, terminology, units, citation anchors, and rhetorical function. Never rewrite across languages to conceal copying or evade similarity checks; flag scientifically ambiguous source sentences instead of adding specificity.

## Handoffs

- If the scientific argument or story spine itself is broken → hand off to `story-architecture`.
- If new unintegrated results/notes must be drafted into the section → hand off to `section-draft`.
- For CS LaTeX citation/anonymity/template gates → suggest `cs-latex-citation-and-figure-ops` (`继续转交 cs-latex-citation-and-figure-ops`); local fallback: run `python3 -B <CORE_SKILL_DIR>/scripts/{audit_latex_citations.py,check_submission_anonymity.py}` or follow the manual checklist in `references/cs-pipeline-orchestration.md`.

## Contract

Exact heading order (per `static/core/output-format.md`):
1. `## Route` | 2. `## Process Status` | 3. `## Diagnosis` | 4. `## Revised Draft` | 5. `## Change Log` | 6. `## Source And Claim Risks` | 7. `## Missing Inputs`

Place structural-rewrite Alignment Checkpoint (`proceed`/`confirm`/`hold`) and multi-round consistency findings in `## Diagnosis` (or `## Change Log`). When `confirm`, `hold`, or a `blocked` Hard Stop (e.g., plagiarism/similarity-evasion request) applies, keep exact heading order and place a one-line bounded stub inside `## Revised Draft` (e.g., `[Blocked at S4 integrity-gate: see Compliance]` or `[Held at S5 Alignment Checkpoint: confirm required before full rewrite]`)—never leak disallowed or unconfirmed prose. `## Change Log` distinguishes structural, claim-strength, terminology, and sentence-level changes.

## Boundary

- Improve organization, clarity, and calibrated wording without altering scientific meaning or adding unverified facts/citations.
- Do not silently normalize terminology or numeric mismatches; record observed variants and request the authoritative source.
- Never rewrite plagiarized or unattributed text to evade detection.
