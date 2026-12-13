---
name: cs-theory-and-experiment-audit
description: |
  当用户需要推导或核查计科论文的数学公式、算法复杂度与定理证明缺口，或在实验跑完后审查评测代码防泄漏/伪造真值/超参算力对比公平性、核查统计显著性与系统基准严谨性、用原始日志确定性核对论文数字并做 Result-to-Claim 主张裁决与消融路由时调用；输出证明核查表、实验代码与公平性审计表、数值溯源裁决矩阵。不用于立项前查新、基线仓库初跑复现、接入前训练/部署数据流契约、定稿期 LaTeX/Bib/双盲排版或 Rebuttal 撰稿。触发词：公式推导、证明核查、复杂度、实验审计、防泄漏、对比公平性、统计显著性、result-to-claim、数字溯源、消融路由、experiment audit、proof check。
metadata:
  tags: [cs-research, theory-proof, experiment-audit, result-to-claim, ablation-routing]
  related_skills:
    - slug: cs-novelty-and-reproduction-gate
      relation: composes-with
    - slug: three-domain-module-search-dataflow-adaptation
      relation: composes-with
    - slug: cs-latex-citation-and-figure-ops
      relation: composes-with
    - slug: cs-rebuttal-and-defense-suite
      relation: composes-with
    - slug: innovation-workload-dual-axis
      relation: composes-with
    - slug: academic-stitcher-skill
      relation: composes-with
---

# 计科理论证明核验、实验代码防泄漏与 Result-to-Claim 裁决门

## R — 问题识别（Reading）

这个 skill 守住计科论文从“代码跑完/公式写完”到“写进论文主张”之间最容易产生幻觉与硬伤的三道防线：**理论推导与证明严谨性**、**实验代码防作弊/防泄漏诚实度**，以及**原始日志到论文主张的确定性数值溯源（Result-to-Claim）**。它绝不允许把未核对日志的数字、伪造基准或跳步证明直接放进论文。

---

## I — 方法论骨架（Interpretation）

1. **理论推导与证明义务逐条核对**：检查符号一致性、显式前提假设（如 Lipschitz/凸性/独立同分布、系统的故障模型/一致性/网络同步前提，或安全论文的威胁模型/攻击者能力/TCB 信任边界）、时间/空间/通信复杂度量级推导，以及定理与引理之间的依赖闭环；发现跳步、循环论证或边界过强时必须标为 `gap`，严禁自动编造“显然成立”。
2. **实验代码诚实度与对比公平性五类必查硬门**：在采信任何跑出的指标前，必须逐项审查评测脚本、数据加载器与配置文件是否触发五类高频失真——① **伪造 Ground Truth**（用模型输出充当绝对真值、或未校准的 LLM-as-a-Judge 代理评测）、② **分数归一化操纵**（拿自身最大值归一化虚抬指标）、③ **幽灵结果**（报告来自不存在文件或从未被调用的评测分支）、④ **数据/时间/跨项目泄漏与基准污染**（测试集信息进入训练/标准化/早停、时序/软工跨项目切分泄漏未来提交、LLM 基准预训练数据污染）、⑤ **对比公平性硬门（Comparative Fairness Gate）**（不对称超参搜索 HPO 预算、参数量/FLOPs/推理 Token 与 test-time compute 预算不匹配、骨干模型或额外合成数据不对等）。
3. **机械数值溯源先于主观解读**：对每一条引用具体数值的主张，优先使用核心包内置确定性工具 `<CORE_SKILL_DIR>/scripts/verify_paper_numbers.py`（支持字段绑定 `key`/`json_path`/`column`/`row_filter`）对照原始 `.json`/`.jsonl`/`.csv`/`.tsv`/`.log` 文件核验；任何返回 `value_not_found` 或 `path_missing` 的数字立即判定为**幻觉证据（`evidence_not_found`）**，禁止继续基于该数字润色或解释；脚本不可用时须标 `not_run` 并执行手动原始日志逐项核对清单。
4. **原始产物优先于执行者摘要**：审计时必须直接对照评测脚本源码和原始结果文件，不能只听信执行过程中的口头汇报、二手总结文档或挑出来的单次最佳 seed 日志。
5. **Result-to-Claim 显式裁决与消融路由**：根据核验后的真实数据对每条主张下达四选一裁决——`supported`（可进入消融/鲁棒性深化与写作）、`partial`（需收窄主张边界或补强对照）、`unsupported`（必须删模块/修订机制/调整方案）、`evidence_not_found`（硬阻断，立即回查原始日志）；严禁事后篡改问题动机去迎合负结果。
6. **三大赛道统计与实验严谨性必查项**：
   - **AI/ML（NeurIPS/ICML/ICLR/CVPR/ACL）**：多随机种子 `mean ± std` 或置信区间不足以替代**统计显著性检验**——小差值或小样本须核查配对检验（paired bootstrap / permutation test / Wilcoxon signed-rank / McNemar / Welch's t-test）、p 值、多数据集比较的多重校正（Bonferroni/Holm）与效应量；LLM 评测须核查 decoding/prompt 敏感度、LLM-as-a-Judge 位置/长度/自我偏好偏差及人工一致性（Cohen's κ / Spearman ρ）与裁判模型版本锁定。
   - **Systems / 网络 / 安全 / 软工（OSDI/SOSP/ASPLOS/SIGCOMM/S&P/ICSE）**：核查 **Microbenchmark 与 Macrobenchmark（真实端到端负载）相互印证及性能剖析分解**；核查预热/稳态、P50/P95/P99 尾延迟、吞吐/内存/能耗代价，警惕 **Closed-loop 负载生成器导致的 Coordinated Omission（掩盖真实排队尾延迟）**；安全论文必须核查**自适应攻击者（Adaptive Attacker）评测、误报/漏报基率谬误与安全—开销权衡**；软工实证须核查跨项目/按时间切分防泄漏、仓库抽样偏差与内部/外部/构念/结论效度威胁。
