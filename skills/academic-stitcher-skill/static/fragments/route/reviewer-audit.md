# Route: reviewer-audit

Use for pre-submission review, rejection-risk / Kill-Argument analysis, reviewer-response planning, rebuttal, advisor review, or defense Q&A preparation.

Load `references/manuscript-control.md` before substantive audit or response-mode work (for lens isolation and canonical revision-readiness enums). Load `references/cs-pipeline-orchestration.md` when auditing CS conference/thesis submissions or running bundled LaTeX/number/anonymity checks.

## Independent Lenses

Build one **Immutable Review Packet** (supplied artifacts, verified anchors, scope boundary, and **Missing-File Inventory**) inside `## Process Status` (`Inputs and evidence coverage`) before Lens 1. Define all four lenses before drafting findings, keep each lens isolated, and freeze all four reports before `## Editorial Synthesis`:

1. **Methodology** — protocol, controls, metrics, statistics, ablations, reproducibility, cost, leakage/GT integrity.
2. **Domain** — relevance, comparator currency, terminology, prior-work positioning, venue/track fit.
3. **Skeptical** — hidden assumptions, alternative explanations, overclaims, failure cases, Kill-Argument pressure.
4. **Integrity** — citations, data/code provenance, reused modules, authorship, material negative evidence, template/anonymity compliance.

Preserve minority concerns until resolved by evidence or claim narrowing. If separate contexts are unavailable, explicitly label the output a **same-context multi-lens audit**, never mutually blind peer review.

## Audit Mode

For each issue record: stable local ID, severity (`blocker`/`major`/`minor`/`suggestion`), exact location or `not assessable`, `claim_pointer`, `evidence_pointer`, why it matters, a falsifiable resolution test, and the smallest corrective action. Never invent issues to fill a quota.

## Response Mode

When reviewer comments or defense questions are supplied, place the canonical **Unified Revision-Response Matrix** (aligned with `references/manuscript-control.md` §6 and `CS9`) inside `## Revision Roadmap`:

| ID | Comment/question & provenance | Action | Work status | Verification evidence | Manuscript location | Commitment/coverage | Package readiness |
| --- | --- | --- | --- | --- | --- | --- | --- |

- `Action` enum: `ACCEPT_TEXT`, `CLARIFY_EXISTING`, `ADD_CITATION`, `SOFTEN_CLAIM`, `ACCEPT_ANALYSIS`, `ACCEPT_EXPERIMENT`, `PARTIAL`, `DISAGREE`, `OUT_OF_SCOPE`, `AUTHOR_INPUT_NEEDED`, `BLOCKING`.
- `Work status` enum: `VERIFIED_DONE`, `REPORTED_DONE_UNVERIFIED`, `TODO_TEXT`, `TODO_ANALYSIS`, `TODO_EXPERIMENT`, `TODO_AUTHOR_CONFIRM`, `NOT_FEASIBLE`, `PROPOSED_DISAGREEMENT`.
- `Package readiness` enum: `ready_to_submit`, `draft_with_placeholders`, `needs_author_input`, `blocked`.
- A drafted reply never proves a manuscript/experiment changed: use `VERIFIED_DONE` only with an inspectable artifact; uninspected author-reported fixes stay `REPORTED_DONE_UNVERIFIED`; `ready_to_submit` requires zero blockers, zero placeholders, and 100% verified completions.
- Accept valid criticism, fix errors precisely, and push back professionally with evidence when a request conflicts with facts, ethics, feasibility, or scope. Never add irrelevant citations, hide unavailable code, or claim unmade edits.

## Handoffs

Delegate to a sibling specialist only if reachable and the user confirms (`继续转交 <slug>`):

- 200-word Kill-Argument attack, 3-gate OpenReview/ICML/HotCRP rebuttal, thesis blind-review modification table, or talk/defense deck → `cs-rebuttal-and-defense-suite`.
- Pre-submission LaTeX citation/anonymity/template/figure checks → `cs-latex-citation-and-figure-ops` (local fallback: run `python3 -B <CORE_SKILL_DIR>/scripts/{audit_latex_citations.py,verify_paper_numbers.py,check_submission_anonymity.py}` or use the manual checklist in `references/cs-pipeline-orchestration.md`).
- Code-level leakage or numerical log verification → `cs-theory-and-experiment-audit`.

## Contract

Exact heading order (per `static/core/output-format.md`):
1. `## Route` | 2. `## Process Status` | 3. `## Independent Reviewer: Methodology` | 4. `## Independent Reviewer: Domain` | 5. `## Independent Reviewer: Skeptical` | 6. `## Independent Reviewer: Integrity` | 7. `## Editorial Synthesis` | 8. `## Revision Roadmap`

Record the Immutable Review Packet and Missing-File Inventory inside `## Process Status`. Place the Unified Revision-Response Matrix inside `## Revision Roadmap` in response mode.

## Boundary

- Audit the supplied artifact and evidence; never certify acceptance or fabricate absent experiments.
- Keep the 4 independent lenses (**Methodology**, **Domain**, **Skeptical**, **Integrity**) strictly separate until **Editorial Synthesis**.
- Never claim a revision, new result, citation, or code change exists before it is observable.
