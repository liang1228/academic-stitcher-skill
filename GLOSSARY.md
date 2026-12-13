# Shared Glossary

> Working definitions for the `v4.1.0` suite: the core story/writing/experiment skill (`v2.9.0`) and nine CS specialist skills. These are operational terms, not institutional rules or universal claims.

## Research story and manuscript architecture

- **Process contract**: the mandatory gated lifecycle from scope and intake through route lock, evidence/integrity checks, authorized work, independent audit, and delivery/stop (`S0`–`S8`).
- **Process status**: the compact record of current stage, authorized checkpoint, evidence coverage, executed/not-executed work, gate result, and next checkpoint.
- **Checkpoint**: one observable artifact or decision at which work may stop, continue, reflux, or become blocked.
- **Hold/blocked**: an explicit non-complete state; `hold` waits for an input or decision, while `blocked` indicates an integrity, provenance, fairness, or access barrier.
- **Hard boundary**: a condition that prevents a plan, report, draft, deterministic check, or story from being represented as a stronger scientific or delivery state.
- **Alignment checkpoint**: the pre-prose record of the bounded argument, reader question, section/paragraph map, terminology lock, lead evidence, and assumptions; `confirm` pauses before a full draft.
- **Terminology ledger**: the canonical vocabulary table for methods, models, datasets, metrics, variables, abbreviations, and real distinctions between variants.
- **Result allocation**: the evidence-placement decision that separates central findings and conclusion-changing qualifications from robustness, provenance, and non-central detail.
- **Consistency sweep**: a retrospective audit of numeric reconciliation, claims versus the paper's own evidence, terminology, cross-references, and redundancy after multi-round editing.
- **Review freeze**: the rule that each review lens uses the same immutable supplied packet and is finalized before any cross-lens synthesis.
- **Revision readiness**: the conservative package state derived from per-item action, work status, verification evidence, placeholders, and blockers.
- **Story spine**: a bounded argument linking pressure, inherited baseline, failure mode, gap, design principle, mechanism, prediction, evidence, and boundary.
- **Central claim**: the smallest sentence the paper must support; it is not a list of modules or a headline metric.
- **Failure mode**: the concrete limitation of the inherited approach that motivates a change and predicts an observable difference.
- **Design principle**: the reason a change should address the failure mode; it must be more specific than “add a stronger module”.
- **Claim–evidence–boundary map**: a ledger connecting each claim to its evidence state and the conditions where it stops applying.
- **Research story**: an evidence-preserving organization of a research argument, not post-hoc motivation, hidden reuse, or invented results.
- **Claim ladder**: one dominant claim, optional supporting claims, and anti-claims that the experiment plan must distinguish and test.
- **Claim–evidence–experiment matrix**: a ledger connecting each claim to its evidence state, primary test, comparator/control, decisive ablation, failure check, uncertainty, and paper placement.

## Research direction and foundations

- **Research direction**: a problem domain that can sustain questions, resources, experiments, and deliverables; it is broader than a single title or topic.
- **Foundation map**: a gap map covering general theory, domain theory, experimental technique, data, equipment, implementation, and reproducibility.
- **Activity signal**: recent literature activity or an equivalent signal that a problem remains active. It is not sufficient by itself to prove feasibility.
- **Support signal**: available supervision, handoff, code, data, infrastructure, or community support that can reduce execution risk.
- **Resource hard gate**: a blocking check for rights, data access, versions, equipment, compute, code, preprocessing, or a minimum runnable condition.
- **Minimum pilot**: the smallest time-boxed task that can test the map, resources, and reproducibility before a long-term commitment.

## Paper evidence and architecture

- **Reading purpose**: the decision the current paper pass must support, such as reproduction, comparison, component extraction, or contribution review.
- **Four-entry evidence route**: using abstract, introduction, method/framework, and experiments/ablations for different evidence jobs rather than writing a shorter abstract.
- **Baseline**: the comparison object that carries the current main task under a stated claim boundary.
- **A/B/C architecture**: a relative decomposition in which A is the current baseline and B/C are changes or modules to explain, replace, remove, or validate.
- **Variable granularity**: the fact that A/B/C roles can move when the claim, comparison object, or reuse boundary changes.
- **Historical attribution**: the record of who introduced, implemented, or validated a component; changing a label does not erase that history.
- **Contribution boundary**: the smallest set of independently supported changes that can be described as a candidate contribution.

## Module transfer and validation

- **Three-domain search**: separate candidate pools for general, in-domain, and adjacent-domain mechanisms.
- **Dataflow**: the full path from task input to output, including semantics, shapes, timing, preprocessing, training signals, deployment inputs, and resource contracts.
- **B-prime/C-prime**: a transferred component with explicit interface or mechanism changes and new validation; renaming or a score increase is insufficient.
- **Train/deploy contract**: the information available during training versus deployment; a training-only label cannot silently become an inference dependency.
- **Single-module control**: an isolated comparison that identifies the effect and cost of one change before composition.
- **Ablation**: a comparison that removes or changes a component to test causality, not just a best-result table.
- **Decision gate**: a predeclared stop/go condition that determines whether the next experiment stage is justified.
- **Failure reflux**: the explicit update from a failed or inconclusive run back to a narrower claim, removed module, revised mechanism, or missing-input checkpoint.
- **Run state**: the operational status of a run—`planned`, `running`, `observed`, `failed`, or `reproduced`—kept separate from the evidence state of a claim.