7. 全程使用统一 6 态证据体系（`supplied` / `reported` / `reproduced` / `inferred` / `proposed` / `missing`）；同上下文审查必须如实标明“同上下文代码与日志审计”，不冒充跨模型盲审。

---

## A1 — 方法示例（Past Application）

- **AI/ML 评测代码防泄漏与数值核对**：执行完多组实验准备写 Experiments；先跑 `verify_paper_numbers.py` 发现草稿中宣称的 `85.3%` 在原始 `eval.json` 中实际为 `84.71%`（存在静默向上舍入），且测试集归一化统计量误用了全量数据；立即触发硬阻断，修正预处理泄漏并重跑后才允许进入写作。
- **Systems 论文复杂度与尾延迟裁决**：新调度器平均延迟下降 18%，但审计原始基准日志发现 P99 尾延迟恶化 35% 且吞吐在高并发下坍塌；裁决主主张为 `partial`，要求补充高并发根因消融并将论文主张精确收窄至中低负载区间。

---

## A2 — 触发场景（Future Trigger）

### 用户会在什么情境下需要这个 skill？

1. 用户为 AI/ML 理论或算法/系统论文编写了公式推导、复杂度分析或定理证明，需要逐行排查符号冲突、隐藏假设、跳步漏洞与边界过强问题。
2. 用户的实验代码已经跑完、产出了日志/JSON/CSV 结果，想在动笔写论文前做一次严格的实验诚实度审计（查数据泄漏、伪造真值、指标口径与评测公平性）。
3. 用户手上有完整或部分实验数据，想客观裁决每条预定主张究竟属于支持、部分支持还是不支持，并决定下一步该补哪些关键消融、还是收窄主张/止损回炉。

### 语言信号（用户的话里出现这些就应激活）

- 中文：“帮我检查这段公式推导、时间复杂度和定理证明有没有漏洞或隐藏假设” / English: "Verify this formula derivation, complexity bound, and mathematical proof for gaps."
- 中文：“实验跑完了，先帮我审计评测代码有没有数据泄漏或指标问题，再核对日志数字” / English: "Audit experiment code integrity and verify reported numbers against raw logs."
- 中文：“根据这批实验结果做 result-to-claim 裁决，告诉我哪些主张成立、下一步补什么消融” / English: "Run a result-to-claim gate on these experiment logs and route the ablation plan."

### 与相邻 skill 的区分

