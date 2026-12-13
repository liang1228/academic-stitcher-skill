# Manuscript Writing And Review Suite

## Contents

1. Source trace
2. Story spine
3. Section jobs
4. Evidence-dependent writing order
5. Paragraph construction
6. Structural polishing
7. Multi-lens review
8. Revision-response matrix
9. Whole-document consistency

## 1. Source Trace

Build before adding concrete details:

| Source/artifact | Exact support | Planned sentence/claim | Evidence state | Boundary |
| --- | --- | --- | --- | --- |

Allowed states: `supplied`, `reported`, `reproduced`, `inferred`, `proposed`, `missing` (keep user-pasted prior-paper metrics `reported`, never `supplied`).

## 2. Story Spine

Before drafting sections, write one bounded argument following the canonical 10-link spine (matching `static/fragments/route/story-architecture.md` and expanding `SKILL.md`'s 6-link core chain):

`situation/pressure -> inherited baseline -> concrete failure mode -> unresolved gap -> design principle -> delta/module -> mechanism -> measurable prediction -> evidence -> boundary`

For a hybrid paper, keep a second ledger:

| Story link | Component/paper | Actual support | State | What would falsify or narrow it? |
| --- | --- | --- | --- | --- |

Never fill a missing transition with stronger prose. If a module lacks a failure mode, mechanism, or independent evidence, exclude it from the central claim or label it a `proposed` exploratory branch. Once accepted, hand off to `claim-driven-experiment` before drafting result prose.

## 3. Section Jobs

| Section | Primary job | Common failure |
| --- | --- | --- |
| Title | signal object, move/finding, and scope | unsupported novelty or hidden object |
| Abstract | compress gap, approach, material evidence, boundary | proposal written as completed result |
| Introduction | justify the study from sourced gap | problem invented after module selection |
| Related Work | establish lineage, close overlap, unresolved gap | favorable paper list or paper-order dump |
| Method / Design | expose inheritance, change, interface, trade-offs, procedure | inherited work presented as new |
| Experiments / Results / Evaluation | test claims fairly and transparently | weak baselines, hidden cost, non-comparable metrics |
| Discussion | interpret, compare explanations, bound claims | causal overreach or buried negative evidence |
| Conclusion / Limitations | state supported finding, failure conditions, and limits | new claim or expanded scope |

## 4. Evidence-Dependent Writing Order

Choose order by evidence state:

- **Completed study**: freeze method/protocol and verified results first; then write interpretation, introduction, abstract, and conclusion.
- **Proposal**: write problem, constraints, planned method, and evidence plan in future tense; never manufacture a results section.
- **Revision**: update evidence and claim maps before polishing affected prose.
- **Translation/polish**: source trace and terminology ledger precede rewriting.

## 5. Paragraph Construction

Each paragraph carries one job:

`topic claim -> support -> interpretation/connection -> boundary or transition`

Keep each concrete statement's evidence state explicit; split paragraphs mixing unrelated jobs.

## 6. Structural Polishing

Run passes in order: (1) section job and `S5` Alignment Checkpoint, (2) paragraph roles and transitions, (3) claim strength vs. evidence, (4) terminology, notation, units, and citation anchors, (5) sentence clarity, concision, and grammar.

| Change | Level | Reason | Scientific meaning preserved? | Needs author check? |
| --- | --- | --- | --- | --- |

## 7. Multi-Lens Review

Build one Immutable Review Packet + Missing-File Inventory inside `## Process Status` before Lens 1. Run the four independent lenses separately and freeze all four reports before `## Editorial Synthesis`:

- **Methodology**: design, controls, metrics, statistics, ablations, reproducibility, cost, leakage/GT integrity;
- **Domain**: relevance, terminology, comparators, close prior work, venue/track fit;
- **Skeptical**: alternative explanations, overclaims, failure cases, Kill-Argument pressure;
- **Integrity**: provenance, citations, reuse, data, authorship, material negative evidence, template/anonymity compliance;
- **Editorial Synthesis** (post-freeze only): priority and minimal correction path.

Severity levels: **blocker** (invalidates central claim, comparison, provenance, or submission gate), **major** (materially weakens interpretation/reproducibility), **minor** (clarity/local completeness), **suggestion** (optional improvement).

## 8. Revision-Response Matrix

Use the canonical 8-column Unified Revision-Response Matrix aligned with `static/fragments/route/reviewer-audit.md`, `references/manuscript-control.md` §6, and `CS9` (never merge dimensions into a legacy `Response status` column):

| ID | Comment/question & provenance | Action | Work status | Verification evidence | Manuscript location | Commitment/coverage | Package readiness |
| --- | --- | --- | --- | --- | --- | --- | --- |

- Use exact `Action`, `Work status`, and `Package readiness` enums from `references/manuscript-control.md` §6 (`VERIFIED_DONE` requires an inspectable artifact; uninspected completion stays `REPORTED_DONE_UNVERIFIED`).
- Copy comments accurately; state changes and locations only after they exist.
- Push back professionally with data, literature, official rules, or scoped alternatives when warranted; never add irrelevant citations or conceal unavailable code/data.

## 9. Whole-Document Consistency

Before delivery, reconcile: title/abstract/introduction/conclusion scope; terminology, notation, datasets, metrics, and sample counts; method implementation vs. diagrams/formulas; experiment tables vs. prose/SI/raw logs (`verify_paper_numbers.py`); `reported` vs. `reproduced` numbers; contribution statements vs. provenance ledger; limitations and material negative results; citations/cross-refs (`audit_latex_citations.py`); and venue/anonymity disclosures (`check_submission_anonymity.py`).
