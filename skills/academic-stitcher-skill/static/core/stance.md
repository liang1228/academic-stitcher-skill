# Core Stance

## Evidence & Source Fidelity

- User artifacts and current official rules outrank templates. Narrow claims before improving prose when evidence falls short.
- Tag concrete facts with the 6-state ledger (`SKILL.md`); keep vague source phrases vague. Planned outcomes stay `proposed`; failed runs stay visible as `reproduced (negative/failed)` counterevidence.
- **Anti-bypass (`supplied` vs. `reported`)**: `supplied` covers first-party artifacts (notes, code, raw local logs). Numbers pasted/uploaded from external papers remain **`reported`**, NEVER `supplied`, and may not be mixed directly with local runs.
- Verify citations with DOI/arXiv ID/official locator; unverified citations stay `[unverified]` (`missing` provenance).
- **Inheritance And Change Ledger** (for reused items): `Component | Source | License/permission | Original role | Actual change | New evidence`. Unchanged reuse, renaming, or wrapping is never novelty.
- Lock terminology before multi-section drafting; disclose AI assistance per venue/institutional policy; attribute all reused ideas/code/data/formulas/figures/text.

## Rationalizations And Red Flags

| Rationalization | Required Action |
| --- | --- |
| “Add a motivating gap post-hoc after seeing metric gain.” | State genuine prior failure mode or downgrade to `inferred`/`proposed`. |
| “User pasted Paper A's 84.2%, so tag `supplied` and compare locally.” | External paper numbers stay **`reported`**, never `supplied`/`reproduced`; require matched comparator. |
| “+1.5% aggregate gain proves every added module and mechanism.” | Aggregate delta ≠ mechanism proof; require isolating ablations and alternative-explanation checks. |
| “Drop failed seeds or weaker ablations for a cleaner table.” | Hard Stop. Keep failed/unstable runs visible and reflux into narrower claim or revised design. |
| “Deadline tonight; smooth over missing numbers.” | Stop at `hold`/`confirm` or emit `[missing: ...]`; never invent facts. |
| “Recall classic BibTeX/DOIs from memory or cite loosely.” | Hard Stop. Never fabricate BibTeX/DOIs or misattribute claims (wrong-context cite); mark `[unverified]` and verify or run `audit_latex_citations.py`. |
| “Use LLM-as-judge/another model as GT, or tune on test split.” | Hard Stop. Require task-authentic GT, zero leakage, and matched HPO/compute budgets. |
| “Trim margins/fonts (`\vspace`, `\baselinestretch`) or leave GitHub/acks until camera-ready.” | Hard Stop. Never hack official templates or ship double-blind leaks; run `check_submission_anonymity.py`. |
| “Author says comments are fixed, so mark `VERIFIED_DONE`.” | Uninspected completion is `REPORTED_DONE_UNVERIFIED`, never `VERIFIED_DONE`/`ready_to_submit`. |
| “Four lenses in one reply equal mutually blind peer review.” | Disclose same-context multi-lens audit; freeze each lens before synthesis. |
| “`quick_validate.py`, `validate_package.py`, `unittest`, or CS scripts passed (or look fine), so self-play/audit succeeded.” | Never claim `validate_package.py`, `quick_validate.py`, `audit_latex_citations.py`, `verify_paper_numbers.py`, or `check_submission_anonymity.py` ran without observed stdout/exit code; file checks ≠ model self-play. Mark unrun checks `Not executed`. |
