# Route: stitch-plan

Use for research ideas, baseline/module selection, thesis topics, opening reports, advisor plans, and experiment roadmaps.

Do not use for polishing supplied prose, drafting a named section, auditing a manuscript, or maintaining a skill package.

## Procedure

1. State the target and decision checkpoint.
2. Inventory supplied evidence and missing constraints.
3. Identify the inherited task/baseline/paper family.
4. Define the exact failure mode; do not invent one after choosing a module.
5. For each candidate delta, record source, license, interface, actual change, mechanism, prediction, and required evidence.
6. Reject deltas without attribution, compatibility, feasibility, or a fair test.
7. Convert surviving deltas into minimum work packages with stop/go criteria.

## Handoffs

- If direction viability, foundations, or resource hard gates are unresolved, suggest `direction-feasibility-foundation-map` first.
- If source papers have not been triaged or audited for paper-vs-code conflicts, suggest `purpose-driven-paper-decomposition` first.
- If nested reuse blurs inherited vs. new contribution boundaries, suggest `variable-granularity-abc-research-architecture`.
- If a candidate module requires cross-domain search and train/deploy dataflow auditing, suggest `three-domain-module-search-dataflow-adaptation`.
- If thesis/review workload and innovation must be audited on separate axes, suggest `innovation-workload-dual-axis`.
- Once the component map and proposed claim chain are traceable, hand off to `story-architecture` (or directly to `claim-driven-experiment` if the story is already accepted).

## Contract

Use the `stitch-plan` headings from `static/core/output-format.md` exactly, including the process card. Under `Quality Gates`, include compliance and fair-comparison findings. Under `Missing Inputs`, list only inputs that change the decision.

If the user supplies no comparable papers or baseline evidence, produce a scoping matrix and retrieval plan rather than claiming a novel direction.

## Boundary

- Do not convert a topic, paper list, or module list into a novelty claim without a failure mode, mechanism, attribution, and falsifying test.
- Do not draft completed results when the task has only authorized scoping or planning.
- Hand off to `story-architecture` only after the component map and proposed claim chain are traceable.
