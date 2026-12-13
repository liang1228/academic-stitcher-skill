# Academic Research Planning & CS Paper Lifecycle Skills — Index

> Release `v4.1.0`: one evidence-bound core (`v2.9.0`) plus nine independent specialist skills covering the complete `CS0` → `CS9` Computer Science paper lifecycle across AI/ML venues, Systems/Networking/Security/SE venues, and Chinese Master/PhD theses—paired with three zero-dependency Python stdlib verification tools and an optional external skill interop bridge.

## Shared material

- [Method digest](./DIGEST.md)
- [Shared glossary](./GLOSSARY.md)
- [CS lifecycle orchestration reference](./skills/academic-stitcher-skill/references/cs-pipeline-orchestration.md)

## Core process contract

The core is a gated workflow rather than a prose shortcut:

`S0 scope → S1 intake → S2 route-lock → S3 evidence-ledger → S4 integrity-gate → S5 architecture → S6 authorized-work → S7 independent-audit → S8 delivery-stop`

Every response reports the authorized checkpoint, evidence coverage, executed and unexecuted work, gate status, and one observable next checkpoint. A plan is not an experiment, a reported number is not a reproduction, and file validation is not model evaluation.

## Skill list (1 Core + 9 Specialists)

### Core story, experiment, writing, and orchestration base (`CS4`–`CS5`, `CS7`, `S0`–`S8`)

- [academic-stitcher-skill](./skills/academic-stitcher-skill/SKILL.md): gated core router (`v2.9.0`) for hybrid-paper stories (`story-architecture`, `CS4`), claim-driven experiments (`claim-driven-experiment`, `CS5`), section drafting (`section-draft`, `CS7`), structural polishing (`nature-polish`, `CS7`), multi-lens reviewer audit (`reviewer-audit`, `CS9`), full CS pipeline orchestration (`full-pipeline`), and the three bundled deterministic Python stdlib scripts under `<CORE_SKILL_DIR>/scripts/` (`audit_latex_citations.py`, `verify_paper_numbers.py`, `check_submission_anonymity.py`).

### Entry, novelty, and paper evidence (`CS0`–`CS2`)

- [direction-feasibility-foundation-map](./skills/direction-feasibility-foundation-map/SKILL.md) (`CS0`): evaluate literature activity, foundations, support, resource hard gates, and time-boxed minimum-pilot exit rules.
- [cs-novelty-and-reproduction-gate](./skills/cs-novelty-and-reproduction-gate/SKILL.md) (`CS1`): audit atomic novelty claims against recent CS venues and execute README-first repository reproduction with conservative `PATCHES` boundaries.
- [purpose-driven-paper-decomposition](./skills/purpose-driven-paper-decomposition/SKILL.md) (`CS2`): triage papers by reading decision and statically extract task, baseline, module, interface, and paper-vs-code provenance evidence.

### Architecture, module transfer, and delivery axes (`CS3`–`CS4`)

- [variable-granularity-abc-research-architecture](./skills/variable-granularity-abc-research-architecture/SKILL.md) (`CS3`): distinguish inherited, changed, added, and historically attributed components at the current granularity (`A*`).
- [three-domain-module-search-dataflow-adaptation](./skills/three-domain-module-search-dataflow-adaptation/SKILL.md) (`CS3`): search candidates across three domain scopes and validate pre-training `B′/C′` adaptation along the real train/deploy dataflow.
- [innovation-workload-dual-axis](./skills/innovation-workload-dual-axis/SKILL.md) (`CS4`): map contribution evidence and auditable workload to experiments, chapters, and formal thesis/review requirements on separate axes.

### Theory/experiment audit, LaTeX/citations/double-blind, and rebuttal/defense (`CS6`, `CS8`–`CS9`)

- [cs-theory-and-experiment-audit](./skills/cs-theory-and-experiment-audit/SKILL.md) (`CS6`): verify formulas, complexity, and proofs; audit evaluation code for fake GT, leakage, comparative HPO/compute fairness, statistical significance, and Systems/Security/SE rigor; and run raw-log `result-to-claim` routing.
- [cs-latex-citation-and-figure-ops](./skills/cs-latex-citation-and-figure-ops/SKILL.md) (`CS8`): enforce AI/ML (Checklist/LLM disclosure/Limitations), Systems/Security/SE (Threat Model/Threats to Validity/AE), and Chinese thesis (proposal/midterm/blind-review anonymization/`GB/T 7714-2015`) blueprints, three-layer citation audit, deterministic figure specs, and pre-submission checks.
- [cs-rebuttal-and-defense-suite](./skills/cs-rebuttal-and-defense-suite/SKILL.md) (`CS9`): run 200-word Kill-Argument adversarial reviews, three-gate OpenReview/ICML/HotCRP/Shepherding rebuttals, Chinese thesis blind-review modification response tables, and conference talk/poster/defense decks.

