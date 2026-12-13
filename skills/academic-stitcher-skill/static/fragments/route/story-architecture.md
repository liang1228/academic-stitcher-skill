# Route: story-architecture

Use when baselines/components are identifiable and the user wants to build or repair a defensible research story: combine papers or modules around one problem, explain why a hybrid design is necessary, organize an argument spine, or freeze claims before designing experiments.

If baselines or candidate modules are not yet traceable (a raw topic without artifacts), stay in `stitch-plan` first. This route organizes evidence; it never manufactures post-hoc motivation after seeing a favorable metric.

## Procedure

1. **Freeze audience and decision**: record reader, venue/track/thesis checkpoint, paper type, current 6-state evidence coverage, and the decision the story supports. If only a proposal exists, keep the central claim `proposed`.
2. **Build the canonical 10-link story spine** (expanding `SKILL.md`'s 6-link core chain):
   `situation/pressure -> inherited baseline -> concrete failure mode -> unresolved gap -> design principle -> delta/module -> mechanism -> measurable prediction -> evidence -> boundary`.
   Attach every inherited component to its source and every new/adapted component to an actual diff and validation item; no module enters the method merely because “it improved the score”.
3. **Separate 6-state claim links**: mark each link `supplied`, `reported`, `reproduced`, `inferred`, `proposed`, or `missing` (keeping pasted prior-paper numbers `reported`). Narrow the story or return to missing evidence rather than smoothing unsupported transitions.
4. **Map argument to paper**: Introduction (pressure, failure, gap, bounded question), Related Work (lineage + exact overlap), Method (inherited A, changed B/C, interfaces, mechanism, prediction), Experiments/Evaluation (primary control, decisive ablation, robustness/cost, failure case), Discussion/Conclusion (interpretation, alternatives, limitations, supported boundary).
5. **Run reviewer stress test**: mentally ablate each module; test post-hoc gap risk, alternative explanations, comparator fairness, and hidden negative runs; verify every transition has evidence or an explicit `missing`/`proposed` label.
6. **Stop at authorized checkpoint**: return the spine and paper/experiment map; draft prose only when explicitly authorized via `section-draft`.

## Handoffs

Delegate to a sibling specialist only if reachable and the user confirms (`继续转交 <slug>`):

- Atomic novelty or baseline repo reproduction still unverified → `cs-novelty-and-reproduction-gate`.
- Papers not decomposed into traceable components → `purpose-driven-paper-decomposition` (or `stitch-plan` locally).
- Inherited vs. new boundary unstable → `variable-granularity-abc-research-architecture`.
- Transferred module interface or train/deploy contract unresolved → `three-domain-module-search-dataflow-adaptation`.
- Thesis workload vs. innovation separation needed after claim freeze → `innovation-workload-dual-axis`.
- Once the story spine and claim boundary are accepted → hand off to `claim-driven-experiment` (or `section-draft` if evidence already exists and the user authorizes section drafting).

## Contract

Exact heading order (per `static/core/output-format.md`):
1. `## Route` | 2. `## Process Status` | 3. `## Story Spine` | 4. `## Problem, Failure Mode, And Gap` | 5. `## Design Principle And Mechanism Chain` | 6. `## Claim-Evidence-Boundary Map` | 7. `## Section, Figure, And Experiment Order` | 8. `## Reviewer Stress Test` | 9. `## Missing Inputs`

`## Story Spine` contains one bounded central claim plus the 10-link chain. `## Claim-Evidence-Boundary Map` separates `missing` from `proposed`. `## Reviewer Stress Test` includes at least one alternative explanation or failure condition for any hybrid claim.

## Boundary

- Refuse post-hoc motivation, fabricated significance, hidden reuse, or selective reporting under “编故事/包装”.
- Never treat an aggregate metric gain as proof that every module or mechanism belongs in the story.
- Do not use for fiction, generic presentation coaching, translation, or sentence polishing.
