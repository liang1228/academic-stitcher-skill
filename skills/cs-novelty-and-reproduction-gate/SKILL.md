---
name: cs-novelty-and-reproduction-gate
description: |
  当用户需要验证具体计科研究点是否撞车（查新 / novelty check），或已锁定具体 AI/ML、系统、网络、安全或软工开源代码仓库，需要按 README-first 协议动态复现基线、制定保守补丁边界（PATCHES）并分诊实测指标与论文报告值偏差时调用；输出原子主张撞车对照表、最小可信复现计划、补丁影响台账与论文—仓库偏差分诊表。不用于泛化选题方向评估、批量论文静态四入口拆解、模块跨域适配或自有实验跑完后的防泄漏与 Result-to-Claim 裁决。触发词：查新、撞车、novelty check、仓库复现、repo reproduction、README-first、基线跑通、PATCHES、reproducibility audit。
metadata:
  tags: [cs-research, novelty-check, repo-reproduction, baseline-gate, provenance]
  related_skills:
    - slug: direction-feasibility-foundation-map
      relation: composes-with
    - slug: purpose-driven-paper-decomposition
      relation: composes-with
    - slug: variable-granularity-abc-research-architecture
      relation: composes-with
    - slug: three-domain-module-search-dataflow-adaptation
      relation: composes-with
    - slug: cs-theory-and-experiment-audit
      relation: composes-with
    - slug: academic-stitcher-skill
      relation: composes-with
---

# 计科查新防撞车与 README-first 仓库复现闸门

## R — 问题识别（Reading）

这个 skill 解决计科论文动手前最致命的两个返工黑洞：**未查清最近撞车文献就盲目写代码**，以及**未忠实读懂仓库 README 就靠魔改代码“强行跑通基线”**。它把查新防撞车与最小可信代码复现做成两道可审计闸门，覆盖 AI/ML 顶会、Systems/网络/安全/软工顶会与中文硕博开题基线复现。

---

## I — 方法论骨架（Interpretation）

1. **查新必须拆到原子主张**：把研究想法拆成 3–5 条可验证的技术主张（问题设定、核心机制、系统/算法假设、目标约束），用多组中英文技术检索式覆盖近 2–3 年顶会与预印本；**“没搜到”只能证明检索范围有限，绝不能直接宣称“全球首创”**。
2. **撞车判定看实质机制，不看改名**：对每条主张列出最接近先验工作、重叠点、真正差异（delta）以及审稿人最可能甩出的拒稿先验文献，输出 `PROCEED` / `PROCEED_WITH_CAUTION` / `PIVOT_OR_NARROW` 条件结论。
3. **复现不是“改到不报错就行”**：以目标仓库 README、脚本和配置文件为第一复现意图，明确记录环境、权重、数据集/工作负载、commit hash 与原始命令，禁止为了跑出数字而静默篡改数据划分、指标定义或系统评测条件。
4. **最小可信目标四级递进**：按成本从小到大选择最小可信目标——① 文档化推理/单机微基准（inference / microbenchmark）→ ② 文档化评测（documented evaluation）→ ③ 短步训练或小规模系统启动（short startup / smoke）→ ④ 仅在用户明确确认算力预算后才进入全量训练或大规模集群压测。
5. **保守补丁边界（Patch Boundary）**：优先通过 CLI 参数、环境变量、路径配置与依赖版本锁定解决问题；若必须改仓库代码，须隔离在独立分支并登记补丁台账（改了什么、为何必须、是否改变科学语义、是否破坏与原论文/基线的可比性）。
6. **论文与仓库冲突显式留痕**：当论文正文与 README/代码在超参、预处理、数据划分、系统配置或版本上冲突时，并列记录两方事实，标为 `待核验`，差异解释前禁止当作公平基准。
7. 全程使用统一 6 态证据体系（`supplied` / `reported` / `reproduced` / `inferred` / `proposed` / `missing`）；未实际检索或未在本地运行命令时，严禁伪造先验论文列表或复现指标。

