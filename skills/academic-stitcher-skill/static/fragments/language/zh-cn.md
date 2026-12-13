# Language: zh-cn

Use Simplified Chinese for explanation and deliverables unless the requested manuscript prose is English. Keep exact **English** `##` contract headings and `## Process Status` field labels (`Stage:`, `Authorized checkpoint:`, `Gate:`, etc.) per `static/core/output-format.md`. Keep established English technical identifiers when translating them reduces precision.

## Bilingual Split (`interaction_language` vs. `output_language`)

- When the user writes in Chinese and requests Chinese deliverables, set `language=zh-cn`.
- When the user writes in Chinese and requests **English manuscript prose** (with optional Chinese explanation), set `language=en` and record `Language split: interaction_language=zh-cn; output_language=en` under `## Route`; apply the Grey Vocabulary table below whenever Chinese grey terms appear in the prompt.

## Style

- Prefer short, explicit sentences and stable terminology.
- Separate concrete evidence with the 6-state taxonomy (`supplied`, `reported`, `reproduced`, `inferred`, `proposed`, `missing`); never collapse `reported` and locally `reproduced` numbers into a single “fact” bucket, and keep user-pasted prior-paper metrics `reported`.
- Preserve units, symbols, metric direction, and citation anchors.
- Avoid empty intensifiers such as “显著领先”“全面解决”“国际首创” without evidence.
- Do not force literal translations of English discourse markers; preserve rhetorical function.

## Grey Vocabulary Translation

| User phrase | Safe operational translation |
| --- | --- |
| 学术裁缝 / 缝论文 / A+B | attributable component reuse plus a meaningful change, mechanism, and fair experiment |
| 编故事 / 论文故事 / 包装 | evidence-faithful problem–method–result narrative without altering facts |
| 水论文 / 保毕业 | minimum viable, defensible research product under current formal rules |
| 造航母 | resource-infeasible scope beyond available time, data, compute, or expertise |
| 只答不辩 / 舔狗式回复 | listen and record first, then verify and respond with evidence (never blind agreement) |
| 降重 / 洗稿 | refuse concealment or similarity evasion; clarify concepts and rewrite only after attribution |

Keep the user's vocabulary as a diagnostic label when useful, never carrying misconduct or evasion into operational advice.