- 与 `cs-novelty-and-reproduction-gate` 的区别：前者管立项前查新与外部开源基线的 README-first 复现；本 skill 管**自有方法实现后的理论证明核验、实验代码防泄漏/公平对比与结果到主张裁决**。
- 与 `three-domain-module-search-dataflow-adaptation` 的区别（信息泄漏审查排他边界）：三域适配负责**模块接入前的训练/部署数据流契约与推理缺失输入拦截**；本 skill 负责**实验实现并跑完后的评测脚本代码审计（测试集统计量泄漏、时序/跨项目泄漏、伪造真值、不对称 HPO）与原始日志数值核对**。
- 与 `cs-latex-citation-and-figure-ops` 的区别（数值溯源排他边界）：本 skill 在**写正文前（`CS6`）**负责深度证明核验、代码/公平性审计与 `Result-to-Claim` 原始日志裁决；`cs-latex-citation-and-figure-ops` 在**定稿提交前（`CS8`）**仅对已冻结稿件运行 LaTeX/Bib/双盲与终稿数字防漂移复核，一旦发现正文数字偏离日志即回流本 skill 重裁。
- 与 `cs-rebuttal-and-defense-suite` 的区别：外审 Rebuttal 期间补跑的任何新实验或新定理推导，必须先经本 skill 过原始日志溯源与证明核验，再作为 `user_confirmed_result` / `user_confirmed_derivation` 交回 Rebuttal 套件撰稿。
- 与 `innovation-workload-dual-axis` 的区别：本 skill 核查单篇/单组实验的理论与实证真伪；双轴架构站在小论文/学位大论文整体交付视角分离创新轴与工作量轴。
- 与 `academic-stitcher-skill` 的区别：本 skill 专注深度代码/证明/日志裁决；当需先设计完整实验矩阵（`claim-driven-experiment`）、按裁决结果回流重构故事（`story-architecture`）或起草章节（`section-draft`）时，与核心基座协同。

---

## E — 可执行步骤（Execution）

当 skill 被激活后，agent 必须优先执行机械/代码核验，严禁跳过原始文件直接采信二手摘要。

### 固定输出契约与检查点

按涉及范围输出对应固定表（理论/公式必填表 1，实验/结果必填表 2 与表 3，全审则三表齐全）；缺证字段显式填 `missing`，不得删列：

**表 1：公式、复杂度与证明义务核查表（理论任务必填，最低 7 列）**

| 编号（公式 / 定理 / 引理 / 复杂度） | 依赖假设与边界条件 | 符号与量纲一致性核查 | 推理链检查（完整 / 跳步 / 循环 / 边界过强） | 反例或失效区间 | 证据状态（`supplied`/`reported`/`reproduced`/`inferred`/`proposed`/`missing`） | 最小修正或收窄建议 |
|---|---|---|---|---|---|---|

**表 2：实验代码、对比公平性与评测严谨性审计表（实验任务必填，最低 6 列）**

| 审计维度 | 检查文件与精确位置 | 核查内容（伪造 GT/LLM-as-a-Judge 偏差 / 归一化操纵 / 幽灵结果 / 数据与污染泄漏 / HPO 与算力参数公平性 / Micro-Macro 基准与 Coordinated Omission / 自适应攻击与软工效度） | 审计结论（`pass` / `warning` / `blocker` / `missing`） | 实证依据（代码行或日志路径） | 必须执行的修复动作 |
|---|---|---|---|---|---|

**表 3：Result-to-Claim 数值溯源与下一步路由矩阵（实验任务必填，最低 7 列）**

| 主张 ID 与表述 | 宣称数值 / 现象 | 原始结果文件路径与机械核验状态（`verified`/`value_not_found`/`path_missing`/`not_run`） | 统计显著性与代价（多 seed 均值±方差、显著性检验 p 值/校正、效应量、P99/FLOPs/Token 成本） | 主张裁决（`supported`/`partial`/`unsupported`/`evidence_not_found`） | 证据状态 | 下一步路由动作（进消融 / 补对照 / 收窄主张 / 删模块回炉） |
|---|---|---|---|---|---|---|

