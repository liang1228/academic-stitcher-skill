# Academic Research Planning & CS Paper Lifecycle Skills — Index

> One evidence-bound core (`v2.8.0`) plus nine independent specialist skills covering the complete Computer Science paper lifecycle across AI/ML venues, Systems/Networking/Security/SE venues, and Chinese Master/PhD theses—paired with three zero-dependency deterministic Python verification tools and an optional external skill interop bridge.

## Shared material

- [Method digest](./DIGEST.md)
- [Shared glossary](./GLOSSARY.md)
- [CS lifecycle orchestration reference](./skills/academic-stitcher-skill/references/cs-pipeline-orchestration.md)

## Core process contract

The core is a gated workflow rather than a prose shortcut:

`S0 scope → S1 intake → S2 route-lock → S3 evidence-ledger → S4 integrity-gate → S5 architecture → S6 authorized-work → S7 independent-audit → S8 delivery-stop`

Every response reports the authorized checkpoint, evidence coverage, executed and unexecuted work, gate status, and one observable next checkpoint. A plan is not an experiment, a reported number is not a reproduction, and file validation is not model evaluation.

## Skill list (1 Core + 9 Specialists)

### Core story, experiment, writing, and orchestration base

- [academic-stitcher-skill](./skills/academic-stitcher-skill/SKILL.md): gated core router for hybrid-paper stories (`story-architecture`), claim-driven experiments (`claim-driven-experiment`), section drafting (`section-draft`), structural polishing (`nature-polish`), reviewer audit (`reviewer-audit`), full CS pipeline orchestration (`full-pipeline`), and bundled deterministic scripts (`audit_latex_citations.py`, `verify_paper_numbers.py`, `check_submission_anonymity.py`).

### Entry, novelty, and baseline reproduction (`CS0`–`CS2`)

- [direction-feasibility-foundation-map](./skills/direction-feasibility-foundation-map/SKILL.md): evaluate activity, foundations, support, resources, and minimum-pilot gates.
- [cs-novelty-and-reproduction-gate](./skills/cs-novelty-and-reproduction-gate/SKILL.md): audit atomic novelty claims against recent CS venues and execute README-first repository reproduction with conservative patch boundaries.
- [purpose-driven-paper-decomposition](./skills/purpose-driven-paper-decomposition/SKILL.md): extract task, baseline, module, interface, and paper-vs-code conflict evidence according to the reading goal.

### Architecture, module transfer, and delivery axes (`CS3`–`CS4`)

- [variable-granularity-abc-research-architecture](./skills/variable-granularity-abc-research-architecture/SKILL.md): distinguish inherited, changed, added, and historically attributed components at the current granularity (`A*`).
- [three-domain-module-search-dataflow-adaptation](./skills/three-domain-module-search-dataflow-adaptation/SKILL.md): search candidates across three domain scopes and validate `B′/C′` adaptation along the real train/deploy dataflow.
- [innovation-workload-dual-axis](./skills/innovation-workload-dual-axis/SKILL.md): map contribution evidence and auditable workload to experiments, chapters, and formal thesis/review requirements on separate axes.

### Theory/experiment audit, LaTeX/citations/double-blind, and rebuttal/defense (`CS6`–`CS9`)

- [cs-theory-and-experiment-audit](./skills/cs-theory-and-experiment-audit/SKILL.md): verify formulas, complexity, and proofs; audit evaluation code for fake ground truth/leakage; and run deterministic raw-log `result-to-claim` routing.
- [cs-latex-citation-and-figure-ops](./skills/cs-latex-citation-and-figure-ops/SKILL.md): enforce AI/ML, Systems, or Chinese thesis blueprints, three-layer citation audit, deterministic figure specs, and double-blind submission checks.
- [cs-rebuttal-and-defense-suite](./skills/cs-rebuttal-and-defense-suite/SKILL.md): run 200-word Kill-Argument adversarial reviews, three-gate (Provenance/Commitment/Coverage) OpenReview/ICML/HotCRP rebuttals, and conference talk/thesis defense decks.

## Recommended sequence (`CS0` → `CS9`)

1. Uncertain direction or resources → `direction-feasibility-foundation-map`.
2. Concrete CS idea or open-source baseline repo → `cs-novelty-and-reproduction-gate`.
3. Known paper set or paper-vs-code conflicts → `purpose-driven-paper-decomposition`.
4. Mixed inherited and new work across papers → `variable-granularity-abc-research-architecture`.
5. Stable baseline needing transferred module `B′/C′` → `three-domain-module-search-dataflow-adaptation`.
6. Build research story / plan falsifiable experiments → `academic-stitcher-skill` (`story-architecture` → `claim-driven-experiment`), plus `innovation-workload-dual-axis` for thesis/workload balance.
7. Proofs written or experiments finished → `cs-theory-and-experiment-audit` + `scripts/verify_paper_numbers.py`.
8. Draft, polish, and format for AI/ML, Systems, or Chinese thesis → `academic-stitcher-skill` (`section-draft` / `nature-polish`) + `cs-latex-citation-and-figure-ops` + `scripts/audit_latex_citations.py` + `scripts/check_submission_anonymity.py`.
9. Pre-submission hostile stress test, external reviews, or oral defense → `cs-rebuttal-and-defense-suite` + `academic-stitcher-skill` (`reviewer-audit`).

## Relationship map

```mermaid
graph LR
    S["academic-stitcher-skill (Core)"] -->|orchestrates| F["direction-feasibility"]
    S -->|orchestrates| N["cs-novelty-reproduction"]
    S -->|orchestrates| P["purpose-driven-decomp"]
    S -->|orchestrates| A["variable-granularity-abc"]
    S -->|orchestrates| M["three-domain-adaptation"]
    S -->|orchestrates| W["innovation-workload"]
    S -->|orchestrates| T["cs-theory-exp-audit"]
    S -->|orchestrates| L["cs-latex-citation-ops"]
    S -->|orchestrates| R["cs-rebuttal-defense"]
    F -->|composes-with| N
    F -->|composes-with| P
    F -.->|contrasts-with| P
    N -->|composes-with| P
    N -->|composes-with| M
    N -->|composes-with| T
    A -->|depends-on| P
    P -->|composes-with| A
    P -->|composes-with| M
    A -->|composes-with| M
    A -->|composes-with| W
    W -->|depends-on| P
    W -->|depends-on| A
    L -->|depends-on| T
    L -->|composes-with| R
    T -->|composes-with| W
    R -->|composes-with| T
```

## Shared operating rules

- A relationship in this map is a routing aid, not a claim that one skill can complete the next skill's work.
- Every result must expose evidence state (`supplied`/`reported`/`reproduced`/`inferred`/`proposed`/`missing`), unresolved assumptions, rights/access constraints, and the next verification action.
- Every skill works 100% standalone with explicit local fallbacks; optional external execution skills are invoked only when reachable and confirmed by the user.
- Missing formal rules remain `pending`; deterministic scripts are not reported as executed unless their actual command output was observed.

Each skill keeps its own trigger tests and validation record under `skills/<skill-name>/`.
