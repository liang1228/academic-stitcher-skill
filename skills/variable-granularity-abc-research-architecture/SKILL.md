---
name: variable-granularity-abc-research-architecture
description: |
  当用户要把一篇或连续多篇论文拆成 A/B/C、选择可变粒度基线 A*、区分继承工作与本轮新增 contribution、处理 nested reuse，或在缺代码/消融时追问图中 B/C 能否宣称创新时调用；输出当前粒度包络、来源—继承—改动—证据台账与条件性贡献边界。不用于只做单篇论文四入口阅读、纯模块跨域搜索或替代正式实验闭环。触发词：A/B/C、baseline、contribution boundary、nested reuse、可变粒度、继承与新增。
metadata:
  tags: [research-architecture, abc, baseline-granularity, contribution-boundary, provenance]
  related_skills:
    - slug: purpose-driven-paper-decomposition
      relation: depends-on
    - slug: cs-novelty-and-reproduction-gate
      relation: composes-with
    - slug: three-domain-module-search-dataflow-adaptation
      relation: composes-with
    - slug: innovation-workload-dual-axis
      relation: composes-with
    - slug: academic-stitcher-skill
      relation: composes-with
---

# 可变粒度的 A+B+C 研究架构

## R — 问题识别（Reading）

这个 skill 先冻结当前研究主张、比较对象与基线 `A` 的包含/排除包络，再把所有组件严格拆分为“历史继承、实质改动、本轮新增、待核验”。A/B/C 只表达当前主张下的相对证据边界，绝不代表组件的永久身份，也不靠重画标签抹除历史归属。

---

## I — 方法论骨架（Interpretation）

1. A/B/C 是相对于**当前研究主张与比较对象**的角色标记，不是组件永久不变的身份。
2. 先冻结本轮要证明的中心主张和公平比较对象，再界定这一轮基准 `A` 包含什么、排除什么。
3. 在当前粒度下，`A` 是承担主任务的基准；`B/C` 是可单独说明机制、移除、替换或改造的变化单元。
4. 下一篇连续工作可以把前一篇的底层 `A`、`A+B`，甚至完整的 `A+B+C` 整体封装成新的基准 `A*`。
5. 基准一旦切换为 `A*`，比较对象和本轮新增贡献边界必须同步重画；历史角色与原始作者归属必须原样保留在来源台账中。
6. 被封装进 `A*` 的旧 `B/C` 仍是实现依赖，但不能因跨篇复用、改名或二次包装而被重复计作本轮原创贡献。
7. 迁入或改造后的组件（`B′/C′`）必须同时记录原始来源、许可证/署名、实际接口/机制 diff 和本轮新增验证，不能只改符号或名称。
8. 在来源、代码差异、基线复现与独立消融齐全前，A/B/C 框图只能算**条件性结构假设**，绝不能升级为已确立的创新贡献。

---

## A1 — 方法示例（Past Application）

- **连续两篇工作复用同一系统（Nested Reuse）**：第二篇完整沿用第一篇系统时，将第一篇整体冻结为当前基准 `A*`，历史组件保留原始来源与归属；仅对第二篇真正新增或实质改造、且在 `A*` 基准上具备独立消融的单元建立候选贡献。
- **只有结构框图、缺少代码与消融**：面对“论文图画了 A+B+C，能否直接把 B/C 写成创新”的追问，先画出当前粒度下的条件性结构包络，再把缺失的代码、来源、diff 与消融逐项标为 `missing`，给出“可作结构假设、禁止宣称创新成立”的双重结论。

---

## A2 — 触发场景（Future Trigger）

### 用户会在什么情境下需要这个 skill？

1. 用户面对组合式研究方案，需要把主干方法、继承部件和本轮新增改动画成当前粒度的 A/B/C 边界，用于方法架构或贡献声明。
2. 用户的第二篇或第三篇连续工作复用了前一篇完整系统，担心旧的 B/C 在新论文或大论文中被重复计作新贡献。
3. 同一个编码器、处理流程或完整系统在多篇论文中扮演不同角色（时而当基线、时而当模块），需要按当前主张重画边界并列出本轮新增证据。
4. 用户看到论文图里的 A+B+C，但缺少公开代码、来源说明、实际改动或单独消融，追问能否直接把 B/C 写成创新；**仍由本 skill 接管**，先画条件性结构边界，再把缺失项列为不可宣称创新的硬缺口。

