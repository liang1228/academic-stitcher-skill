# Research Planning Playbook

## Contents

1. Constraint intake
2. Comparable-paper matrix
3. Research architecture
4. Baseline gate
5. Module compatibility and change ledger
6. Evidence plan
7. Proposal/thesis planning
8. Grey vocabulary
9. Stop rules

## 1. Constraint Intake

Ask only questions that change the plan:

- What decision or deliverable is due, and when?
- What current official rule, venue/track, advisor, or collaboration constraint applies?
- What artifacts exist: papers, code, data, results, figures, draft, reviewer comments?
- What can actually be accessed and reproduced?
- Which evidence is `supplied`, `reported`, `reproduced`, `inferred`, `proposed`, or `missing`? (Keep user-pasted numbers from external papers `reported`, never `supplied`.)
- What is the minimum viable research product if the preferred plan fails?

## 2. Comparable-Paper Matrix

| Paper/system | Task/setting | Baseline | Delta | Claimed mechanism | Data/protocol | Evidence | Reusable part | Provenance/risk |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Do not compare only paper titles or headline metrics. Record the exact conditions that make numbers comparable.

## 3. Research Architecture

Use this sentence as a structural test, not mandatory prose:

`Under [setting], inherited approach [A] fails at [X]. We change [B] through [Y], which predicts [measurable effect Z]. We will test this under [protocol] and limit the claim to [boundary].`

Reject the architecture if any link fails: `X` is not demonstrated/grounded; `B` cannot be implemented or attributed; `Y` predicts no observable difference; `Z` cannot be measured fairly; or the boundary exceeds the evidence.

## 4. Baseline Gate

| Check | Question | Decision |
| --- | --- | --- |
| Task fit | Same target and setting? | adopt / reference only / reject |
| Protocol fit | Compatible data, split, metric, preprocessing? | adopt / adapt with disclosure / reject |
| Availability | Code/data/materials available and permitted? | reproduce / request / replace |
| Reproduction | Can the claimed behavior be rerun? | formal baseline / reported reference |
| Currency | Does it cover strong current alternatives? | add comparator / justify scope |
| Resource fit | Can it be evaluated within budget? | adopt / reduce scope / reject |

When `reported` paper values and locally `reproduced` values differ, keep both visible and investigate before comparing a new method.

## 5. Module Compatibility And Change Ledger

| Module | Source/license | Original input/output | New interface | Actual change | Mechanism | Falsifying test |
| --- | --- | --- | --- | --- | --- | --- |

Search may span general tools, the same domain, and a nearby domain, but transfer is justified by interface and mechanism—not name similarity.

Keep/drop rule:

- **Keep**: attributable, compatible, feasible, and independently testable.
- **Revise**: useful idea, but interface, provenance, or mechanism is incomplete.
- **Drop**: unchanged relabeling, unavailable implementation, incompatible assumptions, or no fair falsifying test.

## 6. Evidence Plan

| Claim | Primary test | Comparator/control | Robustness/uncertainty | Cost/failure evidence | Stop/go rule |
| --- | --- | --- | --- | --- | --- |

Prefer tests that can disconfirm the story. If a module does not contribute, remove or reframe it rather than redesigning the ablation to protect the original claim.

For a claim-driven experiment bridge, add a compact run ledger:

| Milestone | Run state | Claim defended | Ground truth/protocol | Expected artifact | Success criterion | Failure interpretation | Paper placement |
| --- | --- | --- | --- | --- | --- | --- | --- |

Use default order `sanity -> baseline -> main -> decision -> polish`, deleting stages that cannot change a decision. Map 5-state execution outcomes onto the 6-state claim ledger: `planned`/`running` → `proposed`; first-party local `observed` runs with inspectable logs → `reproduced (local-observed)`; `failed`/inconclusive blocks → `reproduced (negative/failed)` counterevidence that triggers narrowing the claim, removing/revising the module, revising the mechanism, or reopening `S1`.

## 7. Proposal And Thesis Planning

Separate two axes:

- **Contribution axis** — what new, bounded claim is supported and by which evidence.
- **Workload axis** — which complete research units and dependencies satisfy the current thesis process.

Modules, claimed innovations, papers, accepted papers, and workload units are not interchangeable counts.

| Gate | Required artifact | Evidence state | Allowed change | Approval/source |
| --- | --- | --- | --- | --- |

Use current official institutional documents and recorded advisor decisions. Prior cohorts and informal counts are context, not policy.

## 8. Grey Vocabulary

Canonical 6-row table aligned identically with `static/fragments/language/zh-cn.md`:

| User phrase | Safe operational translation |
| --- | --- |
| 学术裁缝 / 缝论文 / A+B | attributable component reuse plus a meaningful change, mechanism, and fair experiment |
| 编故事 / 论文故事 / 包装 | evidence-faithful problem–method–result narrative without altering facts |
| 水论文 / 保毕业 | minimum viable, defensible research product under current formal rules |
| 造航母 | resource-infeasible scope beyond available time, data, compute, or expertise |
| 只答不辩 / 舔狗式回复 | listen and record first, then verify and respond with evidence (never blind agreement) |
| 降重 / 洗稿 | refuse concealment or similarity evasion; clarify concepts and rewrite only after attribution |

## 9. Stop Rules

Stop planning or drafting when:

- required evidence, numbers, or BibTeX citations are being invented from memory;
- provenance, permission, or authorship is unresolved;
- comparison depends on weak/unfair comparators, test-set leakage, or fake ground truth;
- proposed “novelty” is only renaming or undisclosed reuse;
- material negative evidence would be hidden;
- plagiarism, similarity-detection evasion, template tampering, or double-blind leaks are requested.

Return the nearest compliant evidence-producing work package instead.
