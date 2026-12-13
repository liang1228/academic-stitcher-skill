# Language: en

Use `language=en` whenever the requested deliverable is English manuscript prose or English documentation.

## Bilingual Split (`interaction_language` vs. `output_language`)

- If the user asks in Chinese for English manuscript prose (with or without Chinese rationale), set `language=en`, note `Language split: interaction_language=zh-cn; output_language=en` under `## Route`, return the manuscript prose in English, keep explanations in the user's interaction language when practical, and still translate any Chinese grey vocabulary per `static/fragments/language/zh-cn.md`.
- Always keep exact English `##` contract headings and `## Process Status` field labels.

## Style

- Preserve scientific meaning, 6-state evidence status (keeping user-pasted prior-paper numbers `reported`), terminology, units, notation, and citation anchors.
- Prefer direct topic sentences, explicit logical relations, and calibrated claim verbs.
- Never add significance, novelty, mechanisms, examples, citations, or applications absent from the source.
- Flag ambiguous source text instead of resolving it through invention.
