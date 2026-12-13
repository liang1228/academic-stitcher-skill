---
name: purpose-driven-paper-decomposition
description: |
  当用户要按研究目的快速筛选论文（必读/选读/暂不读）、从摘要/引言/方法/实验/代码静态拆出可追溯的基线/模块/接口与归属冲突时调用；输出分级筛查表、四入口组件—证据映射表与静态冲突待查清单。仍在选研究方向时先用方向可行性地图；已锁定开源代码仓库需按 README-first 动态跑通复现、审计补丁边界或分诊实测指标偏差时转交计科查新与仓库复现闸门；不用于普通摘要、翻译润色或纯制度政策查询。触发词：paper triage、paper decomposition、A/B/C、provenance、论文拆解、四入口阅读、静态代码归属冲突。
metadata:
  tags: [paper-reading, paper-decomposition, evidence-triangulation, provenance]
  related_skills:
    - slug: direction-feasibility-foundation-map
      relation: contrasts-with
    - slug: direction-feasibility-foundation-map
      relation: composes-with
    - slug: cs-novelty-and-reproduction-gate
      relation: composes-with
    - slug: variable-granularity-abc-research-architecture
      relation: composes-with
    - slug: three-domain-module-search-dataflow-adaptation
      relation: composes-with
    - slug: academic-stitcher-skill
      relation: composes-with
---

# 目的驱动的四入口论文拆解

## R — 问题识别（Reading）

这个 skill 先锁定本轮阅读要支持的实际研究决策，再把论文的摘要、引言、方法、实验和公开代码分配到不同的取证任务。交付物不是换种写法的论文摘要，而是可追溯的组件—接口—归属—证据地图与冲突待查清单。

---

## I — 方法论骨架（Interpretation）

1. 先把“读这批/这篇论文”改写成唯一明确的决策任务：快速筛选、基线复现、公平比较、引用归属核验，或提取可改造组件。
2. 按任务分配阅读深度（必读 / 选读 / 暂不读），不把每篇论文平均耗时做成泛泛摘要；任何“暂不读”必须附后续触发重读的条件。
3. **摘要入口**提取任务定义、核心问题、方法概貌与总体结果；**引言入口**提取作者宣称的缺口、前置依赖与贡献边界。
4. **方法入口**画出主干结构 `A`、变化部件 `B/C`、输入输出张量/语义、数据流与外部依赖。
5. **实验与消融入口**逐项核对哪些部件真的被单独隔离比较，哪些只是作者在正文里的结构叙述。
6. **代码、附录与引用入口**交叉验证预处理、数据划分、超参配置、提交版本与组件真实归属。
7. 遇到正文与代码冲突、消融缺失或来源不明时，必须原样并列保留冲突并降级为 `待核验` / `missing`，禁止为了“画出一张整齐组件图”而强行抹平差异。
8. 全程使用统一证据状态（`supplied` / `reported` / `reproduced` / `inferred` / `proposed` / `missing`）；对非标准模型类（如质性、流程型）论文，先显式映射为“研究对象 / 基础方法 / 变化单元”，映射失败则直接回退为结构化证据表并标 `A/B/C 不适用`。

---

## A1 — 方法示例（Past Application）

- **时间受限的大批量论文筛选**：面对 30–50 篇候选文献与两周时间窗口，先按“基线复现”目的将论文分为必读（核心基线+最新强对照）、选读（可迁模块来源）与暂不读（附重读触发条件），每篇按目的仅深挖对应入口。
- **论文正文与公开代码冲突**：正文宣称统一划分与某预处理，但公开仓库脚本采用不同划分或隐藏数据增强；并列记录“正文定位 vs 代码实现”，将实现降级为 `待核验`，差异未解释前禁止直接采信为正式基线。

---

## A2 — 触发场景（Future Trigger）

### 用户会在什么情境下需要这个 skill？

1. 用户手上有几十篇论文且时间有限，需要围绕具体研究目的快速分层为必读、选读、暂不读，并给出每篇应精读的入口与补读触发条件。
2. 用户需要从论文中抽出可复现的基线、模块、输入输出接口、数据流及独立消融证据，而不是要一份普通内容总结。
3. 用户发现方法章节、实验表、公开代码或引用归属之间存在矛盾，需要做交叉核验并标出不可直接采信的冲突项。

### 语言信号（用户的话里出现这些就应激活）

