# Academic Research Planning Skills — Method Digest

> Release `v4.1.0`: a concise reader guide to the core story/writing/experiment workflow (`v2.9.0`) and nine independent CS specialist workflows across AI/ML venues, Systems/Networking/Security/SE venues, and Chinese Master/PhD theses. It is a method reference, not a policy, publication guarantee, or experimental result.

The common problem is not a lack of papers or ideas. It is the failure to convert a research idea into a bounded, reproducible, and explainable sequence of decisions. The core skill organizes the story, claim-to-experiment bridge, manuscript control layer, and `CS0` → `CS9` lifecycle; the nine specialist skills cover direction feasibility, atomic novelty & README-first repo reproduction, purpose-driven paper decomposition, variable-granularity A/B/C boundaries, three-domain module transfer, innovation/workload dual axes, theory/experiment code & comparative fairness & `result-to-claim` audits, three-track LaTeX/citation/figure/compliance/anonymity operations, and Kill-Argument/Rebuttal/HotCRP/Shepherding/defense delivery.

## Process contract: do not skip the gates

Every call starts with scope and authorization, inventories inputs, locks one route, builds an evidence/provenance ledger, passes the integrity and fairness gate, freezes the claim or writing target, performs only the authorized work, audits the artifact, and stops at an observable checkpoint:

`S0 scope -> S1 intake -> S2 route-lock -> S3 evidence-ledger -> S4 integrity-gate -> S5 architecture -> S6 authorized-work -> S7 independent-audit -> S8 delivery-stop`

The process card must state what was executed and what was not. Missing evidence produces a `hold`/`blocked` checkpoint, not stronger prose. Downstream stages cannot be marked complete because an upstream plan exists.

The boundary rules are equally strict: a plan is not an experiment; a reported result is not a reproduction; a metric difference is not mechanism proof; a research story is not post-hoc motivation; and deterministic package validation is not model or API evaluation.

For manuscript work, run the alignment checkpoint before a long draft, lock a terminology ledger, classify result blocks before deciding their placement, and run a consistency sweep after content changes. Review lenses freeze before synthesis, while revision action, work status, verification evidence, and package readiness remain separate.

## 0. Build the story from evidence, not after the result

For a hybrid paper, use one bounded spine:

`pressure -> inherited baseline -> failure mode -> gap -> design principle -> mechanism -> prediction -> evidence -> boundary`

Each transition needs a source, artifact, experiment, or explicit `missing`/`proposed` state. The story route maps that spine to Introduction, Related Work, Method, Experiments, Discussion, and Conclusion, then stress-tests alternative explanations, omitted negative evidence, and post-hoc motivation. It turns “讲好故事” into argument architecture without turning it into fabricated significance.

## 1. Close the claim–experiment loop

Once the central story is accepted, do not jump from a mechanism sentence to a benchmark wishlist. Use `claim-driven-experiment` (`CS5`) to freeze one dominant claim, supporting/anti-claims, minimum convincing evidence, and a matrix linking each claim to a primary test, fair comparator, decisive ablation, robustness or failure check, uncertainty, stop/go rule, and paper placement.

Use the compact order `sanity -> baseline -> main -> decision -> polish`. Keep `planned`, `running`, `observed`, `failed`, and `reproduced` as run states, separate from `supplied`, `reported`, `reproduced`, `inferred`, `proposed`, and `missing` evidence states. If a central gate fails, preserve the result and reflux it into a narrower claim, a removed module, a revised mechanism, or a missing-input checkpoint. Never change the gap after seeing the result just to keep the original story.

## 2. Make the research entry a feasible commitment

A direction should be evaluated with separate activity, support, and resource signals. A busy literature area does not compensate for missing theory, equipment, data access, implementation capacity, or handoff. A foundation map should list the gaps by type and identify which one blocks the first runnable task.

Use a minimum pilot when the evidence is incomplete. The pilot must have a deadline, a runnable task, a success definition, and an exit decision. A missing review can be replaced temporarily by other evidence, but it must remain a gap rather than being silently treated as proof.

## 3. Read papers according to the decision they must support

A paper pass should begin with a purpose: reproduce, compare, extract components, check attribution, or prepare a design. Abstract and introduction help locate the task and claims; methods and figures expose components, interfaces, dependencies, and dataflow; experiments and ablations test whether a claimed component was actually enabled, removed, or isolated; code, appendices, preprocessing, splits, and versions resolve static implementation conflicts.

The output is not a shorter abstract. It is a component-and-evidence table with inputs, outputs, states, conflicts, and pending checks. Once a concrete open-source baseline repository is selected for dynamic execution, hand off to `cs-novelty-and-reproduction-gate`.

## 4. Let A/B/C move with the claim boundary

A, B, and C are not permanent identities. One complete system can become another study's baseline, while a small preprocessing change can be the only new unit. The current claim, comparison object, inclusion boundary, rights, version, actual code changes, and independent validation must be frozen before contribution language is written.

If code, controls, ablations, or attribution evidence are missing, the component can remain a structural hypothesis. It must not be described as an established contribution merely because it appears in a diagram or improves a metric.

