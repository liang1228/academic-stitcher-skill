# Route: section-draft

Use to create one or more named manuscript sections from supplied notes, figures, tables, results, citations, or an approved plan, OR to **substantially rebuild** a rough draft by integrating new results/artifacts that change its scientific content.

Do not use when the primary task is improving structure, flow, tone, or language of usable existing prose without integrating new unrepresented evidence; use `nature-polish` instead.

## Procedure

1. Load every requested section fragment (including CS aliases `design`→`method.md`, `results`/`evaluation`→`experiments.md`, `limitations`→`conclusion.md`). Load `references/manuscript-control.md` for full-section drafts, structural rebuilds, Results allocation, or multi-round work (a short single-paragraph snippet with unambiguous evidence needs only source-fidelity checks). Load `references/cs-pipeline-orchestration.md` for CS Track A/B/C venue/thesis blueprints.
2. State each section's job, one-sentence bounded argument, primary reader question, and terminology lock.
3. Run the `S5` Alignment Checkpoint inside `## Section Outline`. If high-leverage framing, lead claim, result order, or terminology is ambiguous, stop at `confirm` (`Gate: hold`) before full prose; if central evidence/provenance is missing, stop at `hold` (`Gate: hold`).
4. Build a `## Source Trace` before drafting (`supplied`/`reported`/`reproduced`/`inferred`/`proposed`/`missing`, keeping pasted prior-paper numbers `reported`).
5. For `Results`/`experiments` or a full manuscript, classify result blocks and allocate main text, captions, Methods, and SI before writing.
6. Assign one job per paragraph and apply the deletion check to additions.
7. Draft only trace-supported details; retain `[missing: ...]` placeholders for absent evidence.
8. Return `## Claim-Evidence Map` (record any consistency-sweep findings in `## Section Outline` or `## Missing Inputs`) and the smallest missing-input list.

## Handoffs

- If the argument spine or claim boundary is broken → hand off to `story-architecture`.
- For CS Track A/B/C page blueprints, 3-layer citation audit, figure spec, or double-blind check → suggest `cs-latex-citation-and-figure-ops` (`继续转交 cs-latex-citation-and-figure-ops`); local fallback: run `python3 -B <CORE_SKILL_DIR>/scripts/audit_latex_citations.py` and `check_submission_anonymity.py` (or use the manual checklist in `references/cs-pipeline-orchestration.md`).
- Once prose is complete and only flow/tone/concision refinement is needed → hand off to `nature-polish`.

## Contract

Exact heading order (per `static/core/output-format.md`):
1. `## Route` | 2. `## Process Status` | 3. `## Section Outline` | 4. `## Source Trace` | 5. `## Draft` | 6. `## Claim-Evidence Map` | 7. `## Missing Inputs`

Put the Alignment Checkpoint (`proceed`/`confirm`/`hold`) in `## Section Outline`. When `confirm`, `hold`, or `blocked` pauses full prose, keep `## Draft` in place with a one-line bounded stub (e.g., `[Held at S5 Alignment Checkpoint: confirm required before full prose]`). A permitted `Draft` may contain `[missing: ...]` placeholders and must never make missing results sound complete.

## Boundary

- Draft only from the supplied source trace or an approved upstream artifact.
- Never invent results, citations/BibTeX from memory, causal mechanisms, authorship, or certainty unsupported by the trace.
- If the source trace is incomplete, stop at a bounded draft with placeholders or a held outline and a missing-input checkpoint.