- 中文：“先帮我筛论文、按复现/对比目标分层、告诉我哪些先读” / English: "paper triage", "purpose-driven reading"
- 中文：“把这篇拆成基线和模块、画 A+B+C、找输入输出接口和数据流” / English: "paper decomposition", "extract A/B/C components and interfaces"
- 中文：“论文方法写的内容和公开源码归属/接口对不上，哪些模块只吹没消融？” / English: "provenance conflict", "static paper-vs-code structure mismatch"

### 与相邻 skill 的区分

- 与 `direction-feasibility-foundation-map` 的区别：方向地图在选方向阶段检验文献活跃度、基础与资源硬门；本 skill 面向已经锁定的具体论文，产出可追溯组件与证据表。
- 与 `cs-novelty-and-reproduction-gate` 的区别（正文与代码冲突排他边界）：本 skill 负责**静态阅读与组件/归属取证**（批量筛选论文、抽取四入口接口与正文/代码结构冲突清单）；当已锁定具体开源代码仓库、需要按 README-first **动态运行环境与脚本、制定保守补丁边界（`PATCHES`）或分诊实测指标/延迟与论文报告值偏差**时，转交 `cs-novelty-and-reproduction-gate`。
- 与 `variable-granularity-abc-research-architecture` 的区别：本 skill 回答“这篇论文里客观上有什么部件、接口与证据”；可变粒度架构在此之上决定“在我的本轮研究主张中，谁被封装成新基线 `A*`、哪些算继承、哪些算新增贡献”。
- 与 `three-domain-module-search-dataflow-adaptation` 的区别：本 skill 拆解目标论文的原始组件与接口；三域适配在稳定基线前提下跨域搜索候选并验证训练/部署数据流与 `B′/C′` 改造。
- 与 `academic-stitcher-skill` 的区别：本 skill 专注单篇或多篇论文的取证拆解；需要整合成科研故事（`story-architecture`）、设计完整实验与运行门（`claim-driven-experiment`）、起草或润色章节（`section-draft`/`nature-polish`）时，转交核心基座。

---

## E — 可执行步骤（Execution）

当 skill 被激活后，agent 必须按以下顺序执行，严禁用普通摘要替代结构化证据表。

### 固定输出契约与检查点

输出必须包含目标声明、表 1（多篇筛选时必填）与表 2（组件拆解必填）；缺信息时显式填 `missing` 或 `待核验`，不得删列或将作者声称混同为实证：

**表 1：目的驱动论文分级筛查表（批量论文筛选时必填）**

| 论文/版本标识 | 分级（必读 / 选读 / 暂不读） | 对应阅读目的 | 指定精读入口（摘要/引言/方法/实验/代码） | 暂不读时的重读触发条件 | 证据状态 |
|---|---|---|---|---|---|

**表 2：四入口组件—证据映射表（最低 8 列，不得合并或省略）**

| 组件名称 | 临时角色（`A` 基线 / `B/C` 部件 / 映射角色 / 不适用） | 四入口定位（摘要/引言/方法/实验页段） | 输入/输出接口、数据流与依赖 | 代码/附录/版本与归属核验 | 实验与消融隔离证据 | 证据状态（`supplied`/`reported`/`reproduced`/`inferred`/`proposed`/`missing`） | 冲突项、未确认边界与下一步 |
|---|---|---|---|---|---|---|---|

- **🔴 CHECKPOINT — 冲突或单源宣称阻断**：当某组件仅有作者声明/单一章节提及、缺少独立消融、或正文与公开代码在预处理/划分/参数/版本上存在未解冲突时，先输出：`🔴 CHECKPOINT — 组件归因与基线采信已暂停：存在正文/代码冲突或缺失独立消融；以下仅作条件性证据记录，差异解释前不得作为正式基线或已确认贡献。`

### 执行流程

1. **步骤 1 — 锁定阅读目的、范围与深度**
   - 写清一句话阅读目的（筛选 / 复现 / 比较 / 归属核验 / 组件提取）、论文与代码版本范围及时间预算。
   - 对多篇论文输出表 1，逐篇标为必读、选读或暂不读，并为每条“暂不读”写明后续重读触发条件。
   - **回退条件**：若用户仅需要普通摘要、翻译或语言润色，不启动本流程，直接说明范围不匹配并转对应文本任务或 `academic-stitcher-skill`（`nature-polish`）。

