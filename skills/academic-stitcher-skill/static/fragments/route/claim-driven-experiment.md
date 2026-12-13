# Route: claim-driven-experiment

Use when the user explicitly asks to turn **frozen claims** (or an accepted research story) into an experiment matrix, ablation/evaluation plan, fair comparison protocol, run order, compute budget, decision gates, or a result-to-claim update loop.

If baselines/modules are not yet traceable, route to `stitch-plan` first; if components are traceable but the story/claim boundary is not frozen, route to `story-architecture` first. This route designs and audits the evidence contract; it never pretends to execute code, deploy jobs, or observe unrun results.

## Procedure

Follow the six steps below in order; for CS Track A (AI/ML) or Track B (Systems/Net/Sec/SE) evaluation checks, also load `references/cs-pipeline-orchestration.md`.

### Claim Ladder

1. **Freeze the claim ladder**: state one dominant mechanism-level claim, optional supporting claims, and anti-claims to rule out, within available budget. Tag each claim with minimum convincing evidence and its 6-state label (`supplied`, `reported`, `reproduced`, `inferred`, `proposed`, `missing`; user-pasted prior-paper metrics remain `reported`).

### Claim-Evidence-Experiment Matrix

2. **Build the matrix**:

   | Claim | State | Primary test | Comparator/control | Decisive ablation | Robustness/failure check | Metric/uncertainty | Stop/go rule |
   | --- | --- | --- | --- | --- | --- | --- | --- |

   Every run names a belief it can change; drop benchmark decoration. Require task-authentic ground truth (zero fake GT/leakage), matched preprocessing/HPO/compute budgets, and strict separation of `reported` vs. locally `reproduced` numbers.

### Experiment Blocks

3. **Create compact blocks (M0–M4)** as needed:
   - **M0 Sanity**: data split, preprocessing, metric correctness, train/test leakage check, fast toy/overfit check.
   - **M1 Baseline**: reproduce the strongest fair baseline before interpreting deltas.
   - **M2 Main**: test proposed method on primary setting with cost/overhead (FLOPs/latency/memory/P99) alongside decisive metrics.
   - **M3 Decision**: isolate claimed components, test simplicity/alternative explanations, and run falsifying ablations.
   - **M4 Polish**: multi-seed uncertainty, significance tests, robustness, qualitative failures, and appendix diagnostics only after central gates pass.

   For each block record: claim tested, rationale, dataset/workload/split, systems/controls, metrics, seeds/setup, success criterion, failure interpretation, expected artifact, priority (`MUST-RUN` vs. `NICE-TO-HAVE`), and paper placement.

### Run Order And Decision Gates

4. **Order runs and gates**: sanity → baseline → main → decision → polish. Record cost, turnaround, dependencies, stop/go thresholds, and smallest recovery action. A later positive result never repairs an earlier failed fairness, leakage, provenance, or baseline gate.

### Analysis And Failure Reflux

5. **Predeclare analysis and failure reflux**:
   - Map 5-state execution states (`planned`, `running`, `observed`, `failed`, `reproduced`) explicitly onto the 6-state claim ledger: `planned`/`running` → `proposed`; first-party local `observed` runs with inspectable logs → `reproduced (local-observed)`; `failed`/inconclusive runs → `reproduced (negative/failed)` counterevidence that narrows/refutes the claim (never deleted or hidden).
   - Predeclare seed count, uncertainty/significance summary, practical effect threshold, outlier policy, and ground-truth source before reading results.
   - An observed metric difference supports an empirical claim; causal/mechanistic claims still require isolating controls/ablations.

### Paper Placement

6. **Classify and place blocks**: tag each block (`core_discovery`, `necessary_support`, `qualification`, `robustness`, `heterogeneity`, `provenance_detail`, `alternative_inference`, `edge_case` per `references/manuscript-control.md`). Place anchor results, minimum controls, and conclusion-changing qualifications/edge cases in the main text; non-central robustness/details in SI/appendix with stable pointers; cut non-decisive runs. Map each retained block to a figure/table and exact sentence before drafting prose.

## Handoffs

Delegate to a sibling specialist only if reachable and the user confirms (`继续转交 <slug>`):

- Baselines/candidate modules untraceable → `stitch-plan`, `purpose-driven-paper-decomposition`, or `variable-granularity-abc-research-architecture`.
- Story/claim boundary not frozen → `story-architecture`.
- Transfer/dataflow contract unresolved → `three-domain-module-search-dataflow-adaptation`.
- Proof/complexity check, eval-code leakage audit, or raw-log numerical grounding needed → `cs-theory-and-experiment-audit` (local fallback: run `python3 -B <CORE_SKILL_DIR>/scripts/verify_paper_numbers.py --root <project_root> --claims <claims.json> --json` or apply the manual verification checklist in `references/cs-pipeline-orchestration.md`).
- Thesis workload vs. innovation separation after gates freeze → `innovation-workload-dual-axis`.
- Once verified results exist → `reviewer-audit` for skeptical stress-testing, and `section-draft` only at an authorized writing checkpoint.

## Contract

Exact heading order (per `static/core/output-format.md`):
1. `## Route` | 2. `## Process Status` | 3. `## Claim Ladder` | 4. `## Claim-Evidence-Experiment Matrix` | 5. `## Experiment Blocks` | 6. `## Run Order And Decision Gates` | 7. `## Analysis And Failure Reflux` | 8. `## Paper Placement` | 9. `## Missing Inputs`

Every central claim requires at least one primary test and one falsifying/narrowing check. `## Analysis And Failure Reflux` must separate planned vs. observed evidence and specify what happens if the central gate fails.

## Boundary

- Never fabricate results, seeds, significance, or run outcomes; never cherry-pick seeds, delete failed runs, substitute another model/LLM output for task ground truth, or weaken comparators.
- Never claim a score difference proves a mechanism without isolating controls/ablations.
- Do not use for generic software QA, remote deployment scripts, or prose polishing.
