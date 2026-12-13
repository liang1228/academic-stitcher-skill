# Section: experiments

Covers `experiments` and extended aliases `results` and `evaluation` (`manifest.yaml` `axes.section.values.{results,evaluation}`). For Results block classification and main-text vs. SI placement, load `references/manuscript-control.md`; for CS Track A/B evaluation gates (multi-seed significance, P99 tail latency, scalability, Artifact Evaluation), load `references/cs-pipeline-orchestration.md`.

## Job

Test each major claim under a fair, transparent, and reproducible protocol, allocating main findings, controls, and boundary evidence clearly.

## Evidence Ladder

1. Dataset/corpus/workload/hardware, split, metric, and protocol.
2. Comparator inclusion rule, implementation source, and HPO/compute budget parity.
3. Main result under matched conditions.
4. Ablation or component attribution.
5. Robustness, sensitivity, uncertainty/significance, or alternative explanations.
6. Runtime, compute, latency/P99, memory, annotation, or other relevant cost.
7. Qualitative and failure cases with selection method disclosed.

## Comparison Ledger

| Method | Result state | Data/protocol | Tuning budget | Source/version | Comparable? |
| --- | --- | --- | --- | --- | --- |

## Checks

- Separate `reported` (including user-pasted prior-paper numbers) from locally `reproduced` numbers.
- Include strong, relevant comparators; never choose only weak baselines or use fake ground truth/test leakage.
- Use compatible preprocessing, metrics, and tuning effort, or disclose differences.
- If an ablation contradicts a component claim, revise/remove the claim rather than hiding the result.
- Do not call hand-picked cases random; report material negative results and resource trade-offs.
- Do not infer mechanism from a single aggregate improvement.