- **🔴 CHECKPOINT — 证据失真、对比不公平或证明漏洞阻断**：当发现任一 `blocker`（伪造 GT、分数归一化操纵、数据/基准污染泄漏、严重不对称 HPO 或参数/算力预算对比不公、Closed-loop 掩盖尾延迟、无自适应攻击评测）、任一 `value_not_found`/`path_missing` 幻觉数字、或核心定理存在未闭合证明漏洞时，先原样输出：`🔴 CHECKPOINT — 理论或实验主张放行已阻断：检测到代码诚实度或对比公平性阻断项、原始日志数值溯源失败或核心证明缺口；当前禁止将该主张或数字写入论文正文，须先完成下方修复并重新核验。`

### 执行流程

1. **步骤 1 — 收集一手产物（拒绝二手摘要）**
   - 直接定位一手文件：LaTeX 公式/证明段、评测脚本（`*eval*.py` / `*metric*.py` / `*bench*`）、超参/负载配置文件与原始结果日志（`.json` / `.jsonl` / `.csv` / `.tsv` / `.log`）；严禁仅凭总结性笔记给“通过”结论。

2. **步骤 2 — 运行理论核验与代码/公平性/赛道严谨性审计**
   - 理论部分逐条核查前提假设（含安全威胁模型/TCB、系统故障模型）、符号一致性、复杂度推导与证明跳步，填齐表 1。
   - 代码与协议部分逐项排查五类硬门（伪造 GT 与 LLM-as-a-Judge 偏差、归一化操纵、幽灵文件/分支、数据/时间/跨项目泄漏与基准污染、HPO/参数量/FLOPs/推理 Token 预算与额外数据对比公平性），并按赛道核查统计显著性检验、Micro/Macro 基准分解、Coordinated Omission 尾延迟陷阱或自适应攻击者评测，填齐表 2。

3. **步骤 3 — 执行确定性数值溯源与 Result-to-Claim 分流路由**
   - **脚本路径解析（需同装 `academic-stitcher-skill` + Python 3.8+ 标准库）**：先按当前运行时解析 `<CORE_SKILL_DIR>`——Codex 为 `~/.codex/skills/academic-stitcher-skill`（Windows：`%USERPROFILE%\.codex\skills\academic-stitcher-skill`）、Antigravity/Agents 为 `~/.agents/skills/academic-stitcher-skill`、Claude Code 为 `~/.claude/skills/academic-stitcher-skill`、仓库检出目录为 `./skills/academic-stitcher-skill`。
   - 当存在原始结果文件且 `<CORE_SKILL_DIR>/scripts/verify_paper_numbers.py` 可达时，优先按带字段绑定的 schema `[{"id": "c1", "value": "84.71%", "source": "results/eval.json", "key": "test_acc", "tolerance": 1e-4}]`（可选 `json_path` / `column` / `row_filter`）构造 `claims.json` 并运行：
     `python3 -B <CORE_SKILL_DIR>/scripts/verify_paper_numbers.py --root <project_root> --claims <claims.json> --json`
   - **无脚本降级手动核验清单**：若单装本 skill 未同装 `academic-stitcher-skill` 或本地无 Python 环境，表 3 机械核验列必须诚实标 `not_run`（绝不伪称 `verified`），并执行手动降级核验：① 逐条记录原始文件路径、行号或 JSON key/CSV 列名；② 人工核对正负号、百分比/小数单位、有效数字与舍入方向；③ 核对跨表同一指标一致且未混用多 epoch 最优值；④ 标注需在具备核心脚本环境后补跑机械校验。
   - 将脚本结果（或手动降级结果）填入表 3，对每条主张给出 `supported` / `partial` / `unsupported` / `evidence_not_found` 裁决，并输出明确的消融规划、主张收窄或失败回炉动作。
   - **STOP**：绝不用“四舍五入差不多”“单次最好 seed 很漂亮”或“仅看均值不看显著性与 P99”放行失真数字；负结果与恶化代价必须保留可见。

### 跨 skill 路由、本地回退与可选外部执行桥接

精确 slug 在当前 runtime 清单可见且 `SKILL.md` 可读时才算可达；转交前展示触发条件、目标 slug、已交接证据、预期返回件与 fallback，等待用户回复 `继续转交 <slug>` 后转交。

