# Validation result: academic-stitcher-skill

- Package version: **2.9.0** (v4.1.0 CS Paper Suite)
- Historical baseline (v2.8.0 / v4.0.0): `quick_validate.py` **PASS**, `validate_package.py` **PASS** (`manifest_paths=33`), `unittest` **23/23 PASS**, Ctx2Skill targeted replay (v2.1.10) **15/15 rubrics PASS**
- Current v2.9.0 deterministic verification: `quick_validate.py` **PASS**, `validate_package.py` **PASS** (`version=2.9.0`, `manifest_paths=33`, out-of-CWD default root verified), `tests/test_deterministic.py` **53/53 PASS** (covering all 3 rewritten CS audit scripts and 4 hardened maintenance scripts), and `scripts/validate_release_suite.py` **PASS (0 issues)** with zero `__pycache__`/`.pyc`
- Sibling 9-specialist isolated blind routing (v4.1.0, reported separately in each sibling's `test-results.md`): **71/72 (98.6%)** (`should_trigger` 36/36 including `pure_en` 9/9, `should_not_trigger` 27/27, `edge_case` 8/9; single transparent polarity failure: `three-domain-module-search-dataflow-adaptation :: edge-01`)
- Route/boundary fixtures: **72** total (exact breakdown, zero double-counting):
  - `R01–R19` (19): core route, paper-type, sibling-lure, and boundary fixtures
  - `N01–N03` (3): negative non-academic controls
  - `H01–H12` (12): holdout, boundary, and negative fixtures
  - `S01–S07` (7): `story-architecture` route, sibling-lure, boundary, and negative fixtures
  - `E01–E07` (7): `claim-driven-experiment` route, sibling-lure, boundary, and negative fixtures
  - `P01–P04` (4): S0–S8 gated-process fixtures
  - `P05–P08` (4): manuscript-control fixtures (`alignment checkpoint`, `consistency sweep`, `immutable packet`, `VERIFIED_DONE` gate)
  - `Q01–Q06` (6): cross-route & contract hardening fixtures (v2.9.0 replaced duplicate `Q02` with `nature-polish` `Alignment Checkpoint` / `reported`-bypass boundary and added structured assertion fields across all `Q` cases)
  - `C01–C10` (10): CS lifecycle, missing main sections (`title`, `related-work`), CS extended sections (`design`, `results`, `evaluation`, `limitations` with `+` multi-section notation), Track B Systems, and 4 CS specialist handoff fixtures
- Live Ctx2Skill API self-play & full 72-case core blind routing batch: **not executed for v2.9.0**; deterministic structural/unit tests (53/53), historical targeted replay (15/15), and fixture coverage (72) are reported strictly separately and never merged into live model blind-test pass rates.

The core validation evidence remains separate from the nine sibling skill route results. Do not combine fixture counts or deterministic package checks with live model blind evaluation or claim an executed experiment from either one.