---

## A1 — 方法示例（Past Application）

- **AI/ML 顶会查新防撞车**：用户拟做某类推理加速缓存策略；将其拆成 4 条原子主张检索近两年 NeurIPS/ICML/ICLR/arXiv，定位 2 篇高重叠预印本，明确指出原主张 1 与 2 已撞车，建议收窄为“受限显存下的特定分布偏移场景（`PROCEED_WITH_CAUTION`）”，避免投入数周算力后被审稿人秒拒。
- **Systems / AI 基线仓库保守复现**：克隆公开仓库后发现 CUDA/内核版本不兼容；按 README 先选 documented evaluation 最小目标，仅通过依赖版本锁与环境变量启动，不改模型损失函数或系统调度逻辑；记录论文报告值（`reported`）与本地复现值（`reproduced`）的偏差并逐项核对 commit 与配置。

---

## A2 — 触发场景（Future Trigger）

### 用户会在什么情境下需要这个 skill？

1. 用户刚形成一个算法、模型或系统优化想法，动手写代码前想做严谨查新（Novelty Check），确认近 2–3 年顶会与 arXiv 是否已经做过类似工作、差异点够不够发顶会或开题。
2. 用户拿到一篇 AI/ML 或 Systems/安全/软工论文的开源代码仓库，想按 README-first 原则把基线忠实跑通，并判断需要打哪些补丁才不破坏与原论文的可比性。
3. 用户复现基线时发现本地指标或延迟与原论文报告值对不上，或代码与 README/正文存在参数、数据划分、硬件环境冲突，需要系统分诊而不是随意魔改代码凑分数。

### 语言信号（用户的话里出现这些就应激活）

- 中文：“帮我查新看看这个 idea 有没有人做过、跟最新顶会撞不撞车？” / English: "Run a novelty check against recent NeurIPS/ICLR/OSDI/arXiv work."
- 中文：“帮我按 README 把这个开源基线仓库复现跑通，先跑最小可信验证” / English: "Reproduce this research repo README-first with a minimal trustworthy target."
- 中文：“我复现出来的指标/延迟和论文对不上，能直接改代码调参凑上去吗？” / English: "My reproduced baseline does not match the paper; how do I diagnose deviations without breaking comparability?"

### 与相邻 skill 的区分

- 与 `direction-feasibility-foundation-map` 的区别（立项与基线复现边界）：方向地图在 `CS0` 评估大方向活跃度、基础缺口和资源硬门，其限时试点只判断方向去留；本 skill 在 `CS1` 面向已具象化的**具体研究点原子查新**与**指定开源代码仓库的 README-first 动态忠实复现门**。
- 与 `purpose-driven-paper-decomposition` 的区别（正文与代码冲突排他边界）：论文拆解负责**静态阅读与组件/归属取证**（批量筛论文、抽取四入口接口与静态结构冲突）；本 skill 负责锁定仓库后的**动态环境复现、保守补丁（`PATCHES`）可比性审计与实测指标/延迟偏差分诊**。
- 与 `variable-granularity-abc-research-architecture` 的区别：本 skill 先让基线 `A`/`A*` 仓库通过忠实复现门并产出 `reproduced` 锚点；可变粒度架构在此基础上重画连续论文中的继承与新增贡献边界。
- 与 `three-domain-module-search-dataflow-adaptation` 的区别（基线复现门边界）：本 skill 是**开源基线仓库动态复现的权威入口**；三域适配在基线稳定 `reproduced` 后跨域搜索并验证迁入模块 `B′/C′`（若 `A` 未复现，三域适配应回转本 skill）。
- 与 `cs-theory-and-experiment-audit` 的区别：本 skill 管立项查新与外部基线仓库复现；理论与实验审计管自有方案实现后的公式/证明核查、实验代码防泄漏/公平对比审计与 `result-to-claim` 结果裁决。
- 与 `academic-stitcher-skill` 的区别：本 skill 负责基线仓库实跑复现与查新锚点；核心基座的 `stitch-plan` Baseline Gate 负责跨论文拼接层面的规划准入，复现锚点冻结后可交接 `story-architecture` 或 `claim-driven-experiment` 展开主线叙事与全量实验矩阵。

