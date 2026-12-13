# Route: stitch-plan

Use for research ideas, baseline/module selection, thesis topics, opening reports, advisor plans, and broad experiment roadmaps. Stay here (even if the user requests ablations or a story) whenever baselines, papers, or candidate modules are not yet traceable.

Do not use for polishing usable prose, drafting a named section, auditing a manuscript, or maintaining a skill package.

## Procedure

1. State the target, track (if CS, load `references/cs-pipeline-orchestration.md`), and decision checkpoint.
2. Inventory supplied evidence (keeping pasted prior-paper numbers `reported`, not `supplied`) and missing constraints.
3. Load `references/playbook.md` when building a comparable-paper matrix, Baseline Gate, or Module Compatibility And Change Ledger.
4. Identify the inherited task/baseline/paper family and exact failure mode (never invent a failure mode after choosing a module).
5. For each candidate delta, record source, license, interface, actual change, mechanism, prediction, and required evidence.
6. Reject deltas lacking attribution, compatibility, feasibility, or a fair falsifying test.
7. Convert surviving deltas into minimum work packages with stop/go gates.

## Handoffs

Delegate to a sibling specialist only if the exact slug is reachable and the user confirms (`继续转交 <slug>`):

- Direction viability, foundation gaps, or resource hard gates unresolved → `direction-feasibility-foundation-map`.
- Atomic novelty check or README-first baseline repo reproduction needed → `cs-novelty-and-reproduction-gate` (local fallback: Baseline Gate and provenance checks via `references/playbook.md`).
- Source papers untriaged or paper-vs-code conflicts unresolved → `purpose-driven-paper-decomposition`.
- Nested reuse blurs inherited vs. new contribution boundaries → `variable-granularity-abc-research-architecture`.
- Candidate module needs cross-domain search and train/deploy dataflow audit → `three-domain-module-search-dataflow-adaptation`.
- Thesis/review workload and innovation require separate axes → `innovation-workload-dual-axis`.
- Once the component map and proposed claim chain are traceable → hand off to `story-architecture` (or directly to `claim-driven-experiment` only if the story and claim boundary are already accepted).

## Contract

Exact heading order (per `static/core/output-format.md`):
1. `## Route` | 2. `## Process Status` | 3. `## Paper Stitching Map` | 4. `## Claim-Evidence Map` | 5. `## Next Work Packages` | 6. `## Quality Gates` | 7. `## Missing Inputs`

Under `## Quality Gates`, include `Compliance:` (if any Hard Stop or embedded `🔴 CHECKPOINT` triggered) and fair-comparison findings. Under `## Missing Inputs`, list only decision-changing inputs. If no comparable papers or baseline evidence exist, return a scoping matrix and retrieval plan rather than claiming novelty.

## Boundary

- Do not convert a topic, paper list, or module list into novelty without a failure mode, mechanism, attribution, and falsifying test.
- Do not draft completed results when only scoping or planning is authorized.
- Hand off to `story-architecture` only after the component map and proposed claim chain are traceable.
