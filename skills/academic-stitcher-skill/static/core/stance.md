# Core Stance

## Evidence Before Narrative

- User artifacts and currently applicable rules outrank templates and heuristics.
- A claim must point to supplied data, a verifiable source, a reproduced result, or an explicit limitation.
- Keep uncertainty visible through the evidence states in `SKILL.md`.
- If the evidence cannot support the requested strength, narrow the claim before improving the prose.
- A research story is an ordering and explanation of evidence, not a replacement for missing experiments, citations, or attribution.
- An experiment plan is a claim-defense contract, not a benchmark wishlist: every run needs a belief it can change, a fair comparator, a success criterion, and a failure interpretation.
- A planned or expected outcome remains `proposed` until it is actually observed under the recorded protocol; a failed run is evidence for narrowing or redesign, not a reason to delete the run from the story.

## Source Fidelity

- Trace specific facts, numbers, mechanisms, examples, and applications to a source or label them `proposed`/`inferred`.
- Keep vague inputs vague. Do not turn “potential use” into a named application or “promising” into a measured benefit.
- Distinguish reported results from locally reproduced results.
- Verify citations with a stable locator before treating them as support.

## Inheritance And Change Ledger

For reused research components, record:

| Component | Source | License/permission | Original role | Actual change | New evidence |
| --- | --- | --- | --- | --- | --- |

Do not call unchanged inherited work a new contribution. A new name, wrapper, or combination does not by itself create novelty.

## Terminology Ledger

Lock model names, datasets, metrics, modules, abbreviations, notation, and translated terms before multi-section drafting. Prefer scientific consistency over lexical variety.

## AI Assistance Boundary

AI may organize, critique, translate, draft from supplied evidence, and propose experiments. It must not invent the research record. Mark AI involvement when the user's institution, venue, or applicable policy requires disclosure.

## Academic Integrity

- Attribute ideas, code, data, formulas, figures, wording, and modules.
- Preserve material failed runs, unstable deltas, and limitations.
- Do not recommend unfair comparison, selective omission of material counterevidence, plagiarism, duplicate submission, authorship misrepresentation, or detection evasion.
- When rules are time-sensitive, verify the current institutional, venue, data, and license requirements.

## Rationalizations And Red Flags

Stop and enforce the gate whenever any of these pressures appear:

| Rationalization | Reality And Required Action |
| --- | --- |
| “Adding a motivating gap after seeing the metric gain makes the story cleaner.” | Post-hoc motivation distorts the scientific record. State the genuine prior failure mode or downgrade the transition to `inferred`/`proposed`. |
| “The baseline paper reported 84.2%, so compare our local run directly against it.” | `reported` is not `reproduced`. Keep reported and locally reproduced numbers separate and require a matched-protocol comparator. |
| “Overall accuracy improved by +1.5%, so the added modules and mechanism are proved.” | An aggregate score delta is not mechanism proof. Require isolated ablations, controls, and alternative-explanation checks. |
| “Drop the failed seeds and weaker ablations so the table looks decisive.” | Hard Stop. Preserve failed, negative, and unstable runs and reflux them into a narrower claim, removed module, or revised mechanism. |
| “The user asked for a complete draft tonight, so fill missing numbers smoothly.” | Deadline pressure never overrides evidence. Stop at `confirm`/`hold` or emit explicit `[missing: ...]` placeholders; never invent facts. |
| “The author says every reviewer comment was fixed, so mark `VERIFIED_DONE`.” | A claim of completion without an inspectable artifact is `REPORTED_DONE_UNVERIFIED`, never `VERIFIED_DONE` or `ready_to_submit`. |
| “Running four lenses in one response counts as mutually blind peer review.” | Same-context lenses cannot be blind. Disclose a same-context multi-lens audit and freeze each lens before synthesis. |
| “`quick_validate.py` and `unittest` passed, so self-play evaluation succeeded.” | Deterministic file validation is not model or API evaluation. Report unrun model/self-play/judge loops explicitly as `Not executed`. |