2. **步骤 2 — 四入口交叉拆解与代码/引用三角验证**
   - 按“摘要 → 引言 → 方法 → 实验/消融 → 代码/附录/引用”分别取证，逐项填入表 2。
   - 显式分离“作者宣称（`reported`）”与“实验实际隔离验证（`reported` 且有消融对照）”及“本地已复现（`reproduced`）”。
   - **STOP 条件**：若只有作者声明、仅一处章节提及、或实验未隔离 `B/C`，立即停止“已确认贡献/因果有效”的结论；若正文与代码在数据划分、预处理、参数或版本上不一致，并列保留两边记录并标 `待核验`，差异未解释前禁止将代码当正式基线。

3. **步骤 3 — 输出组件—证据地图、映射回退检查与下一步清单**
   - 对缺乏标准模型结构的质性、流程型或跨领域论文，显式映射为“研究对象 / 基础方法 / 变化单元”；若仍无法稳定映射，将角色列标为 `不适用` 并保留其余七列证据，严禁强行硬套 A/B/C。
   - 输出最小待查清单（缺失代码 commit、未核对引文、需补读的相关工作/附录章节）和下一检查点。

### 跨 skill 路由与本地回退协议

精确 slug 出现在当前 runtime 可用清单且其 `SKILL.md` 可读取时才算可达；转交前展示触发条件、目标 slug、已交接证据、预期返回件和 fallback，等待用户回复 `继续转交 <slug>` 后再转交。

| 触发场景 | 精确目标 slug | 不可达或用户未确认时的本地 fallback |
|---|---|---|
| 已锁定具体开源基线仓库，需按 README-first 动态跑通最小可信复现、记录补丁边界或分诊实测指标偏差 | `cs-novelty-and-reproduction-gate` | 留在当前 skill，输出“基线复现待查清单（commit/环境/数据划分/指标）”并保持 `pending`，不冒充已动态复现 |
| 已拆出组件证据，需按连续论文重画 `A*` 包络与继承/新增贡献边界 | `variable-granularity-abc-research-architecture` | 留在当前 skill，只标记当前论文内客观角色，不输出跨论文新增贡献结论 |
| 已有可复现基线，需跨域搜索模块并核验数据流与 `B′/C′` 契约 | `three-domain-module-search-dataflow-adaptation` | 留在当前 skill，仅列出已拆出的原始接口与依赖，不做跨域迁移承诺 |
| 需组织跨论文拼接计划、科研故事主线或设计正式实验闭环 | `academic-stitcher-skill`（`stitch-plan` / `story-architecture` / `claim-driven-experiment`） | 留在当前 skill，以 8 列组件—证据表作为上游交接件并保持 `pending` |
| 用户尚未确定大方向、缺基础/资源可行性评估 | `direction-feasibility-foundation-map` | 留在当前 skill，提示先补充任务定义与资源约束，不以单篇拆解替代方向可行性 |

---

## B — 边界（Boundary）

### 不要在以下情况使用此 skill

- 用户只需要普通摘要、翻译、格式整理或语言润色，不需要论文部件、归属核验或复现审计。
- 用户尚在判断大研究方向能不能做、缺哪些资源与基础；应先用 `direction-feasibility-foundation-map`。
- 用户已锁定具体开源代码仓库，核心任务是按 README-first 动态复现运行、记录 `PATCHES` 补丁边界或排查实测指标/延迟偏差；应转入 `cs-novelty-and-reproduction-gate`。
- 用户已经有可运行且版本固定的基线，问题是设计/跑实验、做消融、比较方差或决定组合保留；应转入 `academic-stitcher-skill`（`claim-driven-experiment`）。
- 用户要按连续多篇论文重画 `A*` 粒度与新增贡献边界；应转入 `variable-granularity-abc-research-architecture`。
- 用户仅询问当前学校培养方案、期刊 scope、投稿规则或就业/政策事实；本 skill 不能替代当前一手正式来源。
- 用户要求把“模块越多”“指标变高”直接写成创新，或隐藏来源、跳过归因检查。

### 常见反例与失败模式

