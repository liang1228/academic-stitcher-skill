# Manuscript Control Reference

This is a reusable control layer for evidence-bound scientific writing. It is distilled from multi-layer writing, review, and revision architectures. It is not journal policy, a peer-review guarantee, or a substitute for field-specific reporting requirements.

## When to load

Load this reference before substantive work when the task involves:

- creating or rebuilding a full named section (`section-draft`);
- structurally rewriting, translating, or polishing a multi-round manuscript (`nature-polish`);
- deciding what belongs in the main text, a caption, Methods, source data, or SI;
- auditing reviewer concerns or preparing a revision-response matrix (`reviewer-audit`);
- placing observed experiment blocks into a paper or a full-pipeline manuscript phase.

For a short single-paragraph or sentence-level edit with no change to argument, evidence, or terminology, use only the relevant source-fidelity checks.

## 1. Alignment checkpoint before full prose

Create this compact record before drafting a full section (`section-draft`, placed in `## Section Outline`) or performing a structural rewrite (`nature-polish`, placed in `## Diagnosis`):

| Field | Required content |
| --- | --- |
| bounded argument | `In [system/problem], we show or test [advance] using [approach], supported by [evidence], with [boundary]` |
| primary reader question | The first decision the reader must answer (relevance, novelty, trust, reuse, or meaning) |
| section and paragraph map | One job per paragraph, with the lead result or transition named |
| terminology lock | Canonical names for methods, models, datasets, metrics, variables, and abbreviations |
| lead evidence | The result or source block carrying the central inference, with its 6-state evidence label |
| assumptions | Inferred framing choices, target audience, venue/track, word/page limit, or result ordering |

Decision rules (mapped explicitly to `## Process Status -> Gate:`):

1. **Proceed** (`Gate: pass`) when central claim, evidence, boundary, terminology, and section job are explicit and no high-leverage assumption remains.
2. **Confirm** (`Gate: hold (confirm: <reason>)`) when feasible but lead claim, reader, terminology, result ordering, or paragraph architecture is ambiguous. Show the compact record, ask at most three targeted questions, and place only a one-line bounded stub inside `## Draft` / `## Revised Draft`.
3. **Hold** (`Gate: hold`) when central evidence, provenance, permission, or a required boundary is missing. Return a bounded outline/stub instead of prose that sounds complete.

Do not ask about details already clear, and never emit full prose after `confirm`, `hold`, or `blocked` until the user supplies the decision or resolves the blocker.

## 2. Terminology ledger

Lock vocabulary before drafting and update deliberately during revision:

| Concept | Canonical form | Forbidden or ambiguous variants | Definition / distinction | First-use location | Status |
| --- | --- | --- | --- | --- | --- |
| method or model |  |  |  |  | proposed / locked |
| dataset or sample |  |  |  |  | proposed / locked |
| metric or statistic |  |  |  |  | proposed / locked |
| variable or physical object |  |  |  |  | proposed / locked |
| abbreviation or symbol |  |  |  |  | proposed / locked |

One name must not silently alternate between two concepts. Variants remain only when representing a recorded distinction; translation and polish passes preserve the ledger unless explicitly updated.

## 3. Result allocation and the shortest sufficient chain

Classify each result by its function in this paper, not by analysis name:

| Class | Keep or route when | Default destination |
| --- | --- | --- |
| `core_discovery` | Advances the central conclusion | Main text |
| `necessary_support` | Reader needs it to accept the core result | Main text, concise |
| `qualification` | Changes scope, direction, or interpretation | Main text when material, otherwise SI |
| `robustness` | Tests alternate seed, estimator, threshold, or specification without changing conclusion | SI with a stable pointer |
| `heterogeneity` | Variation is itself part of the central claim | Main text when central, otherwise SI |
| `provenance_detail` | Documents data, preprocessing, implementation, or traceability | Methods, source data, repository, or SI |
| `alternative_inference` | Tests the same claim through another inferential route | SI unless it changes claim acceptance |
| `edge_case` | Defines a failure boundary that changes how the claim must be read | Main text when material, otherwise SI |

Build the shortest ordered chain showing the observation, decisive comparison/mechanism, main uncertainty, and any conclusion-changing boundary. Never compress away contradictory or conclusion-changing evidence.

Placement rule: **Main text** states findings, decisive support, and meaning; **Caption** defines what the display shows and how to read it; **Methods/source data** preserves reproducibility and provenance; **SI/appendix** holds non-central diagnostics with stable pointers. Every new sentence must pass a deletion check (prefer replacement, combination, compression, or relocation before appending).

