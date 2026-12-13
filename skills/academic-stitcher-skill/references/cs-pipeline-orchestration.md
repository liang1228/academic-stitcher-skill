# CS Paper Lifecycle Orchestration Reference

This on-demand reference connects `academic-stitcher-skill` with all nine independent specialist skills, the three bundled deterministic CS verification scripts, and optional external execution skills into one end-to-end Computer Science research-to-defense workflow. It is a reusable orchestration layer—not venue policy or a guarantee of acceptance.

## When To Load

Load this reference for **any single-stage or end-to-end CS conference or thesis task** across Track A (AI/ML/CV/NLP), Track B (CS Systems/Net/Sec/SE), or Track C (Chinese Master/PhD Thesis), whenever coordinating the 1+9 suite, running bundled LaTeX/number/anonymity checks, or bridging to optional external execution skills.

## 1. Unified Stage Map (`S0–S8` ↔ `Stage 1–9` ↔ `CS0–CS9`)

Every turn executes the per-turn `static/core/process-contract.md` (`S0`–`S8`) contract and stops at the user-authorized checkpoint. Never report downstream stages complete merely because an upstream plan exists. Whenever a specialist returns (or local fallback triggers) a `🔴 CHECKPOINT — ...` hard stop, embed it under `## Route` as `- Compliance:` (and `## Quality Gates` when present) per `static/core/process-contract.md`.

| Stage (`CS0`–`CS9`) | Macro `full-pipeline` | Primary Goal | Default Owner (1+9 Suite) | Core-Only Fallback (if 9 specialists absent) | Required Handoff Artifact | Hard Stop / Reflux Gate |
| --- | --- | --- | --- | --- | --- | --- |
| `CS0` Direction | Stage 1 | Test viability, foundation gaps, and resource gates | `direction-feasibility-foundation-map` | `stitch-plan` (`references/playbook.md`) | 3-signal table, 7-col gap map, time-boxed pilot card | Unlicensed data, missing compute, or unrun pilot blocks long-term commitment |
| `CS1` Novelty & Repo Repro | Stage 2 | Verify atomic claims vs. recent venues; reproduce baseline README-first | `cs-novelty-and-reproduction-gate` | `stitch-plan` Baseline Gate (`references/playbook.md`) | Closest prior-work table, README-first repro plan, `PATCHES` comparability ledger | High-overlap prior work → reflux `CS0`; silent protocol edits block baseline claims |
| `CS2` Paper Evidence | Stage 2 | Triage papers by decision; audit paper-vs-code conflicts | `purpose-driven-paper-decomposition` | `stitch-plan` comparable-paper matrix | Triage table + 8-col four-entry component-evidence ledger | Unresolved paper/code mismatch downgrades code baseline to `missing`/`proposed` |
| `CS3` Architecture & Transfer | Stage 3 | Freeze `A*` envelope, inherited-vs-new boundary, `B′/C′` dataflow contract | `variable-granularity-abc-research-architecture` + `three-domain-module-search-dataflow-adaptation` | `stitch-plan` / `story-architecture` (`references/playbook.md`) | 8-col provenance-change ledger + train/deploy contract audit | Missing baseline `A` or inference-absent label blocks `B′` innovation claims |
| `CS4` Story & Workload | Stage 4 | Freeze central 10-link story spine; separate innovation vs. thesis workload | `academic-stitcher-skill` (`story-architecture`) + `innovation-workload-dual-axis` | `story-architecture` + `stitch-plan` (`paper_type=proposal-thesis`) | Story Spine, Claim-Evidence-Boundary Map, 8-col dual-axis matrix | Post-hoc gap or unverified institutional policy blocks quantitative verdicts |
| `CS5` Experiment Plan | Stage 5 | Convert frozen claims into M0–M4 blocks, run order, and failure reflux | `academic-stitcher-skill` (`claim-driven-experiment`) | `claim-driven-experiment` | Claim Ladder, Claim-Evidence-Experiment Matrix, stop/go gates | Benchmark wishlist without falsifying ablations or fair comparators |
| `CS6` Theory & Pre-Writing Result Audit | Stage 6 | Audit proofs/complexity, eval-code leakage, and pre-writing raw-log grounding | `cs-theory-and-experiment-audit` + `verify_paper_numbers.py` | `claim-driven-experiment` + `verify_paper_numbers.py` | Proof check table, 4-hazard code audit, `Result-to-Claim` routing matrix | Fake GT, leakage, or `value_not_found`/`path_missing` blocks writing → reflux `CS5` |
| `CS7` Venue Writing & Polish | Stage 7 | Draft sections, allocate Results, calibrate claims, lock terminology | `academic-stitcher-skill` (`section-draft`, `nature-polish`, `references/manuscript-control.md`) | Same (core-native) | Alignment checkpoint, Terminology Ledger, Source Trace, Draft | `confirm`/`hold` pauses full prose; never invent missing numbers or BibTeX |
| `CS8` Pre-Submit Audit, LaTeX, Numbers & Anonymity | Stage 8 | Enforce track blueprint, 3-layer citation audit, figure spec, **post-writing number re-audit**, pre-submit Kill-Argument stress check, and double-blind gate | `cs-latex-citation-and-figure-ops` + `reviewer-audit` + all 3 scripts (`audit_latex_citations.py`, `verify_paper_numbers.py`, `check_submission_anonymity.py`) | `reviewer-audit` / `section-draft` + all 3 scripts + `references/manuscript-control.md` | Track budget, `KEEP/FIX/REPLACE/REMOVE` citation ledger, post-writing number audit, submission gate table | Undefined `\cite`/`\ref`, wrong-context cite, post-writing number drift (→ reflux `CS6`/`CS7`), template tampering, or blind leak blocks `ready_to_submit` |
| `CS9` Rebuttal, Defense & Camera-Ready | Stage 9 | Run 3-gate OpenReview/ICML/HotCRP rebuttal, thesis blind-review response, talk/defense deck, and camera-ready hygiene check | `cs-rebuttal-and-defense-suite` + `academic-stitcher-skill` (`reviewer-audit`) + `check_submission_anonymity.py --camera-ready` | `reviewer-audit` + `references/manuscript-control.md` + `check_submission_anonymity.py --camera-ready` | 8-col Unified Revision-Response Matrix (`Provenance/Commitment/Coverage/Readiness`), talk/Q&A deck | Missing venue mode/limit, unapproved promise, or unverified new result blocks paste-ready rebuttal; new experiments reflux `CS5`→`CS6`→`CS7`→`CS8` |