### 语言信号（用户的话里出现这些就应激活）

- 中文：“把这几篇论文拆成 A/B/C、确定谁是当前基线谁是新增模块” / English: "decompose these papers into A/B/C and define the current baseline"
- 中文：“上一项完整工作能不能作为下一篇的基线 A*，哪些才是本轮新增贡献？” / English: "treat the previous system as baseline A*; what is the new contribution?"
- 中文：“同一个组件在不同论文里角色变了，怎么重画贡献边界？” / English: "redraw the contribution boundary under nested reuse"
- 中文：“图里画了 A+B+C 但没有代码和消融，B 和 C 能不能写成创新？” / English: "can B and C be claimed as contributions without code or isolated ablations?"

### 与相邻 skill 的区分

- 与 `purpose-driven-paper-decomposition` 的区别：论文拆解回答“单篇或多篇论文里客观上有什么部件、接口和冲突”；本 skill 在此基础上决定“本轮研究把什么封装为 `A*`、哪些算历史继承、哪些才算本轮新增贡献”。
- 与 `cs-novelty-and-reproduction-gate` 的区别：本 skill 冻结当前基准 `A*` 的包含包络与继承/新增边界；当 `A*` 对应的开源代码仓库尚未忠实跑通、或需要校验 `A*` 相对最新顶会是否撞车时，先交由 `cs-novelty-and-reproduction-gate` 过 README-first 复现门与原子查新门。
- 与 `three-domain-module-search-dataflow-adaptation` 的区别：三域适配假设基线 `A` 已锁定，专注跨域寻找候选并验证真实数据流与 `B′/C′` 改造；本 skill 负责重定义 `A` 的包络与防止旧贡献重复计数。
- 与 `innovation-workload-dual-axis` 的区别：双轴架构分开衡量创新轴证据与学位论文工作量交付；本 skill 先厘清组件在当前主张中的继承/改动/新增边界，作为双轴架构的上游输入。
- 与 `academic-stitcher-skill` 的区别：本 skill 冻结可变粒度贡献边界；当需要校验基线复现闸门（`stitch-plan` Baseline Gate）、构建论文科研故事主线（`story-architecture`）或执行同条件实验与消融闭环（`claim-driven-experiment`）时，转交核心基座。

---

## E — 可执行步骤（Execution）

当 skill 被激活后，agent 必须按以下顺序执行，严禁跳过来源台账或放宽创新宣称门禁。

### 固定输出契约与检查点

输出必须包含粒度边界声明、8 列来源—继承—改动—证据台账与条件性贡献结论；缺证字段显式填 `missing` 或 `待核验`，禁止删列或隐藏历史归属：

**模块 1：当前粒度边界声明**
- 本轮中心主张（1 句有界陈述）
- 当前公平比较对象（与谁比、同条件协议状态）
- 当前基线 `A` / `A*` 包含边界与排除边界（写清封装了哪些历史组件）

**模块 2：来源—继承—改动—证据台账（最低 8 列，不得合并或省略）**

| 组件/单元 | 本轮角色（`A*` 继承基线 / `B` 改造 `B′` / `C` 新增 / 待核验假设） | 原始来源论文/代码与历史角色 | 接口、依赖与版本 | 许可证/署名状态 | 本轮实际代码/机制改动（diff） | 本轮独立消融与归因证据 | 证据状态（`supplied`/`reported`/`reproduced`/`inferred`/`proposed`/`missing`）与可宣称边界 |
|---|---|---|---|---|---|---|---|

- **🔴 CHECKPOINT — 创新贡献宣称已阻断**：若当前 `A*` 无法取得源码或无法复现、任一候选贡献缺来源/许可/代码 diff、或仅有整体分数提升而无独立隔离消融，先原样输出：`🔴 CHECKPOINT — 创新贡献宣称已阻断：基线可复现性或组件独立归因证据不足；当前仅可输出条件性 A/B/C 结构假设与证据缺口，禁止将相关 B/C 写成已确立的创新贡献。`

### 执行流程

1. **步骤 1 — 冻结当前主张、比较对象与 `A` 的粒度包络**
   - 明确写出本轮要证明的问题、公平比较对象，以及当前 `A`（或封装后的 `A*`）精确包含和排除哪些历史模块。
   - **完成标准**：完成模块 1 边界声明，确保上一轮完整系统被封装成 `A*` 时，其内部旧部件不再被列为本轮新增。

