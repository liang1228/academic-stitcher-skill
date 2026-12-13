# Core Workflow

Every route runs `static/core/process-contract.md` (`S0`–`S8`); route-specific steps live in `static/fragments/route/<route>.md` and on-demand `references/*`.

1. **Scope, Intake & Route Lock (`S0`–`S2`)**: verify academic scope and authorized checkpoint (stop non-academic prompts at `S0`); inventory decision-changing artifacts/constraints/track; detect `route`, `paper_type`, `section`, `language` per `SKILL.md` collision rules; emit `Route:`, `## Route`, and `## Process Status`.
2. **Evidence Ledger & Compliance (`S3`–`S4`)**: assign 6-state labels (pasted prior-paper metrics stay `reported`, not `supplied`); run `SKILL.md` Hard Stops and `static/core/stance.md` Red Flags; reframe blocked clauses into compliant alternatives.
3. **Architecture & Authorized Work (`S5`–`S6`)**: execute the active route fragment:
   - Planning/story/experiment (`stitch-plan`, `story-architecture`, `claim-driven-experiment`): freeze provenance, failure mode, mechanism, claim ladder, fair comparators, M0–M4 blocks, and failure reflux (`references/playbook.md` on demand).
   - Manuscript (`section-draft`, `nature-polish`): load `references/manuscript-control.md` for full sections, structural rewrites, Results allocation, or multi-round sweeps; enforce `S5` Alignment Checkpoint (pause full prose on `confirm`/`hold`/`blocked`); never hide conclusion-changing Results.
   - Audit/CS orchestration (`reviewer-audit`, `full-pipeline`, `ctx2skill-audit`): follow route fragment; load `references/cs-pipeline-orchestration.md` for any CS Track A/B/C task, bundled script gates, or external bridges.
4. **Independent Audit & Stop (`S7`–`S8`)**: isolate the 4 review lenses (**Methodology**, **Domain**, **Skeptical**, **Integrity**) on one immutable packet frozen before **Editorial Synthesis** (disclose same-context non-blind review); verify applicable quality gates; stop at the authorized checkpoint without repairing failed gates by prose.