## 4. Consistency sweep after multi-round editing

This retrospective audit supplements—never replaces—the preventive terminology ledger. Inspect each finding individually; mechanical counts are warnings, not auto-corrections.

Run in order:

1. **Numbers and design reconciliation** — sample counts, factors, splits, denominators, precision, intervals, units, and table-to-text/raw-log alignment (`verify_paper_numbers.py` when applicable).
2. **Claims versus the paper's own evidence** — superlatives, causal verbs, generalization, exceptions, overlapping uncertainty, and abstract/conclusion summaries.
3. **Terminology and notation** — method names, acronyms, variables, statistics, capitalization, spelling, tense, and hyphenation.
4. **Cross-references and placement** — figures, tables, equations, captions, Methods, source data, SI, and downstream response letters (`audit_latex_citations.py`).
5. **Redundancy** — prose repeating a display or adjacent sentence without adding evidence, boundary, or interpretation.

Record `location`, `observed variants`, `likely distinction`, `evidence to inspect`, `decision`, and `verification`. Never silently merge two similar terms or declare a headline consistent without checking authoritative tables/logs.

## 5. Independent review and synthesis boundary

When running multi-lens review (`reviewer-audit`):

1. Build one **Immutable Review Packet** (supplied artifacts, verified anchors, assessment boundary, **Missing-File Inventory**, and common criteria) and record it inside `## Process Status` (`Inputs and evidence coverage`) before Lens 1.
2. Define all four independent lenses (**Methodology**, **Domain**, **Skeptical**, **Integrity**) before drafting findings. Never inject another lens's concerns or a premature synthesis into the packet.
3. Record each issue with stable local ID, severity (`blocker`/`major`/`minor`/`suggestion`), `claim_pointer`, `evidence_pointer`, why it matters, and a resolution test.
4. Freeze all four lens reports before `## Editorial Synthesis`. Preserve genuine overlap and disagreement.
5. Synthesize only after freezing. Consensus requires independently grounded support from >1 lens; consequential single-lens concerns stay visible with provenance.

When separate contexts are unavailable, label the output a **same-context multi-lens audit**, never mutually blind peer review. Never invent reviewer identities, locations, editor decisions, or quota-filling concerns.

## 6. Revision action and readiness tracker

Use one canonical 8-column **Unified Revision-Response Matrix** across `reviewer-audit`, `references/writing-suite.md`, and `CS9` (inside `## Revision Roadmap`):

| ID | Comment/question & provenance | Action | Work status | Verification evidence | Manuscript location | Commitment/coverage | Package readiness |
| --- | --- | --- | --- | --- | --- | --- | --- |

Keep the four tracking dimensions strictly separate (never collapse them into a single legacy `Response status` column):

| Dimension | Canonical allowed values |
| --- | --- |
| `Action` | `ACCEPT_TEXT`, `CLARIFY_EXISTING`, `ADD_CITATION`, `SOFTEN_CLAIM`, `ACCEPT_ANALYSIS`, `ACCEPT_EXPERIMENT`, `PARTIAL`, `DISAGREE`, `OUT_OF_SCOPE`, `AUTHOR_INPUT_NEEDED`, `BLOCKING` |
| `Work status` | `VERIFIED_DONE`, `REPORTED_DONE_UNVERIFIED`, `TODO_TEXT`, `TODO_ANALYSIS`, `TODO_EXPERIMENT`, `TODO_AUTHOR_CONFIRM`, `NOT_FEASIBLE`, `PROPOSED_DISAGREEMENT` |
| `Verification evidence` | Inspectable revised text, analysis output, figure/table, raw log/script stdout, source record, author approval, or explicit `[missing: ...]` |
| `Package readiness` | `ready_to_submit`, `draft_with_placeholders`, `needs_author_input`, `blocked` |

`VERIFIED_DONE` requires an inspectable artifact and checkable location. A drafted reply never proves a manuscript or experiment changed. Author-reported fixes without an inspectable artifact stay `REPORTED_DONE_UNVERIFIED`. `ready_to_submit` is allowed ONLY when zero blockers/placeholders remain and every claimed completion is `VERIFIED_DONE`.

## 7. Compact audit record

For a full section, Results restructure, or revision package, preserve the alignment decision & terminology lock, 6-state source/claim trace, result-allocation/deletion record, consistency verification state, revision issue IDs/enums, unresolved inputs, and next observable checkpoint. Prose remains the deliverable; the audit record is the minimum trail justifying every claim.