2. **步骤 2 — 建立 8 列《来源—继承—改动—证据台账》**
   - 逐项填写每个组件的原始来源、历史角色、接口依赖、版本、许可/署名、本轮实际改动和新增验证。
   - **待核验**：来源、许可、版本、历史角色或代码 diff 缺任一项，标为 `待核验` / `missing`，仅作条件性结构假设。
   - **STOP / 回退**：当前 `A` / `A*` 无法取得可核查实现或无法复现时，立即停止贡献判断，不得靠更换标签掩盖基线缺口，并按下方路由表转交或执行本地基线自查 fallback。

3. **步骤 3 — 按当前 `A` 做公平比较校验并收窄贡献表述**
   - 核查是否在同一任务、数据划分、指标与调参/算力预算下对比 `A*`、`A*+B`、`A*+C`、`A*+B+C`，并保留负结果或失败记录。
   - 只对**同时满足“非继承实质改动 + 来源许可闭合 + 同条件独立消融归因”**的部分输出候选贡献表述；其余部分降级为“结构假设”“工程实现”或“待验证”。
   - **STOP**：若只有整体指标提升、模块堆叠、改名加撇号（`B′/C′`）或选择性更换弱基线，没有独立归因证据，立即停止“创新成立”表述。

### 跨 skill 路由与本地回退协议

精确 slug 出现在当前 runtime 可用清单且其 `SKILL.md` 可读取时才算可达；转交前展示触发条件、目标 slug、已交接证据、预期返回件和 fallback，等待用户回复 `继续转交 <slug>` 后再转交。

| 触发场景 | 精确目标 slug | 不可达或用户未确认时的本地 fallback |
|---|---|---|
| 各源论文部件来源、接口、版本或正文/代码冲突尚未拆清 | `purpose-driven-paper-decomposition` | 留在当前 skill，先把未拆清部件标为 `missing/待核验`，输出“组件—来源—接口—消融”四项缺口清单并阻断创新表述 |
| 当前基线 `A`/`A*` 开源仓库尚未忠实复现，或需记录 `PATCHES` 可比性台账与原子查新 | `cs-novelty-and-reproduction-gate` | 留在当前 skill，输出“基线复现与补丁边界待查清单”，保持 `A*` 状态为 `reported/missing` 并阻断创新宣称 |
| `A*` 复现锚点已锁定，需做跨论文拼接规划、同条件对照消融与失败回炉 | `academic-stitcher-skill`（`stitch-plan` / `story-architecture` / `claim-driven-experiment`） | 留在当前 skill，输出“单模块消融最小验证清单”，保持所有未验证贡献为 `proposed/待验证` |
| `A*` 已冻结，需从三域搜索新模块并验证数据流与 `B′/C′` 契约 | `three-domain-module-search-dataflow-adaptation` | 留在当前 skill，只固定当前 `A*` 包络与接口需求，不给出跨域迁移结论 |
| 继承/新增边界已冻结，需映射到创新轴、工作量轴与大论文章节交付 | `innovation-workload-dual-axis` | 留在当前 skill，仅输出已隔离的新增候选列表，不输出大论文工作量或盲审判断 |

---

## B — 边界（Boundary）

### 不要在以下情况使用此 skill

- 用户只是要快速读懂单篇论文、抽取摘要/引言/方法/实验证据，不涉及跨论文粒度重画或贡献边界判断；优先使用 `purpose-driven-paper-decomposition`。
- **路由例外（高优先级）**：如果用户已追问“图中的 B/C 能不能算本轮创新/贡献”，即使来源、代码或消融缺失，也**不要**把主任务完全转交给 `purpose-driven-paper-decomposition`；本 skill 必须先冻结 `A` 的条件性包络、把缺失证据的 `B/C` 标为结构假设并**明确禁止宣称创新**，再把四入口补证列为上游前置动作。
- 用户已有稳定 `A`，仅需从通用/本领域/相似领域搜索并按数据流适配单个模块；优先使用 `three-domain-module-search-dataflow-adaptation`。
- 用户已经有完整 A+B+C 方案且边界已冻结，需要设计完整运行顺序、多 seed 统计、消融矩阵和失败回炉；应使用 `academic-stitcher-skill`（`claim-driven-experiment`）。

### 常见反例与失败模式