- **线性泛读后只能复述摘要**：把论文从头读到尾却无法回答基线、模块、输入输出接口、消融和主张之间的对应关系。
- **把结构框图当实证**：看到方法章节画了 `A+B+C` 框图就直接认定 `B/C` 有效，忽视实验表根本未单独消融该模块。
- **忽视正文与公开实现冲突**：默认官方 GitHub 代码与论文正文一致，未核对数据划分、预处理脚本或超参，导致后续比较全线失真。
- **把“有消融表”当成充分归因**：消融表设计不完整（如同时改两个变量、未控制算力/参数量、无不确定性评估）时，仍不能得出稳健因果结论。

### 常见合理化借口与硬约束（Red Flags）

| 常见合理化借口 | 事实与硬约束 |
|---|---|
| “先给我写个简洁摘要就行，表格太麻烦” | 只要用户要复现、比较或提取模块，摘要无法追溯冲突与归属；必须产出 8 列组件—证据表。 |
| “官方开源代码一定和论文一致，直接拿来当基线” | 开源仓库常含未写入正文的预处理、划分或超参改动；必须核对并保留冲突记录。 |
| “论文引言说提出了三个创新模块，那就全标成已确认组件” | 引言声明仅是 `reported` 主张；无方法接口定位与实验单独消融前，必须标为待核验/未隔离。 |
| “质性/流程论文也能硬套成 A+B+C 方便统一” | 强行套模会扭曲原研究结构；必须显式映射或回退为 `不适用` 的结构化证据表。 |
| “既然分层标了暂不读，以后写综述也不用管了” | 永久化分层阅读会漏掉反例、归属与限制；每条暂不读必须附重读触发条件，正式投稿前须补读。 |

### 批判边界与常见盲点

- 本方法主要适配理工科/计算机/AI 实证与系统类论文；对文科、医学、实验科学、艺术或海外培养体系，必须按学科证据规范调整取证入口。
- A/B/C 只是分析索引，不是创新性、因果关系、合法复用或发表/毕业结果的证明。
- 长期依赖分层筛读可能遗漏关键相关工作、反例和实验限制；正式综述、公平比较和投稿审计前必须触发补读。
- 对无标准模型结构的论文，映射失败必须显式回退，不得硬套框架。

### 容易混淆的邻近方法论

- **四入口论文拆解 vs 可变粒度架构**：前者回答“已有论文里有什么部件、接口与冲突”；后者回答“本轮研究把什么封装成新基线 `A*`、什么算本轮新增”。
- **四入口论文拆解 vs 开源仓库复现闸门**：前者负责静态阅读取证与组件/归属冲突记录；后者通过 README-first 最小可信运行与保守补丁审计验证基线仓库能否忠实复现（优先使用 `cs-novelty-and-reproduction-gate`，跨论文规划期可配合 `academic-stitcher-skill` `stitch-plan` Baseline Gate）。
- **四入口论文拆解 vs 实验闭环**：阅读证据永远不能冒充本地运行结果；正式对比、消融与失败回炉由 `academic-stitcher-skill`（`claim-driven-experiment`）负责。
- **四入口论文拆解 vs 科研故事写作**：证据冻结前不生成论文叙事；成稿与故事架构由 `academic-stitcher-skill`（`story-architecture` / `section-draft`）承接。

---

## 相关 skills

- contrasts-with: `direction-feasibility-foundation-map`：本 skill 以明确论文对象为入口，方向地图以研究大方向和资源硬门为入口；按用户当前所处阶段二选一启动。
- composes-with: `direction-feasibility-foundation-map`：方向初筛通过后，本 skill 将综述与候选论文进一步拆成可追溯组件；它不反过来证明方向可行。
- composes-with: `cs-novelty-and-reproduction-gate`：查新命中的核心先验论文可交由本 skill 做四入口静态组件与归属拆解；本 skill 标记出待运行核验的基线代码仓库后，交由 `cs-novelty-and-reproduction-gate` 执行 README-first 动态复现与补丁边界审计。
- composes-with: `variable-granularity-abc-research-architecture`：本 skill 产出论文的客观部件、接口和证据状态，可变粒度架构再按本轮主张重画 `A*` 的粒度与继承/新增边界。
- composes-with: `three-domain-module-search-dataflow-adaptation`：本 skill 提供候选模块的来源位置、原始输入输出与证据状态，三域适配继续检查跨域迁移、数据流与 `B′/C′` 改动。
- composes-with: `academic-stitcher-skill`：拆解出的组件—证据表可直接作为核心基座（`stitch-plan` / `story-architecture` / `claim-driven-experiment`）的 `S3 evidence-ledger` 输入。
