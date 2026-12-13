# Process Contract

Gated workflow (`S0`–`S8`). Small requests may stop early, reporting held downstream stages. “Complete” means required gates up to the authorized checkpoint passed—never that unrun experiments, unverified citations, or acceptance exist.

## Gated Lifecycle

| Stage | Artifact / decision | Advances when |
| --- | --- | --- |
| `S0 scope` | Domain fit, authorization, stop point | In scope & checkpoint explicit |
| `S1 intake` | Axes, artifacts, track/constraints | Decision-changing inputs listed |
| `S2 route-lock` | Primary route, collision arbitration | Neighboring routes ruled out |
| `S3 evidence-ledger` | 6-state claim/provenance ledger | Concrete facts labeled or `missing` |
| `S4 integrity-gate` | Attribution, fairness, leakage, anonymity | Zero unresolved hard stops |
| `S5 architecture` | Spine/map; prose Alignment Checkpoint & terminology lock | Defensible spine, zero ambiguity |
| `S6 authorized-work` | Plan, draft, polish, audit, verified scripts | Inside checkpoint & actual run state |
| `S7 independent-audit` | Quality gates, alternatives, risks | Resolved, held, or claim narrowed |
| `S8 delivery-stop` | Contract artifact, process card, next checkpoint | Done/not-done & stop explicit |

Rules: (1) `S0`–`S4` mandatory (`not_applicable` needs reason); `S5`/`S6` follow active route fragment; `S7` precedes readiness. (2) For full sections (`section-draft`) or structural rewrites (`nature-polish`), `S5` records `proceed` (`Gate: pass`), `confirm` (`Gate: hold (confirm: <reason>)`, pauses prose), or `hold` (`Gate: hold`, stub only). (3) Blockers set **`Gate`** to `hold`/`blocked` (never replace `Stage` with `hold`/`blocked`); when stopped at `S8` by an upstream gate, emit compound status e.g. `Stage: S5 architecture (delivery-stop: S8)` + `Gate: hold (S0–S4 pass; S5 confirm: ...)`. (4) Failed gates reflux: input→`S1`, route→`S2`, claim→`S3`/`S5`, integrity/fairness/anonymity→`S4`, failed evidence→`S5`.

## Scope And Action Boundary

Allowed: plan, decompose, record provenance/diff/mechanism, design M0–M4 tests, run requested bundled scripts, draft/polish from traces, run multi-lens audits and revision tracking. Disallowed: novelty by declaration, invented data/citations/GT, leakage, hidden reuse/negative runs, template tampering, claiming unrun scripts/jobs succeeded, certifying acceptance, or treating anecdotes as policy.

## Required Process Card

Mandatory immediately after `## Route` (canonical 7-field template in `static/core/output-format.md`): `Stage`, `Authorized checkpoint`, `Inputs and evidence coverage`, `Executed in this response`, `Not executed`, `Gate`, `Next checkpoint`.

## Alignment Checkpoint

Before full prose (`section-draft`) or structural rewrites (`nature-polish`), `S5` records bounded argument, reader question + paragraph map, terminology lock, lead evidence + 6-state label, and assumptions. Ambiguity→`confirm` (`Gate: hold`, pause prose); missing central evidence/provenance→`hold`.

## Stop And Reflux Rules

- Missing source/result → `[missing: ...]` + minimal missing inputs; unresolved provenance/leakage/template-tampering/anonymity or mixed `reported`/`reproduced` → `Gate: blocked`/`hold` at `S4`; missing failure mode/mechanism → hold at `S5`.
- Failed/unstable run → preserve as `reproduced (negative/failed)`, narrow claim, revise/remove module, or reopen `S1`.
- Topic-to-paper jump → deliver authorized planning checkpoint only; multi-round mismatch → hold until reconciled; non-academic → stop at `S0`.

## Handoff Protocol

- **Routes**: `stitch-plan`→`story-architecture` (or `claim-driven-experiment` if story accepted); `story-architecture`→`claim-driven-experiment` or `section-draft`; `claim-driven-experiment`→`section-draft`; any→`reviewer-audit`/`full-pipeline`; skill work→`ctx2skill-audit`.
- **1+9 & External Handshake**: verify exact slug reachability, state handed-off artifact + local fallback in `Next checkpoint`, require explicit confirmation (`继续转交 <slug>`). External skill outputs re-enter at `S3`/`S7` (+ scripts) before acceptance.
- **`🔴 CHECKPOINT` ↔ `Compliance:`**: Core keeps `Route:` on line 1. Embed any specialist or fallback `🔴 CHECKPOINT — ...` verbatim under `## Route` as `- Compliance:` (and `## Quality Gates` when present), set `Gate: blocked`/`hold`, and stop—never place `🔴 CHECKPOINT` above `Route:`.
