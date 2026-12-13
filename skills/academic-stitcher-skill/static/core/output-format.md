# Output Contracts

Line 1: `Route: <route>; paper_type=<paper_type>; section=<sec1+sec2 or none>; language=<language>`

Rules: multi-section delimiter `+` (e.g. `experiments+limitations`; `none` when skipped); keep exact **English** `##` headings and `## Process Status` labels in all languages (`Language split: interaction_language=...; output_language=...` under `## Route` when differing); put refusals and embedded specialist `🔴 CHECKPOINT — ...` under `## Route` as `- Compliance:` (and `## Quality Gates` when present), never before `Route:` or `## Route`; on `confirm`/`hold`/`blocked` in `section-draft`/`nature-polish`, keep exact heading order with a one-line bounded stub inside `## Draft`/`## Revised Draft`; mark absent evidence `[missing: ...]`.

```text
Route: <route>; paper_type=<paper_type>; section=<sec1+sec2 or none>; language=<language>

## Route
- Route: `<route>`; `paper_type=<paper_type>`; `section=<sec1+sec2 or none>`; `language=<language>`
- Language split: <optional: interaction_language=...; output_language=...>
- Compliance: <Hard Stop / embedded 🔴 CHECKPOINT; omit if clean>

## Process Status
- Stage: <S0-S8 active stage> [(delivery-stop: S8) when held upstream]
- Authorized checkpoint: <exact deliverable allowed now>
- Inputs and evidence coverage: <6-state summary; reviewer-audit includes Immutable Packet + Missing-File Inventory>
- Executed in this response: <observable actions, verified scripts, artifacts>
- Not executed: <unrun experiments, scripts, external skills, later stages>
- Gate: <pass | hold | blocked | not_applicable + reason; confirm -> hold (confirm: ...)>
- Next checkpoint: <one observable artifact or decision (incl. 继续转交 <slug>)>
```

Full slot rules live in `static/fragments/route/<route>.md`:

## stitch-plan
1. `## Route` | 2. `## Process Status` | 3. `## Paper Stitching Map` | 4. `## Claim-Evidence Map` | 5. `## Next Work Packages` | 6. `## Quality Gates` | 7. `## Missing Inputs`

## section-draft
1. `## Route` | 2. `## Process Status` | 3. `## Section Outline` | 4. `## Source Trace` | 5. `## Draft` | 6. `## Claim-Evidence Map` | 7. `## Missing Inputs`

## nature-polish
1. `## Route` | 2. `## Process Status` | 3. `## Diagnosis` | 4. `## Revised Draft` | 5. `## Change Log` | 6. `## Source And Claim Risks` | 7. `## Missing Inputs`

## story-architecture
1. `## Route` | 2. `## Process Status` | 3. `## Story Spine` | 4. `## Problem, Failure Mode, And Gap` | 5. `## Design Principle And Mechanism Chain` | 6. `## Claim-Evidence-Boundary Map` | 7. `## Section, Figure, And Experiment Order` | 8. `## Reviewer Stress Test` | 9. `## Missing Inputs`

## claim-driven-experiment
1. `## Route` | 2. `## Process Status` | 3. `## Claim Ladder` | 4. `## Claim-Evidence-Experiment Matrix` | 5. `## Experiment Blocks` | 6. `## Run Order And Decision Gates` | 7. `## Analysis And Failure Reflux` | 8. `## Paper Placement` | 9. `## Missing Inputs`

## reviewer-audit
1. `## Route` | 2. `## Process Status` | 3. `## Independent Reviewer: Methodology` | 4. `## Independent Reviewer: Domain` | 5. `## Independent Reviewer: Skeptical` | 6. `## Independent Reviewer: Integrity` | 7. `## Editorial Synthesis` | 8. `## Revision Roadmap`

## full-pipeline
1. `## Route` | 2. `## Process Status` | 3. `## Current Stage` | 4. `## Evidence Ledger` | 5. `## Work Plan` | 6. `## Quality Gates` | 7. `## Next Checkpoint`

## ctx2skill-audit
1. `## Route` | 2. `## Process Status` | 3. `## Ctx2Skill Audit` | 4. `## Failure Taxonomy` | 5. `## Replay Gate`