## Evidence, delivery, and stop conditions

- **Evidence state (6-state vocabulary)**: the unified epistemic status attached to every claim, metric, or component across the 1+9 suite—`supplied` (user-provided raw material), `reported` (claimed in external literature without local reproduction), `reproduced` (verified locally under logged environment/data), `inferred` (derived logically from explicit premises), `proposed` (planned/hypothesized and unverified), or `missing` (absent and blocking stronger wording).
- **Evidence chain**: a reviewable connection among claims, materials, code, data, controls, ablations, limitations, and versions.
- **Rights/access check**: an explicit record of permission, license, privacy, access, or redistribution constraints.
- **Version ledger**: the exact code, data, preprocessing, environment, and configuration used for a claim.
- **Innovation axis**: new problem framing, mechanism, or independently supported claim.
- **Workload axis**: implementable, recorded, and reviewable deliverables such as reproduction, engineering migration, experiments, negative results, and chapters.
- **Stop condition**: a predeclared condition that triggers continuation, a time-boxed pilot, narrowing, redesign, or stopping.
- **Pending**: the correct state when required evidence or a current formal rule has not been checked. It is not permission to infer a result.
- **Ground-truth protocol**: the recorded source of target labels or reference values and the same evaluation procedure applied to every comparator.

## CS lifecycle (`CS0`–`CS9`), verification, LaTeX operations, and rebuttal

- **`CS0`–`CS9` lifecycle stages**: the ten-stage CS research-to-defense sequence orchestrated across the 1+9 suite—`CS0` Direction, `CS1` Novelty & Repo Repro, `CS2` Paper Evidence, `CS3` Architecture & Transfer, `CS4` Story & Workload, `CS5` Experiment Plan (`claim-driven-experiment`), `CS6` Theory & Result Audit, `CS7` Venue Writing & Polish, `CS8` LaTeX/Citations/Compliance/Anonymity, and `CS9` Kill-Argument, Rebuttal & Defense.
- **Atomic novelty check**: splitting a research idea into 3–5 verifiable technical claims audited with dated multi-query searches across recent CS venues (`PROCEED` / `PROCEED_WITH_CAUTION` / `PIVOT_OR_NARROW`), never claiming novelty from unsearched memory.
- **README-first reproduction**: faithfully running the smallest documented target of an open-source repository (inference/microbenchmark → evaluation → short startup → confirmed full run) while logging every patch's comparability impact.
- **Patch boundary (`PATCHES` ledger)**: an explicit record of every CLI flag, dependency lock, or code diff applied during baseline reproduction and whether it alters scientific semantics or breaks comparability with the paper.
- **Comparative fairness gate**: an experiment integrity check verifying matched hyperparameter-optimization (HPO) budgets, parameter/FLOPs/inference-token parity, and equal backbone/training-data resources across baselines.
- **Coordinated Omission**: a closed-loop benchmarking artifact in Systems/Networking evaluation where the load generator waits for slow responses before issuing new requests, systematically hiding true queueing tail latency (`P99`).
- **Threat model & adaptive attacker**: the security specification of adversary capabilities, trusted computing base (TCB), assumptions, and evaluation against attackers aware of the defense mechanism.
- **Threats to Validity**: the empirical software engineering audit covering internal, external, construct, and conclusion validity alongside time/cross-project split hygiene.
- **Artifact Evaluation (AE)**: ACM/USENIX post-review evaluation awarding `Available`, `Functional`, and `Reproducible` badges through documented, scripted, claim-linked artifact packages.
- **Result-to-Claim gate**: deciding whether audited raw logs support (`supported`), partially support (`partial`), refute (`unsupported`), or fail to substantiate (`evidence_not_found`) a planned paper claim before drafting.
- **Three-layer citation audit**: checking every cited reference for existence, canonical metadata (replacing stale preprints and verifying `GB/T 7714-2015` for Chinese theses), and context appropriateness (catching wrong-context citations).
- **Three-statement evaluation rule**: stating each experimental takeaway three times consistently—hypothesis at section opening, conclusion at section closing, and self-contained figure caption.
- **Chinese blind-review anonymization**: strict pre-blind-review redaction for Chinese graduate theses (student/advisor names, student ID, university headers/footers, acknowledgements, publication/patent/grant lists, PDF metadata), distinct from post-defense archival `--camera-ready`.
- **Kill-Argument exercise**: writing a single 200-word maximum-strength rejection memo to expose load-bearing fatal flaws, then decomposing and adjudicating 3–7 atomic points.
- **Rebuttal three hard gates**: enforcing Provenance (every fact traces to paper/review/confirmed evidence), Commitment (no unapproved promises), and Coverage (every reviewer concern ends with an explicit status) across OpenReview, ICML, HotCRP short responses, Major Revision/Shepherding checklists, and Chinese thesis blind-review modification tables.

## Operating reminders

1. Do not equate public access with unrestricted use.
2. Do not equate open code with successful reproduction.
3. Do not equate module count, paper count, acceptance, or metric gains with innovation or workload.
4. Do not turn an unverified experience-based threshold into a current institutional rule.
5. Keep the claim, evidence state, run state, cost, limitation, and next action visible in every output.