| 触发场景 | 精确目标 slug（本套件优先 / 可选外部执行） | 不可达或用户未确认时的本地 fallback |
|---|---|---|
| 裁决暴露基线复现偏差或需要重新忠实复现开源基线 | `cs-novelty-and-reproduction-gate` | 留在当前 skill，先把基线偏差标为 `blocker/待核验`，暂停新方案增益宣称 |
| 审计暴露模块接入数据流与训练/部署契约不匹配（如推理期依赖部署缺失标签） | `three-domain-module-search-dataflow-adaptation` | 留在当前 skill，把数据流泄漏标为 `blocker` 并阻断对应主张放行 |
| 主张裁决通过（`supported`），进入顶会结构写作、LaTeX/Bib 审计与图表制作 | `cs-latex-citation-and-figure-ops` | 留在当前 skill，仅交付已验证的表 3 数值清单与可宣称主张边界 |
| 审稿 Rebuttal 新增补充实验/推导已过本轮审计，需回写进回复矩阵 | `cs-rebuttal-and-defense-suite` | 留在当前 skill，交付已核验的 `user_confirmed_result` / `user_confirmed_derivation` 清单 |
| 已核实有效主张与负结果需入账大论文创新轴与工作量轴 | `innovation-workload-dual-axis` | 留在当前 skill，仅标注各主张的验证状态与负结果清单，不给大论文量化结论 |
| 需要基于裁决结果规划后续消融实验矩阵或回流重构故事主线 | `academic-stitcher-skill`（`claim-driven-experiment` / `story-architecture`） | 留在当前 skill，在表 3 末尾给出最小消融与主张收窄清单 |
| （可选外部执行）需远程 GPU 排队重跑实验、监控 WandB 或独立跨模型深度证明/代码复核 | 外部可达时可选：`formula-derivation` / `proof-writer` / `proof-checker` / `experiment-audit` / `result-to-claim` / `ablation-planner` / `run-experiment` / `experiment-queue` / `training-check` | 不依赖外部 skill；本 skill 结合 `<CORE_SKILL_DIR>/scripts/verify_paper_numbers.py`（或上述手动降级清单）独立完成全量审计与裁决 |

---

## B — 边界（Boundary）

### 不要在以下情况使用此 skill

- 用户尚未动手实现方案、只是想查新或先按 README 跑通外部开源基线仓库；使用 `cs-novelty-and-reproduction-gate`。
- 用户已冻结全部核验后数据，核心诉求是按 NeurIPS/OSDI/大论文模板排篇、审 `.bib` 引用或做双盲匿名检查；使用 `cs-latex-citation-and-figure-ops`。
- 用户核心诉求是准备 OpenReview/ICML Rebuttal、Kill-Argument 拒稿演练或答辩 PPT；使用 `cs-rebuttal-and-defense-suite`。
- 用户要求“帮忙把不显著的结果修成显著”“挑最好的那组 seed 写进论文”或“直接补出缺失定理的看似合理的证明”；触发硬拒绝。

### 常见反例与失败模式

- **确认偏误导致的静默改数**：把原始日志的 `84.7%` 写成 `85.3%`、把相对提升 `12.8%` 估成“约 15%”，或把不同配置下的历史最好结果拼进同一张主表。
- **隐蔽数据泄漏与基准污染**：标准化均值/方差、超参早停或特征选择触碰测试集；在时序/图/软工仓库数据中误用随机划分导致未来信息或跨项目泄漏；LLM 基准未排查预训练数据污染。
- **伪造真值、LLM-as-a-Judge 偏差与自归一化**：用另一个大模型输出当绝对真值却不披露代理评测边界、未做位置/长度/自我偏好去偏与人工一致性检验（κ/ρ），或拿自身最大值做归一化掩盖绝对性能偏低。
- **不对称超参/算力对比与忽略显著性**：对自己方法做 50 轮 HPO 或成倍增加参数/FLOPs/推理 Token 预算，却与默认参数单次推理基线直接对比；或指标差值完全落在方差误差棒内仍宣称显著提升。
- **Systems / Security 评测报喜不报忧**：只展示合成微基准或小规模平均吞吐而缺端到端宏基准剖析；用 Closed-loop 压测掩盖高并发下的排队尾延迟（Coordinated Omission）；安全防御只测静态弱攻击而跳过自适应攻击者（Adaptive Attacker）。
- **证明与正文宣称脱节**：定理证明依赖强凸/无界通信/半诚实攻击者等苛刻假设，正文标题和摘要却宣称“适用于任意一般非线性深度网络/任意广域网/恶意攻击者”。