- **只堆模块不说明变化与归因**：只说“组合不同”而不记录每个部件的来源、解决的失败模式、相互作用和独立消融，A+B+C 图会沦为装饰清单。
- **反向滥用可变粒度挑弱基线**：为了制造更高指标差，随意缩小或切换 `A`、选择性剔除强对照，或只保留有利基线结果。
- **把撇号或改名当原创**：把 `B` 改名成 `B′` 或加一层包装却无实质接口/机制改动与新验证，强行升级为新贡献。
- **用封装抹除历史归属**：以“整篇旧系统已经封装成 A*”为由省略旧组件的来源、许可、署名与版本记录；封装只改变比较粒度，绝不抹除历史归属。

### 常见合理化借口与硬约束（Red Flags）

| 常见合理化借口 | 事实与硬约束 |
|---|---|
| “第一篇也是我自己的已录用论文，第二篇拿来当 A 就不用写归属和代码版本了” | 自己前作同样属于继承工作；不写版本与差异边界会引发重复计数和自我抄袭/归属风险。 |
| “虽然没有公开代码和单独消融，但论文框图画得很清楚，先按 B/C 是创新来写” | 框图只是结构假设；无代码 diff 与独立消融前触发硬阻断，严禁写成已确认创新。 |
| “把上一篇的模块挪到第二篇并换了个名字，算新贡献吧” | 改名/重排/包装不变更实质机制，必须标为继承依赖，不可重复计入新增贡献。 |
| “我把比较基线换回更早的底层 A，这样提升幅度更大” | 连续工作必须与最新合理基线 `A*` 做公平同条件比较；人为退回弱基线违反公平门。 |
| “今晚就要定稿来不及补消融，先在正文里写有效” | 截稿压力不能替代归因证据；来不及补跑则必须降级为待验证假设或工程补充。 |

### 批判边界与常见盲点

- 本方法是结构化研究架构分析工具，不是系统性实证定理；找到清晰的 A+B+C 边界不自动等同于可发表、可毕业或具有高科学价值。
- 主要源于理工科/计算机/AI 语境；不同学科、学位类型与审稿文化对“继承 vs 原创”的界定不同，须结合领域惯例与期刊/学校规则复核。
- 当组件之间存在强耦合（难以单独拆开）时，须在台账中如实记录耦合约束并设计替代控制实验（如参数量/计算量匹配对照），而非隐瞒无法隔离的事实。

### 容易混淆的邻近方法论

- **论文拆解（`purpose-driven-paper-decomposition`）**回答“论文里客观有什么”；**可变粒度架构（本 skill）**回答“本轮把什么封装成 `A*`、什么算本轮新增”。
- **开源仓库复现门（`cs-novelty-and-reproduction-gate`）与规划基线门（`academic-stitcher-skill` `stitch-plan`）**：前者负责把 `A*` 对应代码库按 README-first 忠实跑通并审计补丁影响，后者负责跨论文拼接层面的规划准入；二者均不替代贡献边界重画。
- **三域模块适配（`three-domain-module-search-dataflow-adaptation`）**回答“从哪里找 `B/C`、沿数据流如何接入并形成 `B′/C′`”；它不能自动决定旧系统是否应封装为 `A*`。
- **实验闭环（`academic-stitcher-skill` `claim-driven-experiment`）**回答“组合是否被真实对照与消融支持”；A/B/C 图本身不能证明性能、因果或原创性。

---

## 相关 skills

- depends-on: `purpose-driven-paper-decomposition`：需要先从论文的摘要、引言、方法、实验和代码中固定部件角色、接口、版本与证据状态，再按当前主张重画 `A*` 与 B/C 边界。
- composes-with: `cs-novelty-and-reproduction-gate`：当 `A*` 缺少本地忠实复现锚点或需核查新增单元是否撞车时，交由其完成 README-first 复现门与原子查新。
- composes-with: `three-domain-module-search-dataflow-adaptation`：本 skill 冻结当前基准粒度与继承边界后，三域模块适配在此边界内搜索、迁移并验证 `B′/C′` 数据流契约。
- composes-with: `innovation-workload-dual-axis`：本 skill 提供已隔离的继承/改动/新增台账，双轴架构再将其映射到创新轴、工作量轴、大论文章节与盲审交付。
- composes-with: `academic-stitcher-skill`：边界冻结后，可直接交接给核心基座的 `story-architecture`（构建科研故事）或 `claim-driven-experiment`（设计同条件对照、独立消融与失败回炉）。