### Reflux & Convergence Rules

- **Numeric or citation drift detected at `CS8`**: reflux to `CS6` (log/code verification) and/or `CS7` (table/prose repair), then re-run all 3 scripts at `CS8` before marking `ready_to_submit`.
- **Fatal flaw at `CS8` pre-submit review or `CS9` rebuttal**: reflux to `CS5` (experiment design) → `CS6` → `CS7` → `CS8`. After 2 major reflux cycles without closing the core claim gate, pause and force an explicit scope-narrowing or venue-change decision at `S5`.

## 2. Three CS Track Profiles

Select the active track at `S1 intake` and verify current official CFP or university rules:

| Track | Default `paper_type` | Target Venues / Deliverables | Structural Emphasis | Mandatory Mechanical & Scientific Checks |
| --- | --- | --- | --- | --- |
| **Track A: AI / ML / CV / NLP** | `algorithmic` | NeurIPS, ICML, ICLR, CVPR, ACL (8–9 pages main + appendix) | Failure mode → formal method → matched-protocol main table + decisive ablations + multi-seed uncertainty/significance + limitations/checklist | Multi-seed variance & significance, zero test-set leakage/fake GT, matched HPO/compute budgets, `verify_paper_numbers.py` (`CS6`+`CS8`), `audit_latex_citations.py`, `check_submission_anonymity.py` |
| **Track B: CS Systems / Net / Sec / SE** | `research` or `methods` (always load this ref even for single-stage requests) | OSDI, SOSP, ASPLOS, SIGCOMM, S&P, ICSE (10–12 pages) | 5-sentence Abstract, O1–O3 motivation observations, Design (`method.md`) with explicit alternative trade-offs, Implementation (LOC/engineering), Evaluation (`experiments.md`: E2E + micro/macro + ablation + scalability + P99 tail latency + Hypothesis/Conclusion/Caption rule), Threat Model / Threats to Validity | Reproducible workload/hardware disclosure, Coordinated Omission & tail-latency overhead visibility, Artifact Evaluation readiness, no template margin hacking, `verify_paper_numbers.py` (`CS6`+`CS8`), `audit_latex_citations.py`, `check_submission_anonymity.py` |
| **Track C: Chinese Master / PhD Thesis** | `proposal-thesis` | Proposal, Mid-term, Blind Review Thesis, Oral Defense | Unifying spine across 2–3 chapters (no unrelated paper stapling), cross-chapter symbol/figure/equation continuity, separate innovation vs. workload axes, GB/T 7714-2015 references | Official institutional rule check (`missing` if unverified), self-overlap deduplication, `verify_paper_numbers.py` (`CS6`+`CS8`), `audit_latex_citations.py`, `check_submission_anonymity.py` (double-blind for blind-review copy; `--camera-ready` for final post-defense copy) |

## 3. Bundled Deterministic CS Tool Gate