---

## E — 可执行步骤（Execution）

当 skill 被激活后，agent 必须按以下顺序执行，严禁凭记忆编造先验论文，严禁静默修改基线核心逻辑。

### 固定输出契约与检查点

按任务类型输出对应的固定表（查新任务必填表 1，仓库复现必填表 2 与表 3，二者均涉及则三表齐全）；缺证字段显式填 `missing` 或 `待核验`，不得删列：

**表 1：核心技术主张与最接近先验工作撞车对照表（查新必填，最低 7 列）**

| 原子主张 ID 与表述 | 检索日期与检索范围（顶会/预印本/检索式） | 最接近先验工作（作者/年份/会议或 ID） | 实质重叠点 | 可验证差异（Delta） | 审稿人潜在拒稿风险 | 证据状态与查新建议（`PROCEED`/`PROCEED_WITH_CAUTION`/`PIVOT_OR_NARROW`/`missing`） |
|---|---|---|---|---|---|---|

**表 2：README-first 最小可信复现计划与保守补丁边界台账（复现必填，最低 7 列）**

| 复现项 / 补丁 ID | 最小可信目标级别（推理 / 评测 / 短训 / 全量） | 依据来源（README/脚本/commit） | 环境、数据/工作负载与权重锁定 | 改动类型与 diff/回退记录（CLI / 依赖锁 / 代码补丁 / 无改动） | 是否改变科学语义或破坏可比性 | 运行状态（`planned`/`running`/`reproduced`/`failed`/`blocked`）与可验收产物 |
|---|---|---|---|---|---|---|

**表 3：论文正文 vs 仓库实现偏差分诊表（复现必填，最低 6 列）**

| 偏差维度（数据划分 / 预处理 / 超参 / 指标 / 硬件或系统负载） | 论文报告设定（`reported`） | 仓库实际实现（`supplied`/`reproduced`） | 实测指标/性能差异 | 是否影响公平可比性 | 处置方案与下一检查点 |
|---|---|---|---|---|---|---|

- **🔴 CHECKPOINT — 查新撞车或复现失真阻断**：触发以下任一条件时，先原样输出：`🔴 CHECKPOINT — 查新或基线复现门禁已阻断：当前缺少可核查检索来源、存在高重叠先验撞车未收窄，或拟议补丁会改变模型/数据/评测语义；当前仅输出查新缺口、偏差台账与保守替代步骤，禁止宣称原创成立或把魔改结果标为忠实复现。`

### 执行流程

1. **步骤 1 — 查新防撞车（Novelty Gate）**
   - 把拟做方案拆解为 3–5 条原子技术主张，写明检索日期与至少 3 组同义/跨赛道检索词（覆盖 AI/ML 顶会、CS Systems/安全/软工顶会与 arXiv，或中文学位论文库）。
   - 若当前环境无网络检索能力，严禁凭模型记忆编造近两年论文；必须将检索结果列标为 `missing`，输出精确检索式清单并暂停原创宣称。
   - **完成标准**：填齐表 1，给出每条主张最接近先验工作、审稿人必提文献风险及条件决策；高重叠主张必须先收窄边界或转向。

2. **步骤 2 — README-first 仓库盘点与最小可信目标锁定**
   - 先通读仓库 README、入口脚本、依赖清单与配置文件，记录精确 commit hash、许可证与数据/权重权限。
   - 按“文档化推理/微基准 → 文档化评测 → 短步启动 →（需确认）全量运行”选择最小可信目标，填入表 2。
   - **STOP**：若跳过 README 直接改写评估脚本、删除困难样本或未确认预算就启动长耗时全量训练，立即暂停并回到最小目标。

