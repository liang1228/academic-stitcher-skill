# CS Paper Lifecycle Orchestration Reference

This on-demand reference connects the `academic-stitcher-skill` core with all nine
independent specialist skills, the three bundled deterministic CS verification
scripts, and optional external execution skills into one complete Computer Science
research-to-defense workflow. It is a reusable orchestration layer—not venue policy
or a guarantee of acceptance.

## When to load

Load this reference when the task spans multiple CS paper stages, asks for an
end-to-end CS conference or thesis pipeline, coordinates across the 1+9 suite, runs
the bundled LaTeX/number/anonymity checks, or hands off to optional external
execution skills.

## 1. End-to-End CS Lifecycle Map (`CS0` → `CS9`)

Every stage still passes `static/core/process-contract.md` (`S0`–`S8`) and stops at
the user-authorized checkpoint. Never report downstream stages as done because an
upstream plan exists.

| Stage | Primary Goal | Default Owner (1+9 Self-Contained Suite) | Required Handoff Artifact | Hard Stop / Gate |
| --- | --- | --- | --- | --- |
| `CS0` Direction | Test direction viability, foundation gaps, and resource gates | `direction-feasibility-foundation-map` | 3-signal table, 7-col gap map, time-boxed pilot card | Unlicensed data, missing compute, or unrun pilot blocks long-term commitment |
| `CS1` Novelty & Repo Repro | Verify atomic claims against recent venues and reproduce baseline repo README-first | `cs-novelty-and-reproduction-gate` | Closest prior-work table, README-first repro plan, `PATCHES` comparability ledger | High-overlap prior work or silent protocol edits block novelty/baseline claims |
| `CS2` Paper Evidence | Triage papers by decision and audit paper-vs-code conflicts | `purpose-driven-paper-decomposition` | Triage table + 8-col four-entry component-evidence ledger | Unresolved paper/code mismatch downgrades code baseline to `pending` |
| `CS3` Architecture & Transfer | Freeze `A*` envelope, inherited-vs-new boundary, and `B′/C′` dataflow contract | `variable-granularity-abc-research-architecture` + `three-domain-module-search-dataflow-adaptation` | 8-col provenance-change ledger + train/deploy contract audit | Missing baseline `A` or inference-absent label blocks `B′` innovation claims |
| `CS4` Story & Workload | Freeze central claim spine and separate innovation vs. thesis workload | `academic-stitcher-skill` (`story-architecture`) + `innovation-workload-dual-axis` | Story Spine, Claim-Evidence-Boundary Map, 8-col dual-axis matrix | Post-hoc gap or missing formal institutional policy blocks quantitative verdicts |
| `CS5` Experiment Plan | Convert frozen claims into M0–M4 blocks, run order, and failure reflux | `academic-stitcher-skill` (`claim-driven-experiment`) | Claim Ladder, Claim-Evidence-Experiment Matrix, stop/go gates | Benchmark wishlist without falsifying ablations or fair comparators |
| `CS6` Theory & Result Audit | Audit proofs/complexity, eval-code leakage, and raw-log numerical grounding | `cs-theory-and-experiment-audit` + `scripts/verify_paper_numbers.py` | Proof check table, 4-hazard code audit, `Result-to-Claim` routing matrix | Fake GT, leakage, or `value_not_found`/`path_missing` blocks writing claims |
| `CS7` Venue Writing & Polish | Draft sections, calibrate claims, and enforce terminology/consistency | `academic-stitcher-skill` (`section-draft`, `nature-polish`, `references/manuscript-control.md`) | Alignment checkpoint, Terminology Ledger, Source Trace, Draft | `confirm`/`hold` pauses full prose; never invent missing numbers |
| `CS8` LaTeX, Citations & Anonymity | Enforce track blueprint, 3-layer citation audit, figure spec, and double-blind checks | `cs-latex-citation-and-figure-ops` + `scripts/audit_latex_citations.py` + `scripts/check_submission_anonymity.py` | Track page budget, `KEEP/FIX/REPLACE/REMOVE` citation ledger, submission gate table | Undefined `\cite`/`\ref`, wrong-context cite, template tampering, or blind leak blocks `ready_to_submit` |
| `CS9` Kill-Argument, Rebuttal & Defense | Stress-test with 200-word rejection attack, run 3-gate rebuttal, build talk/defense | `cs-rebuttal-and-defense-suite` + `academic-stitcher-skill` (`reviewer-audit`) | Attack-defense table, 8-col Provenance/Commitment/Coverage matrix, talk/Q&A deck | Missing venue mode/limit, unapproved promise, or unverified new result blocks paste-ready rebuttal |

