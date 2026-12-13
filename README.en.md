# academic-stitcher-skill

<div align="center">

<p>
  <a href="https://github.com/liang1228/academic-stitcher-skill"><img src="https://img.shields.io/badge/version-4.1.0-2563eb?style=for-the-badge" alt="Version 4.1.0"></a>
  <a href="https://github.com/liang1228/academic-stitcher-skill/tree/main/skills"><img src="https://img.shields.io/badge/skills-1%20core%20%2B%209%20specialists-7c3aed?style=for-the-badge" alt="One core and nine CS specialists"></a>
  <a href="https://github.com/liang1228/academic-stitcher-skill/tree/main/skills"><img src="https://img.shields.io/badge/validation-71%2F72%20blind%20routes%20%7C%2053%2F53%20unit-16a34a?style=for-the-badge" alt="71/72 blind routing and 53/53 deterministic unit tests"></a>
</p>
<p>
  <a href="https://github.com/liang1228/academic-stitcher-skill"><img src="https://img.shields.io/badge/platforms-Codex%20%7C%20Antigravity%20%7C%20Claude%20Code-0f172a?style=flat-square" alt="Supported agent runtimes"></a>
  <a href="README.md"><img src="https://img.shields.io/badge/language-zh--cn%20%7C%20en-f97316?style=flat-square" alt="Chinese and English documentation"></a>
  <a href="https://github.com/liang1228/academic-stitcher-skill/commits/main"><img src="https://img.shields.io/github/last-commit/liang1228/academic-stitcher-skill?style=flat-square" alt="Last commit"></a>
</p>

<h3>Turn CS research questions into auditable, reversible, deliverable workflows</h3>

<p>
  Structured academic research and CS paper lifecycle skills for AI coding agents (core <code>v2.9.0</code> + 9 standalone specialists):<br>
  end-to-end <code>CS0 → CS9</code> evidence gates across <strong>AI/ML venues</strong>, <strong>CS Systems/Networking/Security/SE venues</strong>, and <strong>Chinese Master/PhD theses</strong>.
</p>

<p>
  <a href="#-three-minute-start">🚀 Three-minute start</a> ·
  <a href="#routes">🧭 Choose an entry</a> ·
  <a href="INDEX.md">📚 Read the index</a> ·
  <a href="GLOSSARY.md">🧩 Browse the glossary</a>
</p>

</div>

> [!NOTE]
> This is not a prompt dump. It is a public skill collection built around routing, an evidence ledger, quality gates, deterministic verification scripts, and the next checkpoint. A story may organize evidence, but it cannot replace missing experiments, hide negative results, bypass comparative fairness, or invent attribution.

<table align="center">
  <tr>
    <td align="center" width="25%"><strong>1 + 9</strong><br><sub>one core base (v2.9.0)<br>nine lifecycle specialists</sub></td>
    <td align="center" width="25%"><strong>3 CS Tracks</strong><br><sub>AI/ML · Systems/Sec/SE<br>Chinese graduate theses</sub></td>
    <td align="center" width="25%"><strong>Evidence-bound</strong><br><sub>6-state ledger, significance<br>fairness &amp; raw-log grounding</sub></td>
    <td align="center" width="25%"><strong>Rollback-ready</strong><br><sub>small actions, stop gates<br>3-runtime install &amp; zero cache</sub></td>
  </tr>
</table>

## Contents

<details>
<summary><strong>Expand navigation</strong></summary>