## 5. Transfer modules through contracts, not names

Search candidate mechanisms in general, in-domain, and adjacent-domain pools. Then place each candidate on the actual input-to-output path and record semantics, shapes, timing, preprocessing, training-only signals, deployment inputs, dependencies, rights, and cost.

A B-prime or C-prime label requires an explicit adaptation and new validation. A shape match, a similar paper title, or a better aggregate score is not enough. Start with a reversible single-module control, disclose side effects, and reject the transfer when it changes the task or depends on unavailable information.

## 6. Separate innovation from workload

Innovation asks what new problem, mechanism, or independently supported claim is present. Workload asks what was implemented, reproduced, migrated, measured, documented, and made reviewable. One experiment can support both axes, but its role must be recorded separately.

Paper count, module count, acceptance, or a verbal threshold cannot substitute for an evidence matrix. When a current institutional requirement is missing, keep the rule state pending, identify the document to check, and continue only with conditional planning.

## 7. Audit novelty, repo reproduction, proofs, fairness, and raw logs before writing

Split an idea into atomic claims for multi-query novelty checks before writing code, and reproduce baseline repositories README-first from the smallest trustworthy target with explicit `PATCHES` comparability ledgers. Once experiments finish (`CS6`), audit evaluation scripts across five hard gates—fake ground truth (including uncalibrated LLM-as-a-Judge), normalization distortion, phantom results, data/time/cross-project leakage & benchmark contamination, and comparative fairness (asymmetric HPO, parameter/FLOPs/test-time token budgets, extra data)—alongside statistical significance tests, Micro/Macro benchmark breakdowns, Coordinated Omission checks, and adaptive-attacker security tests. Verify every metric against raw logs using `python3 -B <CORE_SKILL_DIR>/scripts/verify_paper_numbers.py` (co-installed with `academic-stitcher-skill`, or follow the manual fallback checklist marked `not_run`) before drafting a single result sentence.

## 8. Enforce three-track compliance, citations, anonymity, and gated rebuttals

Match section budgets and mandatory gates to the target CS track: AI/ML 8–9p (NeurIPS/ACL Checklists, LLM usage disclosure, Limitations, Ethics/IRB/PII), Systems/Net/Sec/SE 10–12p (alternative design trade-offs, three-statement evaluation rule, Threat Model & Responsible Disclosure for Security, Threats to Validity for SE, ACM/USENIX Artifact Evaluation readiness), or Chinese graduate thesis (distinct Proposal, Mid-term, and Blind-Review Thesis blueprints, `GB/T 7714-2015`, strict blind-review anonymization vs post-defense archival `--camera-ready`). Run `python3 -B <CORE_SKILL_DIR>/scripts/audit_latex_citations.py`, `verify_paper_numbers.py`, and `check_submission_anonymity.py` alongside three-layer citation context checks. Stress-test the draft with a 200-word Kill-Argument attack, and constrain OpenReview/ICML/HotCRP/Shepherding rebuttals and Chinese thesis blind-review modification tables with strict Provenance, Commitment, and Coverage gates.

## Common traps

1. **A project larger than its resources**: shrink the question or time-box a pilot before adding more components.
2. **Linear reading without evidence structure**: route each paper section to a specific decision and retain conflicts.
3. **Renaming or stacking as contribution**: require actual mechanism/interface change and isolated validation.
4. **Public data or open code treated as automatically usable**: verify rights, versions, access, preprocessing, and reproducibility.
5. **Counts replacing judgment**: split innovation, workload, overlap, and delivery evidence into separate ledgers.
6. **Experiment wishlist replacing inference**: remove runs that cannot change a claim decision; add the control or failure test that can.
7. **Failed runs disappearing from the story**: preserve them and state whether they narrow, redesign, or stop the claim.
8. **Novelty claimed from memory or silent baseline patching**: require dated multi-query prior-work checks and explicit `PATCHES` comparability logs.
9. **Unfair compute/HPO budgets, missing significance tests, or closed-loop tail-latency masking**: enforce matched HPO/compute parity, paired significance tests, Micro/Macro breakdowns, Coordinated Omission checks, and adaptive-attacker evaluations.
10. **Wrong-context citations, missing venue checklists/LLM disclosures, or blind-review leaks**: verify citation context, mandatory CFP compliance gates, and strict anonymization (never passing `--camera-ready` on a Chinese blind-review thesis).
11. **Unapproved rebuttal promises or unverified new numbers**: lock venue rules (OpenReview/ICML/HotCRP/Shepherding/thesis response table) and block paste-ready text until every fact and commitment passes all three gates.

## Five rules to keep

1. Prove that the work can run under the available constraints before arguing that it is novel.
2. Treat A/B/C as a claim-relative evidence boundary, not a relabeling shortcut.
3. Turn every central claim into a testable evidence contract, then verify raw logs, statistical rigor, and fairness before drafting prose.
4. Keep innovation, workload, evidence state, run state, and current formal requirements in separate ledgers.
5. Never report a deterministic check, blind-routing test, citation lookup, or rebuttal edit as verified unless its actual artifact was observed.