3. **步骤 3 — 保守补丁审计与论文—仓库偏差分诊**
   - 仅允许先用 CLI/环境变量/依赖锁解决运行故障；确需修改源码时必须记录完整 diff 与可比性影响（`PATCHES` 台账），严禁静默修改网络结构、损失函数、数据划分、指标口径或系统工作负载。
   - 复现完成后填齐表 3，将原论文 `reported` 数值与本地 `reproduced` 数值分开列示；存在偏差时优先排查划分、预处理、随机种子与硬件配置，而非强行调参凑数。

### 跨 skill 路由、本地回退与可选外部执行桥接

精确 slug 在当前 runtime 清单可见且 `SKILL.md` 可读时才算可达；转交前展示触发条件、目标 slug、已交接证据、预期返回件与 fallback，等待用户回复 `继续转交 <slug>` 后转交。

| 触发场景 | 精确目标 slug（本套件优先 / 可选外部执行） | 不可达或用户未确认时的本地 fallback |
|---|---|---|
| 需对查新命中的核心先验论文做四入口组件与冲突拆解 | `purpose-driven-paper-decomposition` | 留在当前 skill，先把关键先验论文的差异与缺口保留在表 1 中 |
| 基线已过复现门，需在连续多篇工作中冻结 `A*` 包络与继承/新增贡献边界 | `variable-granularity-abc-research-architecture` | 留在当前 skill，仅交付已冻结的基线 commit 与复现锚点，不给跨论文新增贡献定性 |
| 基线已过复现门，需跨域寻找并适配新模块 `B′/C′` | `three-domain-module-search-dataflow-adaptation` | 留在当前 skill，仅交付已冻结的基线 commit、输入输出与复现值 |
| 基线复现后需审计自有实验代码防泄漏、理论推导或做结果裁决 | `cs-theory-and-experiment-audit` | 留在当前 skill，先记录基线评测脚本路径与待审计项 |
| 需组织科研故事主线或设计完整主张驱动实验矩阵 | `academic-stitcher-skill`（`story-architecture` / `claim-driven-experiment`） | 留在当前 skill，以表 1–3 作为上游交接件并停在复现检查点 |
| （可选外部执行）需自动调用 arXiv/Semantic Scholar API 检索或自动化跑仓 | 外部可达时可选：`arxiv` / `semantic-scholar` / `deepxiv` / `novelty-check` / `ai-research-reproduction` / `run-train` | 不依赖外部 skill；本 skill 独立产出精确检索式清单、README 复现命令序列与补丁审计表 |

---

## B — 边界（Boundary）

### 不要在以下情况使用此 skill

- 用户还在比较多个宽泛大方向、缺基础理论与资源硬门评估；先用 `direction-feasibility-foundation-map`。
- 用户仅需要按阅读目的筛选几十篇论文并拆解正文与代码组件角色，不涉及查新防撞车或仓库运行复现；使用 `purpose-driven-paper-decomposition`。
- 用户已有稳定基线并完成了自有实验，需要审计实验代码作弊/泄漏、校验数学证明或根据日志裁决主张；使用 `cs-theory-and-experiment-audit`。
- 用户需要写 LaTeX 章节、审计 `.bib` 引用或写 Rebuttal；使用 `cs-latex-citation-and-figure-ops` 或 `cs-rebuttal-and-defense-suite`。

### 常见反例与失败模式

- **只搜 1 个关键词就宣称“全网首个”**：未覆盖同义术语或相邻子领域（如 CV 与 Systems 用不同词描述同一加速思想），导致投稿被审稿人直接贴出已发表论文拒稿。
- **魔改代码换取“跑通”**：为了消除报错把数据加载器截断、改小测试集或换掉评估函数，却在论文中宣称“复现了官方基线”。
- **把 `reported` 与 `reproduced` 混排在同一张表里不标注**：不同硬件、不同预处理或不同代码 commit 下的指标直接相减，制造虚假提升。
- **无预算确认直接启动全量复现**：跳过 5 分钟推理/评测 sanity check 直接提交数天 GPU 或大规模集群作业，最后因路径或划分 bug 白烧算力。