Resolve `<CORE_SKILL_DIR>` to the installed `academic-stitcher-skill` directory before invoking scripts (never run bare relative script paths from the user's paper workspace):

- **Codex**: `~/.codex/skills/academic-stitcher-skill`
- **Antigravity / Agents**: `~/.agents/skills/academic-stitcher-skill`
- **Claude Code**: `~/.claude/skills/academic-stitcher-skill`
- **Repository checkout**: `./skills/academic-stitcher-skill`

Run these zero-dependency Python 3 stdlib scripts with `-B` (preventing `__pycache__` artifacts) before claiming `ready_to_submit`; never claim they ran unless actual stdout and exit status were observed:

```bash
# 1. Verify .tex citations, .bib metadata/duplicates, and \label/\ref integrity (CS8)
python3 -B <CORE_SKILL_DIR>/scripts/audit_latex_citations.py <paper_dir> --include-uncited --json

# 2. Verify every paper metric value against raw JSON/JSONL/CSV/TSV/log files (CS6 pre-writing + CS8 post-writing)
python3 -B <CORE_SKILL_DIR>/scripts/verify_paper_numbers.py --root <project_root> --claims <claims.json> --json

# 3. Verify double-blind anonymity, templates, placeholders, local paths, and credentials (CS8)
python3 -B <CORE_SKILL_DIR>/scripts/check_submission_anonymity.py <paper_dir> --json

# 4. For camera-ready or non-anonymous final thesis copy (still blocks secrets, local paths, placeholders; CS9)
python3 -B <CORE_SKILL_DIR>/scripts/check_submission_anonymity.py <paper_dir> --camera-ready --json
```

### Manual Fallback Checklist (When Scripts Or Python Runtime Are Unavailable)

If `<CORE_SKILL_DIR>` or Python execution is unavailable in the current runtime, mark all 3 scripts under `Not executed` and perform—or explicitly assign to the user—this manual audit before claiming readiness:

1. **Citations & cross-refs**: verify every `\cite`/`\citep`/`\citet`/`\textcite` exists in `.bib`, every `\ref`/`\eqref`/`\cref` has a matching `\label`, zero duplicate `.bib` keys, and zero memory-fabricated DOIs/titles or wrong-context citations.
2. **Paper-to-log numbers**: spot-check 100% of main-table, abstract, and highlight metrics (including sign, rounding, and units) directly against inspectable raw log/CSV/JSON files; flag any unmatched value as `missing` / blocker.
3. **Anonymity & release hygiene**: inspect preamble (`\iclrfinalcopy`, `\cvprfinalcopy`, `[final]`/`[accepted]`, `acmart` without `anonymous`, `\hypersetup{pdfauthor}`), `\author`/`\affiliation`/`\thanks`/acknowledgments/grant numbers/Chinese thesis student-ID & advisor fields, personal GitHub/HF/WandB URLs (allow `anonymous.4open.science`), local absolute paths, API keys, and `[TODO]`/`[missing:]` placeholders.

## 4. Optional External Execution Skill Interop Bridge

The 1+9 suite works **100% standalone** with zero external MCP or model lock-in. Hand off to an external skill ONLY if the exact slug is reachable in the current runtime AND the user confirms (`继续转交 <slug>`).

**External Re-Entry Verification Gate**: Any draft, proof, code audit, experiment output, or rebuttal produced by an external execution skill MUST re-enter at `S3 evidence-ledger` and `S7 independent-audit` (plus the Section 3 deterministic scripts where applicable) before acceptance—never bypass core gates.

| Execution Capability | Optional External Skill Slugs | Standard Outgoing Handoff Artifact | 1+9 Specialist Fallback | Core-Only Fallback (if specialists absent) |
| --- | --- | --- | --- | --- |
| Live literature API search & PDF retrieval | `arxiv`, `semantic-scholar`, `deepxiv`, `research-lit`, `novelty-check` | Atomic claim list + query set + retrieval date | `cs-novelty-and-reproduction-gate` with query sheet & `missing` slots | `stitch-plan` Baseline Gate + retrieval plan (`references/playbook.md`) |
| Automated repo bootstrap & GPU job queue | `ai-research-reproduction`, `run-train`, `run-experiment`, `experiment-queue`, `training-check`, `monitor-experiment` | Frozen commit hash, minimal target, `PATCHES` policy, M0–M4 blocks | `cs-novelty-and-reproduction-gate` / `claim-driven-experiment` | `claim-driven-experiment` M0–M4 run contract + local commands |
| Formal proof writing & cross-model code audit | `formula-derivation`, `proof-writer`, `proof-checker`, `experiment-audit`, `result-to-claim`, `ablation-planner` | Theorem list, eval script paths, raw result files | `cs-theory-and-experiment-audit` + `verify_paper_numbers.py` | `claim-driven-experiment` failure reflux + `verify_paper_numbers.py` (or Manual Fallback) |
| LaTeX compilation, Overleaf sync & figure rendering | `paper-write`, `paper-compile`, `overleaf-sync`, `paper-figure`, `figure-spec`, `writing-systems-papers`, `ml-paper-writing` | Track budget table, verified claim-number table, figure spec | `cs-latex-citation-and-figure-ops` + `audit_latex_citations.py` + `check_submission_anonymity.py` | `section-draft` / `nature-polish` + `references/manuscript-control.md` + all 3 scripts (or Manual Fallback) |
| Multi-round adversarial review, Beamer & Poster build | `kill-argument`, `rebuttal`, `paper-slides`, `paper-poster-html`, `paper-talk`, `slides-polish` | Immutable paper packet, raw reviews, venue limits, approved commitments | `cs-rebuttal-and-defense-suite` + `reviewer-audit` | `reviewer-audit` + `references/manuscript-control.md` §5–§6 |