## Complete `CS0` → `CS9` lifecycle sequence

| Stage | Goal | Default Owner | Deterministic Script Gate (requires co-installed `academic-stitcher-skill`) |
|---|---|---|---|
| `CS0` | Direction viability, foundation map & resource hard gates | `direction-feasibility-foundation-map` | — |
| `CS1` | Atomic novelty check & README-first baseline repo reproduction | `cs-novelty-and-reproduction-gate` | — |
| `CS2` | Purpose-driven paper triage & static paper-vs-code provenance | `purpose-driven-paper-decomposition` | — |
| `CS3` | Variable-granularity `A*` boundary & three-domain `B′/C′` dataflow contract | `variable-granularity-abc-research-architecture` + `three-domain-module-search-dataflow-adaptation` | — |
| `CS4` | Research story spine & innovation/workload dual-axis mapping | `academic-stitcher-skill` (`story-architecture`) + `innovation-workload-dual-axis` | — |
| `CS5` | Falsifiable experiment matrix, run order (`sanity → polish`) & failure reflux | `academic-stitcher-skill` (`claim-driven-experiment`) | — |
| `CS6` | Proof/complexity audit, 5-hazard eval code & fairness audit, raw-log `result-to-claim` | `cs-theory-and-experiment-audit` | `python3 -B <CORE_SKILL_DIR>/scripts/verify_paper_numbers.py` |
| `CS7` | Section drafting, structural polish & terminology/consistency control | `academic-stitcher-skill` (`section-draft`, `nature-polish`, `references/manuscript-control.md`) | — |
| `CS8` | Track blueprint, Checklist/AE/`GB/T 7714`, 3-layer citation, figure spec & double-blind gate | `cs-latex-citation-and-figure-ops` | `python3 -B <CORE_SKILL_DIR>/scripts/{audit_latex_citations,verify_paper_numbers,check_submission_anonymity}.py` |
| `CS9` | 200-word Kill-Argument, 3-gate Rebuttal/HotCRP/Shepherding/blind-review response & defense | `cs-rebuttal-and-defense-suite` + `academic-stitcher-skill` (`reviewer-audit`) | — |

`<CORE_SKILL_DIR>` resolves by runtime: Codex `~/.codex/skills/academic-stitcher-skill` (Windows `%USERPROFILE%\.codex\skills\academic-stitcher-skill`), Antigravity/Agents `~/.agents/skills/academic-stitcher-skill`, Claude Code `~/.claude/skills/academic-stitcher-skill`, or repo checkout `./skills/academic-stitcher-skill`. If `<CORE_SKILL_DIR>/scripts/` is unavailable, mark mechanical checks `not_run` and follow each skill's manual fallback checklist.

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
    F <-->|composes-with| N
    F <-->|composes-with| P
    F <-.->|contrasts-with| P
    N <-->|composes-with| P
    N <-->|composes-with| A
    N <-->|composes-with| M
    N <-->|composes-with| T
    A -->|depends-on| P
    P -->|composes-with| A
    P <-->|composes-with| M
    A <-->|composes-with| M
    A <-->|composes-with| W
    M <-->|composes-with| T
    W -->|depends-on| P
    W -->|depends-on| A
    T <-->|composes-with| W
    L -->|depends-on| T
    T -->|composes-with| L
    L <-->|composes-with| W
    L <-->|composes-with| R
    R <-->|composes-with| T
    R <-->|composes-with| W
```

## Shared operating rules

- A relationship in this map is a routing aid, not a claim that one skill can complete the next skill's work.
- Every result must expose evidence state (`supplied`/`reported`/`reproduced`/`inferred`/`proposed`/`missing`), unresolved assumptions, rights/access constraints, and the next verification action.
- Every specialist skill works standalone with explicit manual fallback checklists; automated execution of the three deterministic Python scripts requires co-installing `academic-stitcher-skill` with Python 3.8+ stdlib, and optional external execution skills are invoked only when reachable and confirmed by the user.
- Missing formal rules remain `pending`; deterministic scripts are not reported as executed unless their actual command output was observed.

Each skill keeps its own trigger tests and validation record under `skills/<skill-name>/`.