### 常见合理化借口与硬约束（Red Flags）

| 常见合理化借口 | 事实与硬约束 |
|---|---|
| “我搜了两个词没看到一模一样的，说明肯定有强创新” | 检索词过窄不等于无人做过；必须拆解原子主张并用多组检索式核查近 2–3 年顶会与预印本，无检索能力则标 `missing`。 |
| “仓库里官方评测脚本跑起来太慢，我改写个简化版指标算出来差不多” | 私改评测口径会摧毁基线可比性；必须先跑 documented evaluation，任何改动必须登记补丁表并披露可比性影响。 |
| “复现分数比论文低了 1.5%，我调一下学习率和增强凑到一致吧” | 调参凑数掩盖了真实配置偏差；必须如实并列记录 `reported` 与 `reproduced` 数值及配置差异。 |
| “时间紧直接跑全量训练，不用先做推理和评测 smoke test” | 跳过最小可信目标极易浪费算力并掩盖环境 bug；必须按四级递进并经确认后再跑全量。 |
| “我离线凭记忆也能帮你列几篇最相关的 2025/2026 顶会论文” | 硬阻断；严禁凭记忆编造近两年论文标题、作者或会议归属，缺检索工具必须明确标 `missing`。 |

### 批判边界与常见盲点

- 查新结论高度依赖检索日期与可见文献库（arXiv 预印本、顶会录用列表、中文知网/学位论文库）；非公开企业内部系统或未上线预印本无法被公开查新完全覆盖，必须保留日期与检索范围声明。
- 部分老旧或闭源 Systems/安全论文仓库缺乏完整依赖锁或专有硬件环境（如特定内核、RDMA NIC、SGX/TEE）；遇到硬件不可得时应诚实标记 `blocked`，提出最小替代基准而非强行声称忠实复现。若后续准备提交 ACM/USENIX Artifact Evaluation，可在复现阶段即同步固化容器镜像与一键 kick-the-tires 脚本。

### 容易混淆的邻近方法论

- **方向可行性（`direction-feasibility-foundation-map`）**看“赛道资源能不能做”；**查新与仓库复现（本 skill）**看“具体方法撞不撞车、指定代码库能不能忠实跑通”。
- **四入口论文拆解（`purpose-driven-paper-decomposition`）**侧重静态阅读取证；**本 skill** 侧重检索撞车对照与动态 README-first 复现工程门禁。
- **实验审计（`cs-theory-and-experiment-audit`）**审查你自己的新方案代码与实验日志诚实度；**本 skill** 审查你继承的基线仓库复现忠实度。

---

## 相关 skills

- composes-with: `direction-feasibility-foundation-map`：方向初筛通过后，由本 skill 对具体拟做点做查新防撞车与基线仓库最小复现验证。
- composes-with: `purpose-driven-paper-decomposition`：查新定位到最接近先验论文后，可用论文拆解抽取其精确组件、接口与消融差异；静态拆解发现的待运行基线仓库则交回本 skill 复现。
- composes-with: `variable-granularity-abc-research-architecture`：本 skill 为基线 `A`/`A*` 提供忠实复现锚点与补丁记录，支撑可变粒度架构界定连续工作的继承与新增边界。
- composes-with: `three-domain-module-search-dataflow-adaptation`：本 skill 让基线 `A` 通过忠实复现门后，三域适配在此稳定锚点上开展模块迁移。
- composes-with: `cs-theory-and-experiment-audit`：基线复现与新方法实现完成后，交由理论与实验审计核查公式/代码诚实度与 `result-to-claim` 数值溯源。
- composes-with: `academic-stitcher-skill`：查新差异与复现基线冻结后，可交接给核心基座的 `stitch-plan`、`story-architecture` 与 `claim-driven-experiment` 推进主线叙事与实验矩阵。