## 2. Three CS Track Profiles

Select the active track at `S1 intake` and verify current official CFP or university rules:

| Track | Target Venues / Deliverables | Structural Emphasis | Mandatory Mechanical & Scientific Checks |
| --- | --- | --- | --- |
| **Track A: AI / ML / CV / NLP** | NeurIPS, ICML, ICLR, CVPR, ACL (8–9 pages main + appendix) | Problem/failure mode → formal method → matched-protocol main table + decisive ablations + compute/seed uncertainty + limitations/checklist | Multi-seed variance, zero test-set leakage, `verify_paper_numbers.py`, `audit_latex_citations.py`, double-blind `check_submission_anonymity.py` |
| **Track B: CS Systems / Net / Sec / SE** | OSDI, SOSP, ASPLOS, SIGCOMM, S&P, ICSE (10–12 pages) | 5-sentence Abstract, O1–O3 motivation observations, Design with explicit alternative trade-offs, Implementation (LOC/engineering), Evaluation (E2E + ablation + scalability + P99 tail latency + Hypothesis/Conclusion/Caption three-statement rule) | Reproducible workload/hardware disclosure, tail latency & overhead visibility, no template margin hacking, `audit_latex_citations.py`, `check_submission_anonymity.py` |
| **Track C: Chinese Master / PhD Thesis** | Proposal, Mid-term, Blind Review Thesis, Oral Defense | Single unifying research spine across 2–3 chapters (no unrelated paper stapling), cross-chapter symbol/figure/equation continuity, separate innovation axis vs. auditable workload axis | Formal institutional rule verification (`missing`/`pending` when unverified), self-overlap deduplication, `check_submission_anonymity.py --camera-ready` (or double-blind for blind-review copy) |

## 3. Bundled Deterministic CS Tool Gate

Run these zero-dependency Python stdlib scripts before claiming submission readiness; never claim they ran unless actual stdout/exit status was observed:

```bash
# 1. Verify .tex citations, .bib metadata/duplicates, and \label/\ref integrity
python scripts/audit_latex_citations.py <paper_dir> --include-uncited --json

# 2. Verify every paper metric value against raw JSON/JSONL/CSV/TSV/log files
python scripts/verify_paper_numbers.py --root <project_root> --claims <claims.json> --json

# 3. Verify double-blind anonymity, placeholders, local paths, and credentials
python scripts/check_submission_anonymity.py <paper_dir> --json
# For camera-ready or non-anonymous thesis final copy:
python scripts/check_submission_anonymity.py <paper_dir> --camera-ready --json
```

## 4. Optional External Execution Skill Interop Bridge

The 1+9 suite works **100% standalone** with zero external MCP or model lock-in. When a user's runtime also exposes popular external execution skills, hand off ONLY if the exact slug is reachable in the current runtime and the user confirms:

| Execution Capability | Optional External Skill Slugs | Standard Handoff Artifact | Standalone Fallback Inside 1+9 |
| --- | --- | --- | --- |
| Live literature API search & PDF retrieval | `arxiv`, `semantic-scholar`, `deepxiv`, `research-lit`, `novelty-check` | Atomic claim list + query set + retrieval date | Stay in `cs-novelty-and-reproduction-gate` with explicit query sheet and `missing` slots |
| Automated repo bootstrap & GPU job queue | `ai-research-reproduction`, `run-train`, `run-experiment`, `experiment-queue`, `training-check`, `monitor-experiment` | Frozen commit hash, minimal target, `PATCHES` policy, M0–M4 run blocks | Stay in `cs-novelty-and-reproduction-gate` / `claim-driven-experiment` with exact local commands |
| Formal proof writing & cross-model code audit | `formula-derivation`, `proof-writer`, `proof-checker`, `experiment-audit`, `result-to-claim`, `ablation-planner` | Theorem list, eval script paths, raw result files | Stay in `cs-theory-and-experiment-audit` + `verify_paper_numbers.py` |
| LaTeX compilation, Overleaf sync & figure rendering | `paper-write`, `paper-compile`, `overleaf-sync`, `paper-figure`, `figure-spec`, `writing-systems-papers`, `ml-paper-writing` | Track budget table, verified claim-number table, figure spec | Stay in `cs-latex-citation-and-figure-ops` + `audit_latex_citations.py` + `check_submission_anonymity.py` |
| Multi-round adversarial review, Beamer & Poster build | `kill-argument`, `rebuttal`, `paper-slides`, `paper-poster-html`, `paper-talk`, `slides-polish` | Immutable paper packet, raw reviews, venue limits, approved commitments | Stay in `cs-rebuttal-and-defense-suite` + `reviewer-audit` |