### 常见合理化借口与硬约束（Red Flags）

| 常见合理化借口 | 事实与硬约束 |
|---|---|
| “摘要里写的 85% 是四舍五入，不用再跑脚本对原始 JSON 了” | 四舍五入误差与跨配置错贴是顶会高频撤稿/拒稿隐患；必须以原始日志机械核验（或逐行手动核对并标 `not_run`）为准。 |
| “3 个 seed 里 seed 42 最高，论文里先放最好那次的结果；均值高了 0.3% 也不用做显著性检验” | 挑选最优 seed 属选择性报告；必须报告均值±标准差/置信区间并附配对显著性检验与多重比较校正，保留全部不稳定或失败运行。 |
| “基线我就用论文默认超参跑了一遍，自己方法多调了 30 组超参/多花了 4 倍推理 Token，很正常吧” | 不对称调参或算力/Token 预算构成对比公平性硬阻断；必须补齐同等预算/参数量对照或在主张中显式限定代价。 |
| “证明中间这一步直觉上肯定对，写一句 obviously 就好” | 跳过关键不等式或假设检查会直接被理论审稿人击穿；未闭合步骤必须标为 `gap` 并补证或收窄定理范围。 |
| “我给你写了详细的 EXPERIMENT_LOG.md 总结，照着总结审计就行” | 执行者自写摘要存在确认偏误；必须直读原始评测代码与原始日志，缺一手文件只能标 `missing`。 |
| “系统平均延迟降了 20%，Closed-loop 测出来的 P99 也挺好，高并发和自适应攻击先不测了” | Closed-loop 压测易产生 Coordinated Omission 掩盖真实排队尾延迟；安全防御缺自适应攻击评测属顶会常见致命硬伤，必须补测或严格限定主张边界。 |

### 批判边界与常见盲点

- 本 skill 的确定性脚本能 100% 捕获“数字不存在于原始日志/路径缺失”等机械幻觉，但无法替代对实验科学合理性、数据集代表性与复杂数学构造的领域专家审查。
- 当环境不支持独立多上下文/跨模型复核时，必须如实标注为“同上下文代码与日志审计”，绝不宣称已完成独立第三方复核。

### 容易混淆的邻近方法论

- **实验设计（`academic-stitcher-skill` `claim-driven-experiment`）**解决“实验还没跑，该怎么设计矩阵与运行门”；**本 skill** 解决“公式写完/实验跑完后，怎么查错、防泄漏并裁决哪些主张真成立”。
- **数值与证明审计（本 skill）**看科学内容本身是否真实闭合；**LaTeX/引用/双盲运维（`cs-latex-citation-and-figure-ops`）**看稿件工程表达、引文与投稿合规。

---

## 相关 skills

- composes-with: `cs-novelty-and-reproduction-gate`：上游基线通过忠实复现门后，本 skill 对新方案的理论推导、实验代码与日志结果执行诚实度与 `result-to-claim` 裁决。
- composes-with: `three-domain-module-search-dataflow-adaptation`：三域适配负责模块接入前的数据流与训练/部署契约审查；本 skill 承接模块实现并跑完实验后的代码防泄漏与日志数值裁决。
- composes-with: `cs-latex-citation-and-figure-ops`：本 skill 冻结经机械溯源核验的真实数值与主张清单后，交由 LaTeX/引用/图表 skill 落成定稿稿件；定稿前复核发现漂移时回流本 skill。
- composes-with: `cs-rebuttal-and-defense-suite`：外审 Rebuttal 阶段新增补充实验或新定理推导必须先过本 skill 核验，再作为已确认证据写入回复矩阵。
- composes-with: `innovation-workload-dual-axis`：本 skill 核实过的有效主张、消融与负结果分析可直接入账创新轴与工作量轴。
- composes-with: `academic-stitcher-skill`：当裁决为 `partial`/`unsupported` 时回流 `story-architecture` 或 `claim-driven-experiment` 收窄主张或重设计消融。