- [✨ Core Features](#-core-features)
- [🚀 Three-minute Start](#-three-minute-start)
- [Research Story Spine](#research-story-spine)
- [Skill Flow](#skill-flow)
- [Complete Process & Hard Boundaries](#complete-process--hard-boundaries)
- [Routes](#routes)
- [Quick Examples](#quick-examples)
- [Repository Layout](#repository-layout)
- [Scope & Boundaries](#scope--boundaries)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Validation](#validation)
- [Output Contract](#output-contract)
- [Design & Maintenance Principles](#design--maintenance-principles)
- [Contributing](#contributing)
- [License](#license)
- [Changelog](#changelog)

</details>

## ✨ Core Features

| Capability | What you get |
|---|---|
| 🧭 **Core + nine entries (`CS0 → CS9`)** | End-to-end coverage from direction feasibility, atomic novelty & README-first repo reproduction, paper decomposition, A/B/C boundaries, module transfer, dual-axis workload, experiment design, proof & leakage/fairness audit, three-track LaTeX/citations/anonymity, to Kill-Argument/Rebuttal/defense |
| 🔬 **Three-track CS rigor** | AI/ML statistical significance, HPO/compute fairness, NeurIPS/ACL Checklists & LLM disclosure; Systems/Sec/SE Threat Models, adaptive attackers, Threats to Validity, ACM/USENIX Artifact Evaluation, Coordinated Omission & HotCRP/Shepherding; Chinese proposal/midterm/thesis blueprints, `GB/T 7714-2015`, strict blind-review anonymization & modification response tables |
| ⚙️ **Deterministic verifiers** | Bundles three zero-dependency Python stdlib scripts in the core (`audit_latex_citations.py`, field-bound `verify_paper_numbers.py`, `check_submission_anonymity.py`) plus explicit manual fallback checklists when scripts are unavailable |
| 🧱 **Bidirectional graph & clear exclusions** | Symmetric `related_skills` metadata across the 1+9 suite with explicit collision boundaries, stop conditions, and pending checks |
| 📐 **Multi-runtime installation** | Ready-to-run non-nesting install snippets for **Codex (`~/.codex/skills`)**, **Antigravity/Agents (`~/.agents/skills`)**, and **Claude Code (`~/.claude/skills`)**; specialists run standalone with manual fallback or with co-installed `academic-stitcher-skill` for automated script gates |
| ✅ **Honest tiered validation** | Strictly separates verified blind-routing baselines, deterministic unit tests, and fixture coverage—never passing off unexecuted fixtures as passed blind tests |

## 🚀 Three-minute Start

### 1. Choose by the question

| Stage | If you are asking… | Start here | First deliverable |
|---|---|---|---|
| `CS0` | Can this direction run? | <code>direction-feasibility-foundation-map</code> | 3-signal card, resource gates, and a time-boxed pilot |
| `CS1` | Is this idea novel / how to reproduce this repo faithfully? | <code>cs-novelty-and-reproduction-gate</code> | Atomic prior-work overlap table, README-first repro plan, and `PATCHES` ledger |
| `CS2` | How should I triage this paper set & audit static paper-vs-code conflicts? | <code>purpose-driven-paper-decomposition</code> | Purpose-based triage, 8-column component-evidence map, and static conflict list |
| `CS3` | What did the second paper actually add? | <code>variable-granularity-abc-research-architecture</code> | 8-column A/B/C inherited–changed–new ledger |
| `CS3` | Can this module enter the reproduced baseline? | <code>three-domain-module-search-dataflow-adaptation</code> | Three-domain pool, train/deploy contracts, and single-module control |
| `CS4` | Is the gap in novelty or thesis workload? | <code>innovation-workload-dual-axis</code> | 8-column innovation × workload matrix with pending policy gates |
| `CS4` | How do I turn several papers into one spine? | <code>academic-stitcher-skill</code> → <code>story-architecture</code> | Story Spine, Claim–Evidence–Boundary Map, and section order |
| `CS5` | How do I turn a claim into falsifiable experiments? | <code>academic-stitcher-skill</code> → <code>claim-driven-experiment</code> | Claim Ladder, experiment matrix, run gates, and failure reflux |
| `CS6` | Do proofs hold / is eval code leak-free & fair / do numbers match logs? | <code>cs-theory-and-experiment-audit</code> | Proof table, 5-hazard code & fairness audit, statistical significance, and Result-to-Claim routing |
| `CS7` | How do I draft sections, polish structure, and lock terminology? | <code>academic-stitcher-skill</code> → <code>section-draft</code> / <code>nature-polish</code> | Alignment Checkpoint, Terminology Ledger, and evidence-calibrated draft |
| `CS8` | How to format for NeurIPS/OSDI/S&P/ICSE/thesis, audit citations & anonymity? | <code>cs-latex-citation-and-figure-ops</code> | Three-track compliance blueprint, 3-layer citation ledger, figure spec, and blind-check table |
| `CS9` | Need a hostile 200-word attack, OpenReview/HotCRP rebuttal, thesis revision table, or defense deck? | <code>cs-rebuttal-and-defense-suite</code> | Kill-Argument adjudication, 3-gate rebuttal / thesis blind-review table, and talk/Q&A deck |

### 2. Start with an explicit request

```text
I have three papers: A is the baseline, B is a module from a nearby domain,
and C is a data-processing change. First freeze each component's source,
actual change, and evidence state. Then decide whether the combination is
necessary and rebuild the Introduction, Method, Experiments, and Discussion.
Mark unsupported parts as missing/proposed; do not invent results.
```

### 3. Keep the complete entry directory

Do not copy only <code>SKILL.md</code>. The runtime entry, <code>agents/openai.yaml</code>, manifest, references, static assets, scripts, and validation files together form a reviewable skill.

<p align="center">
  <a href="INDEX.md"><strong>→ See the complete CS0–CS9 index and bidirectional relationship map</strong></a>
</p>

## Research Story Spine

The core does not “package” results for the user. It organizes existing evidence into an argument that can be questioned and falsified:

| Stage | Question to answer | Do not replace it with |
|---|---|---|
| <strong>01 · Pressure</strong> | Why does the current problem matter? | Hype, interest, or slogans |
| <strong>02 · Failure</strong> | Under what concrete condition does the inherited baseline fail? | A post-hoc weakness |
| <strong>03 · Gap</strong> | Why can existing methods not solve it directly? | An unsupported gap statement |
| <strong>04 · Design</strong> | Why this module, dataflow, or interface? | Name similarity or shape matching |
| <strong>05 · Mechanism</strong> | What mechanism produces a measurable prediction? | Treating a score gain as causality |
| <strong>06 · Evidence</strong> | Which control, ablation, or failure supports it? | Keeping only the prettiest result |
| <strong>07 · Boundary</strong> | When does the claim weaken or fail? | Stronger wording over pending evidence |

```text
problem pressure → inherited baseline → failure mode → unresolved gap → design principle
              → changed module → mechanism → measurable prediction → evidence → boundary
```

Once the spine is frozen, <code>claim-driven-experiment</code> (<code>CS5</code>) connects each central claim to a main test, control, ablation, robustness/failure check, run order, and paper placement. It designs the evidence bridge; it does not pretend to have run experiments.

## Skill Flow

```mermaid
flowchart LR
    Q(["📝 CS research task"]) --> R{"🧭 Which CS0–CS9 stage?"}
    R --> F["CS0 · Direction / feasibility<br/>direction-feasibility"]
    R --> N["CS1 · Novelty / repo repro<br/>cs-novelty-reproduction"]
    R --> P["CS2 · Paper decomposition<br/>purpose-driven-decomp"]
    R --> A["CS3 · A/B/C boundaries<br/>variable-granularity-abc"]
    R --> M["CS3 · Module transfer<br/>three-domain-adaptation"]
    R --> W["CS4 · Innovation / workload<br/>innovation-workload"]
    R --> S["CS4/5/7 · Story / exp / prose<br/>academic-stitcher-skill"]
    R --> T["CS6 · Proof / leak / log audit<br/>cs-theory-exp-audit"]
    R --> L["CS8 · Track / cite / blind ops<br/>cs-latex-citation-ops"]
    R --> B["CS9 · Kill-Arg / rebuttal / talk<br/>cs-rebuttal-defense"]
    F & N & P & A & M & W & S & T & L & B --> G["📒 6-State Ledger + Deterministic Gates"]
    G --> K(["✅ Next observable checkpoint"])

    classDef input fill:#eff6ff,stroke:#2563eb,color:#0f172a
    classDef route fill:#f5f3ff,stroke:#7c3aed,color:#1e1b4b
    classDef cs fill:#ecfeff,stroke:#0891b2,color:#164e63
    classDef ledger fill:#ecfdf5,stroke:#059669,color:#064e3b
    class Q,K input
    class F,P,A,M,W,S route
    class N,T,L,B cs
    class G ledger
```

At runtime, the workflow is:

1. **Identify stage & track**: locate the `CS0 → CS9` task (direction, novelty/repro, paper decomposition, A/B/C, module transfer, dual-axis, story/experiments, proof & code audit, three-track LaTeX/compliance, or rebuttal/defense) and target track (AI/ML, Systems/Security/SE, or Chinese graduate thesis).
2. **Select one primary entry**: read the matching <code>SKILL.md</code> and check neighboring exclusion rules.
3. **Freeze the boundary**: state the claim, comparator, inputs/outputs, venue/university rules, and missing data.
4. **Build the evidence ledger**: record 6-state evidence, assumptions, rights, versions, patches, controls, statistical tests, and limitations.
5. **Run the smallest action & mechanical gate**: prefer reversible actions and `<CORE_SKILL_DIR>/scripts/*.py` checks (using the manual fallback checklist marked `not_run` if scripts are unavailable).
6. **Return a checkpoint**: provide pass conditions, stop conditions, pending checks, and one observable next action.

## Complete Process & Hard Boundaries

The core is not a generator that sees papers and immediately writes results. It is a stateful, stoppable workflow spanning `CS0 → CS9`:

`S0 scope → S1 intake → S2 route-lock → S3 evidence-ledger → S4 integrity-gate → S5 architecture → S6 authorized-work → S7 independent-audit → S8 delivery-stop`

| Stage | Required artifact | If the gate does not pass |
|---|---|---|
| `S0–S2` | Scope, authorized checkpoint, input inventory, and one primary route | Do not enter manuscript prose or result claims; resolve scope, inputs, or route collision |
| `S3–S4` | Claim–evidence–provenance ledger plus fairness, rights, and attribution checks | Mark `missing`/`hold`/`blocked`; wording cannot repair the gap |
| `S5–S6` | Bounded claim, mechanism, prediction, and the authorized plan/draft/audit artifact | Deliver only the current checkpoint; do not report downstream work as complete |
| `S7–S8` | Independent audit, executed/not-executed record, and one observable next checkpoint | Preserve failure and uncertainty; reflux or stop |

Hard boundaries: a plan is not an experiment, a reported number is not a reproduction, a score difference is not mechanism proof, a story is not post-hoc motivation, fixture coverage is not blind-test verification, and file validation is not model evaluation. When evidence is missing, return a bounded placeholder and the smallest evidence-producing task.

### Manuscript control layer

The core treats scientific writing as auditable control work, not sentence-only editing:

| Control | Delivery rule |
|---|---|
| **Alignment Checkpoint** | Freeze the central claim, reader question, terminology, paragraph map, and lead evidence before a long draft; stop at `confirm` when a high-leverage assumption is unresolved |
| **Terminology Ledger** | Lock canonical forms for methods, models, datasets, metrics, variables, and abbreviations; translation and polishing cannot drift silently |
| **Result Allocation** | Classify results as core, necessary support, qualification, robustness, heterogeneity, provenance detail, or boundary, then place them in main text, captions, Methods/source data, or SI |
| **Consistency Sweep** | Reconcile numbers and tables first, then claims versus data, units/terms/cross-references, and redundancy; mechanical findings require human inspection |
| **Review Freeze** | Use an immutable source packet, freeze lens reports before synthesis, and never call same-context work blind review |
| **Revision Readiness** | Keep `action`, `work_status`, `verification_evidence`, and `package_readiness` separate; no inspectable artifact means no `VERIFIED_DONE` |

These are generic evidence-bound controls, not official Nature or venue policy. Current conference CFP, journal, and institutional requirements take precedence.

## Routes

| Entry | Stage | Use it for | Typical trigger |
|---|---|---|---|
| <code>academic-stitcher-skill</code> | `CS4/5/7/9` + orch | Hybrid-paper stories, claim-driven experiments, manuscript sections, structural polish, 4-lens review, CS lifecycle orchestration, and 3 bundled verification scripts | “Turn these modules into one research argument / run the CS pipeline” |
| <code>direction-feasibility-foundation-map</code> | `CS0` | Direction viability, foundation map, resource hard gates, and a time-boxed minimum pilot | “Can this direction run?” |
| <code>cs-novelty-and-reproduction-gate</code> | `CS1` | Atomic novelty checks against recent CS venues and README-first baseline repo reproduction with `PATCHES` ledgers | “Is this idea novel / reproduce this repo faithfully” |
| <code>purpose-driven-paper-decomposition</code> | `CS2` | Paper triage, four-entry static reading, baseline/module/interface extraction, and static paper-vs-code conflict evidence | “Decompose these papers for reproduction” |
| <code>variable-granularity-abc-research-architecture</code> | `CS3` | Reuse across papers, A/B/C envelopes, and inherited versus new contribution boundaries | “What did the second paper actually add?” |
| <code>three-domain-module-search-dataflow-adaptation</code> | `CS3` | Cross-domain module search, pre-training dataflow, B-prime/C-prime, and two-branch train/deploy contracts | “Can this module enter the baseline?” |
| <code>innovation-workload-dual-axis</code> | `CS4` | Innovation gaps, workload gaps, thesis deduplication, and formal rule checks | “Should I add a method or more experiments?” |
| <code>cs-theory-and-experiment-audit</code> | `CS6` | Formula/complexity/proof checks, 5-hazard eval-code leakage & comparative fairness audit, statistical significance, Systems/Security/SE rigor, and raw-log `result-to-claim` routing | “Check proofs / audit eval code & fairness / verify numbers against logs” |
| <code>cs-latex-citation-and-figure-ops</code> | `CS8` | AI/ML (Checklist/LLM disclosure), Systems/Sec/SE (Threat Model/Threats to Validity/AE), Chinese thesis (proposal/midterm/blind-review anonymization/`GB/T 7714`), 3-layer citations & blind checks | “Plan OSDI/NeurIPS/S&P/thesis pages / audit citations / check anonymity” |
| <code>cs-rebuttal-and-defense-suite</code> | `CS9` | 200-word Kill-Argument attack, 3-gate OpenReview/ICML/HotCRP/Shepherding rebuttals, Chinese thesis blind-review modification tables, and talk/poster/defense prep | “Run Kill-Argument / draft OpenReview or HotCRP rebuttal / thesis revision table / prep defense” |

See [INDEX.md](INDEX.md) for the complete `CS0–CS9` map, [DIGEST.md](DIGEST.md) for the method digest, and [GLOSSARY.md](GLOSSARY.md) for shared terms.

## Quick Examples

<details>
<summary><strong>Example 1 · Assess whether a direction can run (CS0)</strong></summary>

> I have a popular computer-vision direction, but nobody in my group can hand it over and the dataset is only verbally promised. Should I continue?

**Auto-routed to:** <code>direction-feasibility-foundation-map</code>

**Expected output:** activity, foundation, support, resource hard gates, reproducibility gaps, a time-boxed pilot, and continue/narrow/stop conditions.

</details>

<details>
<summary><strong>Example 2 · Decompose papers by purpose (CS2)</strong></summary>

> I have 40 papers and two weeks. Split them into must-read, optional, and defer for a reproduction goal, then extract baseline, modules, interfaces, and static paper-vs-code conflict evidence.

**Auto-routed to:** <code>purpose-driven-paper-decomposition</code>

**Expected output:** evidence jobs, component inputs and outputs, dependencies, versions, static implementation conflicts, claims, controls, and pending checks.

</details>

<details>
<summary><strong>Example 3 · Validate a cross-domain module (CS3)</strong></summary>

> My baseline reproduces. A candidate module has matching shapes but requires an auxiliary label unavailable at deployment. Can it be called B-prime?

**Auto-routed to:** <code>three-domain-module-search-dataflow-adaptation</code>

**Expected output:** candidate pools, real dataflow, train/deploy two-branch contracts, a single-module control, rollback conditions, cost, and a B-prime ledger.

</details>

<details>
<summary><strong>Example 4 · Turn a hybrid design into a research story (CS4)</strong></summary>

> I have three papers: A is the baseline, B is a module from a nearby domain, and C is a data-processing change. Explain why the combination is necessary, then rebuild the argument order for the Introduction, Method, Experiments, and Discussion without inventing results.

**Auto-routed to:** <code>academic-stitcher-skill</code> → <code>story-architecture</code>

**Expected output:** a Story Spine, Claim–Evidence–Boundary Map, module attribution, falsifiable tests, section/figure/experiment order, and a reviewer stress test.

</details>

<details>
<summary><strong>Example 5 · Turn the central claim into an experiment loop (CS5)</strong></summary>

> The central claim and baseline are frozen. List the main test, strongest control, decisive ablation, robustness checks, run order, and stop/go gates; do not write any unobserved result.

**Auto-routed to:** <code>academic-stitcher-skill</code> → <code>claim-driven-experiment</code>

**Expected output:** a Claim Ladder, Claim–Evidence–Experiment Matrix, `sanity → baseline → main → decision → polish` order, failure interpretations, and main-paper/appendix placement.

</details>

<details>
<summary><strong>Example 6 · AI/ML leakage, comparative fairness, significance & raw-log audit (CS1 → CS6)</strong></summary>

> Experiments finished. Audit the evaluation script for test leakage, asymmetric HPO budgets, or LLM-as-a-Judge bias, verify every headline metric against raw JSON logs with `verify_paper_numbers.py`, and route the Result-to-Claim decision.

**Auto-routed to:** <code>cs-theory-and-experiment-audit</code> (refluxing baseline mismatches to <code>cs-novelty-and-reproduction-gate</code>)

**Expected output:** 5-hazard code & fairness audit table, field-bound raw-log verification states, paired significance gaps, `supported`/`partial`/`unsupported`/`evidence_not_found` verdicts, and next ablation steps.

</details>

<details>
<summary><strong>Example 7 · Systems / Security / SE venue or Chinese blind-review thesis submission gate (CS8)</strong></summary>

> Preparing an IEEE S&P submission (or Chinese PhD blind-review thesis): plan section budgets, check Threat Model / Artifact Evaluation (or `GB/T 7714-2015` & Chinese blind-review redaction), and run the 3-layer citation and anonymity checks.

**Auto-routed to:** <code>cs-latex-citation-and-figure-ops</code>

**Expected output:** track compliance blueprint, `KEEP/FIX/REPLACE/REMOVE` citation ledger, deterministic figure specs, and `<CORE_SKILL_DIR>/scripts/{audit_latex_citations,verify_paper_numbers,check_submission_anonymity}.py` gate table (never using `--camera-ready` on a Chinese blind-review copy).

</details>

<details>
<summary><strong>Example 8 · 200-word Kill-Argument, HotCRP / OpenReview rebuttal, or thesis revision table (CS9)</strong></summary>

> Received 4 OpenReview reviews (5,000-character limit) or Chinese blind-review reports: decompose every point, enforce Provenance/Commitment/Coverage gates with zero unapproved promises, and draft the response or thesis revision table.

**Auto-routed to:** <code>cs-rebuttal-and-defense-suite</code>

**Expected output:** locked venue/thesis rules, 200-word Kill-Argument table, 8-column 3-gate rebuttal matrix or before/after page-indexed thesis modification table, plus defense slides and Q&A cards.

</details>

## Repository Layout

```text
academic-stitcher-skill/
├── README.md / README.en.md                              # bilingual entry, badges, quick start & 3-runtime install
├── INDEX.md / DIGEST.md                                  # CS0–CS9 index, bidirectional graph & method digest
├── GLOSSARY.md                                           # shared terms, 6-state evidence & CS track definitions
└── skills/
    ├── academic-stitcher-skill/                          # core base (v2.9.0): story, experiments, writing, review & orchestration
    │   ├── SKILL.md
    │   ├── manifest.yaml
    │   ├── agents/openai.yaml
    │   ├── static/                                       # core, route, paper_type, section, language
    │   ├── references/                                   # playbook, writing-suite, manuscript-control, cs-pipeline-orchestration, ctx2skill-evaluation
    │   ├── scripts/                                      # maintenance scripts + 3 zero-dependency CS audit scripts (LaTeX/numbers/anonymity)
    │   └── tests/                                        # core route/boundary fixtures & deterministic unit tests
    ├── direction-feasibility-foundation-map/             # CS0: direction viability & foundation map
    ├── cs-novelty-and-reproduction-gate/                 # CS1: atomic novelty & README-first repo reproduction
    ├── purpose-driven-paper-decomposition/               # CS2: purpose-driven four-entry paper decomposition
    ├── variable-granularity-abc-research-architecture/   # CS3: variable-granularity A+B+C & inherited/new boundaries
    ├── three-domain-module-search-dataflow-adaptation/   # CS3: three-domain module search & train/deploy dataflow
    ├── innovation-workload-dual-axis/                    # CS4: innovation vs. workload dual axes & thesis deduplication
    ├── cs-theory-and-experiment-audit/                   # CS6: proofs, 5-hazard leakage/fairness audit & Result-to-Claim
    ├── cs-latex-citation-and-figure-ops/                 # CS8: 3-track blueprints/compliance, 3-layer citations, figures & anonymity
    └── cs-rebuttal-and-defense-suite/                    # CS9: Kill-Argument, 3-gate rebuttals/thesis revision tables & defense
```

The root is not a single callable skill. It is a public collection of one core base and nine independent specialist entries (usable offline with explicit manual fallbacks, plus an optional interop bridge to external execution skills).

## Scope & Boundaries

### Typical use cases

- Evaluate direction viability, foundations, resource hard gates, and time-boxed pilots (`CS0`);
- Run atomic novelty checks and README-first baseline repository reproduction with `PATCHES` comparability logs (`CS1`);
- Triage a large paper set by purpose and statically extract components, interfaces, and provenance conflicts (`CS2`);
- Resolve `A*` baseline reuse, contribution boundaries, cross-domain module search, and train/deploy dataflow contracts (`CS3`);
- Separate innovation evidence from auditable workload, build a bounded story spine, and turn claims into falsifiable experiments (`CS4–CS5`);
- Audit proofs/complexity, 5-hazard evaluation code leakage & comparative fairness, statistical significance, Micro/Macro benchmarks, adaptive-attacker rigor, and raw-log `Result-to-Claim` verdicts (`CS6`);
- Draft and polish manuscripts across AI/ML venues, Systems/Networking/Security/SE venues, and Chinese graduate theses with 3-layer citation audits, Checklist/AE/`GB/T 7714-2015` compliance, and double-blind/blind-review checks (`CS7–CS8`);
- Run 200-word Kill-Argument stress tests, venue-compliant OpenReview/ICML/HotCRP/Shepherding rebuttals, Chinese thesis blind-review modification tables, and talk/poster/defense prep (`CS9`).

### Explicit non-goals

- fabricated data, citations, experiments, authorship, blind-test pass rates, or review records;
- claiming novelty or inventing recent BibTeX metadata from memory without retrieval;
- silently patching baseline evaluation scripts, hidden reuse, plagiarism, or detection evasion;
- intentionally weak baselines, asymmetric HPO/compute budgets, removed negative results, or closed-loop tail-latency masking;
- hacking conference LaTeX margins/fonts, rubber-stamping Checklists, hiding LLM usage disclosures, or passing `--camera-ready` on a Chinese blind-review thesis;
- making unapproved rebuttal promises or reporting unexecuted scripts/fixtures as verified.

## Prerequisites

| Requirement | Notes |
|---|---|
| **AI Coding Agent** | Codex CLI / Codex Desktop, Antigravity (`.agents/skills`), Claude Code (`.claude/skills`), or another SKILL.md-compatible agent |
| **Python 3.8+ (stdlib only)** | Required at runtime to execute the three bundled deterministic CS audit scripts (`audit_latex_citations.py`, `verify_paper_numbers.py`, `check_submission_anonymity.py`) and local validation/unit tests; zero third-party packages needed. Without Python, each skill provides a manual fallback checklist (marking mechanical gates `not_run`) |
| **skill-creator** | Optional; needed only for external `quick_validate.py` structural checks |

## Installation

This suite supports **Codex**, **Antigravity / Agents**, and **Claude Code**. Always **remove an existing target folder before copying** (to avoid nested `skill-name/skill-name/` folders), and never copy only `SKILL.md`.

### Recommended agent prompt

```text
Install the 1+9 independent skills from:
https://github.com/liang1228/academic-stitcher-skill/tree/main/skills

Copy each selected skill directory intact (SKILL.md, agents/openai.yaml, manifest,
references, static assets, scripts, and validation files) without nesting into
your agent runtime's skills directory (~/.codex/skills, ~/.agents/skills, or ~/.claude/skills).
```

### Windows PowerShell (`pwsh`): install all ten across one or all three runtimes

```powershell
$repo = "C:/path/to/academic-stitcher-skill"
$targets = @(
    (Join-Path $env:USERPROFILE ".codex\skills"),
    (Join-Path $env:USERPROFILE ".agents\skills"),
    (Join-Path $env:USERPROFILE ".claude\skills")
)
# Keep only the path(s) for the runtime(s) you use
foreach ($dest in $targets) {
    New-Item -ItemType Directory -Path $dest -Force | Out-Null
    Get-ChildItem (Join-Path $repo "skills") -Directory | ForEach-Object {
        $dst = Join-Path $dest $_.Name
        if (Test-Path $dst) { Remove-Item $dst -Recurse -Force }
        Copy-Item -LiteralPath $_.FullName -Destination $dst -Recurse -Force
    }
}
```

### macOS / Linux (Bash): install all ten across all three runtimes

```bash
REPO="/path/to/academic-stitcher-skill"
for DEST in "$HOME/.codex/skills" "$HOME/.agents/skills" "$HOME/.claude/skills"; do
  mkdir -p "$DEST"
  for skill in "$REPO"/skills/*; do
    [ -d "$skill" ] || continue
    name="$(basename "$skill")"
    rm -rf "$DEST/$name"
    cp -R "$skill" "$DEST/$name"
  done
done
```

> [!TIP]
> If you use both Antigravity and Claude Code, you can install all ten directories under `~/.agents/skills/` and symlink each into `~/.claude/skills/` (`ln -s "$HOME/.agents/skills/$name" "$HOME/.claude/skills/$name"`) to keep a single source of truth.

### Install one entry (co-install note for deterministic scripts)

Copy the entire <code>skills/&lt;skill-name&gt;/</code> directory to your runtime's skills directory (`~/.codex/skills/<skill-name>`, `~/.agents/skills/<skill-name>`, or `~/.claude/skills/<skill-name>`).

> [!IMPORTANT]
> Every specialist works standalone via its manual fallback checklist; however, **`cs-theory-and-experiment-audit`** and **`cs-latex-citation-and-figure-ops`** **require `academic-stitcher-skill` to be co-installed** in order to execute the three zero-dependency Python verification scripts bundled at `<CORE_SKILL_DIR>/scripts/`.

`<CORE_SKILL_DIR>` resolution by runtime:
- **Codex**: `~/.codex/skills/academic-stitcher-skill` (Windows: `%USERPROFILE%\.codex\skills\academic-stitcher-skill`)
- **Antigravity / Agents**: `~/.agents/skills/academic-stitcher-skill`
- **Claude Code**: `~/.claude/skills/academic-stitcher-skill`
- **Repository checkout**: `./skills/academic-stitcher-skill`

## Validation

Always invoke Python with `-B` and `PYTHONDONTWRITEBYTECODE=1` so no `__pycache__`/`.pyc` artifacts pollute installed skill directories.

### 1. Run core package validation and deterministic unit tests

```bash
# Core manifest, path, link, and zero-cache integrity check
python3 -B skills/academic-stitcher-skill/scripts/validate_package.py --json

# Core deterministic maintenance & 3 CS verification script unit tests
python3 -B -m unittest discover -s skills/academic-stitcher-skill/tests -p "test_*.py" -v
```

### 2. Run the three deterministic CS audit scripts on your manuscript workspace

```bash
# 1) LaTeX citations, BibTeX hygiene, and \label/\ref audit
python3 -B <CORE_SKILL_DIR>/scripts/audit_latex_citations.py <paper_dir> --include-uncited --json

# 2) Paper-to-raw-log numerical grounding (supports optional key/json_path/column/row_filter)
python3 -B <CORE_SKILL_DIR>/scripts/verify_paper_numbers.py --root <project_root> --claims <claims.json> --json

# 3) Double-blind venue & Chinese blind-review thesis check (NEVER pass --camera-ready on a blind-review copy)
python3 -B <CORE_SKILL_DIR>/scripts/check_submission_anonymity.py <paper_dir> --json
# Camera-ready or post-defense non-anonymous archival thesis only:
python3 -B <CORE_SKILL_DIR>/scripts/check_submission_anonymity.py <paper_dir> --camera-ready --json
```

### 3. Optional: run `skill-creator` structural validator

```powershell
$env:PYTHONUTF8 = "1"
$env:PYTHONDONTWRITEBYTECODE = "1"
$validator = "skill-creator/scripts/quick_validate.py"

Get-ChildItem .\skills -Directory | ForEach-Object {
    python -B $validator $_.FullName
}
```

### Tiered validation ledger (blind tests and fixture coverage are never conflated)

| Validation tier | Scope & reporting rule | Observed result |
|---|---|---|
| **Independent Blind-Routing Verified** | Full 72-case isolated blind evaluation across all 9 specialists (ground-truth labels stripped, anonymized shuffled IDs, 1+9 topology): `should_trigger` **36/36** (incl. `pure_en` **9/9**), `should_not_trigger` **27/27** (zero cross-skill decoy false triggers), `edge_case` **8/9** | **71 / 72 (98.6%)** (9/9 specialists accepted) |
| **Deterministic Maintenance & CS Script Unit Tests** | `skills/academic-stitcher-skill/tests/test_deterministic.py` (3 CS audit scripts + 4 core maintenance scripts) + `validate_package.py` (`v2.9.0`) | **53 / 53 PASS** (`-B` zero cache) |
| **Route & Boundary Fixture Coverage** | `72` sibling cases across 9 specialists (8 each, including pure-English venue prompts and 1+9 cross-skill decoys) + `72` core (`v2.9.0`) fixtures covering all 8 main sections + 4 CS extension sections (`144` total) | Schema-validated fixtures; tracked separately from blind results |

> [!NOTE]
> **Single blind-test miss (disclosed transparently)**: `three-domain-module-search-dataflow-adaptation :: edge-01` (combining multiple modules before baseline reproduction) triggered the skill and immediately fired its Step 0 baseline-reproduction `🔴 CHECKPOINT` hard stop, blocking module stacking and routing to `cs-novelty-and-reproduction-gate`. While the behavioral safety gate held, the pre-routing polarity diverged from the case's `no-trigger` expectation and is strictly recorded as `FAIL` (see that skill's `test-results.md`).

## Output Contract

| Output item | Description |
|---|---|
| **Intent & Route** | Active `CS0–CS9` stage, track, selected entry, and why neighboring routes were not selected |
| **State Ledger** | 6-state evidence, run states, assumptions, gaps, pending items, and stop conditions |
| **Novelty & Repo Repro Ledger** | Atomic prior-work overlap table, README-first target, `PATCHES` comparability log, and paper-vs-repo triage |
| **Evidence & Dual-Axis Matrix** | Claims, materials, versions, A/B/C boundaries, train/deploy contracts, and separate innovation vs. workload axes |
| **Story Spine & Experiment Matrix** | Pressure-to-boundary argument spine, Claim Ladder, primary tests, controls, ablations, failure reflux, and run gates |
| **Proof, Fairness & Result-to-Claim Audit** | Proof obligations, 5-hazard leakage & comparative fairness checks, statistical significance, raw-log verification, and 4-way verdicts |
| **Track Blueprint, Citation & Anonymity Gate** | Three-track compliance checklists (Checklist/LLM disclosure/Threat Model/Threats to Validity/AE/`GB/T 7714`), 3-layer citations, and blind-review checks |
| **Kill-Argument, Rebuttal & Defense Pack** | 200-word rejection attack table, 3-gate rebuttal matrix or page-indexed Chinese thesis revision table, and talk/Q&A cards |
| **Next Checkpoint** | Next action, pass condition, deadline, and exit path |

For English manuscript work, return polished English first. If the input is Chinese notes, add concise Chinese structural notes.

## Design & Maintenance Principles

- **Evidence state beats narrative completeness**: mark `missing`/`pending` instead of guessing.
- **Every research story must be traceable**: keep unsupported transitions as `missing`/`proposed` instead of strengthening prose.
- **Every experiment must serve a claim and pass fairness gates**: state what belief the run changes, how significance is tested, and how failure refluxes.
- **Smallest executable action beats module stacking**: reproduce the baseline README-first and verify dataflow contracts first.
- **Neighboring entries have symmetric boundaries**: do not let a broad route swallow a narrow task; keep frontmatter and `INDEX.md` graph edges 100% aligned.
- **Historical attribution survives relabeling**: redrawing A/B/C does not reset contribution history.
- **Innovation, workload, and validation stay in separate ledgers**: never double-count work or present fixture counts as passed blind tests.
- **Public and internal layers stay separate with zero bytecode cache**: publish only installable, verifiable content and always run Python with `-B`.

After changing the README or a skill, check:

1. Badges, TOC ordering, 3-runtime install scripts, `<CORE_SKILL_DIR>` paths, and tiered validation numbers in both languages;
2. Markdown relative links, anchors, JSON/YAML, bidirectional Mermaid parity, and pure LF line endings;
3. Local absolute paths, credentials, `__pycache__`/`.pyc`, internal IDs, and intermediate artifacts;
4. Positive triggers, 1+9 sibling-skill decoys, pure-English venue prompts, and edge cases.

## Contributing

Contributions are welcome! Please follow this workflow:

1. Fork this repository;
2. Create a feature branch: <code>git checkout -b feature/your-feature</code>;
3. Run `validate_package.py`, core `unittest`, and `quick_validate.py` with `python3 -B`;
4. Check Markdown links, pure LF line endings, JSON/YAML, zero `__pycache__`, and sensitive paths;
5. Submit a Pull Request describing motivation, scope, and observed validation evidence.

**Contribution priority:** 🔴 trigger boundaries / evidence contracts / deterministic script fixes　🟡 new narrow entries / three-track gates　🟢 README / glossary / examples / installation

## License

No LICENSE file is currently included at the repository root. Add an explicit license and rights statement before redistributing this package in another project.

## Changelog

| Version | Date | Description |
|---|---|---|
| v4.1.0 | 2026-12-13 | Suite-wide hardening & three-track deepening (1+9): hardened all three deterministic CS scripts and standardized `python3 -B <CORE_SKILL_DIR>/scripts/*.py` with manual fallback checklists; wired bidirectional `related_skills`, four collision exclusion rules, and isomorphic `INDEX.md` Mermaid edges (restoring `CS5`); deepened AI/ML (statistical significance, 5-hazard comparative fairness, LLM-as-a-Judge/contamination, Checklists & LLM usage disclosure), Systems/Security/SE (Threat Model/adaptive attacker, Threats to Validity, ACM/USENIX AE, Micro/Macro & Coordinated Omission, HotCRP/Shepherding), and Chinese graduate thesis tracks (removed `--camera-ready` blind-review ambiguity, added blind-review redaction, `GB/T 7714-2015`, proposal/midterm blueprints, and page-indexed thesis revision tables); added non-nesting Codex/Antigravity/Claude Code install guides, raised core to `v2.9.0` (`72` core fixtures, `53/53` deterministic unit tests), and completed full 72-case isolated blind routing across all 9 specialists (`71/72 = 98.6%`, incl. `9/9 pure_en` and `27/27` zero cross-skill decoy false triggers) |
| v4.0.0 | 2026-12-07 | Complete CS Paper Lifecycle Suite (1+9): added four CS specialist skills, bundled three zero-dependency Python verification scripts, and added `references/cs-pipeline-orchestration.md` with an optional external skill interop bridge; core raised to v2.8.0 |
| v3.4.0 | 2026-12-07 | Suite-wide quality hardening: restored sections and routing/fallback tables across five specialist skills; added unified 6-state evidence vocabulary, fixed table contracts, and anti-rationalization tables; core raised to v2.7.0 with 62 fixtures and 18/18 deterministic tests |
| v3.3.1 | 2026-08-21 | Distilled the manuscript control layer: Alignment Checkpoint, terminology ledger, result placement, consistency audit, review freeze, and revision readiness; core raised to 2.6.0 with 56 fixtures |
| v3.3.0 | 2026-08-21 | Added the S0–S8 process contract, Process Status, explicit boundaries, and 52 core fixtures |
| v3.2.0 | 2026-08-21 | Added the claim-driven-experiment route, experiment matrix, decision gates, failure reflux, and 48 core fixtures |
| v3.1.0 | 2026-08-21 | Restored the public core base, added the story-architecture route, hybrid-paper story fixtures, and core maintenance validation |
| v3.0.0 | 2026-08-20 | Replaced the root with five independent academic research-planning skills and refreshed README, badges, installation, and validation docs |
| v2.x | Historical | Previous router-style academic-writing repository, superseded by the current root layout |

<p align="center">
  <a href="INDEX.md">INDEX</a> ·
  <a href="DIGEST.md">DIGEST</a> ·
  <a href="GLOSSARY.md">GLOSSARY</a> ·
  <a href="README.md">中文 README</a>
</p>
