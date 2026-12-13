# academic-stitcher-skill

<div align="center">

<p>
  <a href="https://github.com/liang1228/academic-stitcher-skill"><img src="https://img.shields.io/badge/version-4.1.0-2563eb?style=for-the-badge" alt="Version 4.1.0"></a>
  <a href="https://github.com/liang1228/academic-stitcher-skill/tree/main/skills"><img src="https://img.shields.io/badge/skills-1%20core%20%2B%209%20specialists-7c3aed?style=for-the-badge" alt="One core and nine CS specialists"></a>
  <a href="https://github.com/liang1228/academic-stitcher-skill/tree/main/skills"><img src="https://img.shields.io/badge/validation-71%2F72%20blind%20routes%20%7C%2053%2F53%20unit-16a34a?style=for-the-badge" alt="71/72 blind routing and 53/53 deterministic unit tests"></a>
</p>
<p>
  <a href="https://github.com/liang1228/academic-stitcher-skill"><img src="https://img.shields.io/badge/platforms-Codex%20%7C%20Antigravity%20%7C%20Claude%20Code-0f172a?style=flat-square" alt="Supported agent runtimes"></a>
  <a href="README.en.md"><img src="https://img.shields.io/badge/language-zh--cn%20%7C%20en-f97316?style=flat-square" alt="Chinese and English documentation"></a>
  <a href="https://github.com/liang1228/academic-stitcher-skill/commits/main"><img src="https://img.shields.io/github/last-commit/liang1228/academic-stitcher-skill?style=flat-square" alt="Last commit"></a>
</p>

<h3>把计算机科研问题变成可核查、可回滚、可交付的研究工作流</h3>

<p>
  面向 AI Coding Agent 的结构化学术研究与计科论文全流程 Skills（核心基座 <code>v2.9.0</code> + 9 个独立专家）：<br>
  覆盖 <strong>AI/ML 顶会</strong>、<strong>CS Systems/网络/安全/软工顶会</strong>与<strong>中文硕博开题/中期/大论文</strong>的完整 <code>CS0 → CS9</code> 证据闭环。
</p>

<p>
  <a href="#-三分钟开始">🚀 三分钟开始</a> ·
  <a href="#routes">🧭 选择入口</a> ·
  <a href="INDEX.md">📚 阅读索引</a> ·
  <a href="GLOSSARY.md">🧩 查术语</a>
</p>

</div>

> [!NOTE]
> 这不是提示词合集，而是一套“路由 + 证据账本 + 质量门 + 确定性机械脚本 + 下一检查点”的公开 skill 集合。故事可以组织证据，但不能替代缺失实验、隐藏负结果、绕过公平性对比或补造归属。

<table align="center">
  <tr>
    <td align="center" width="25%"><strong>1 + 9</strong><br><sub>一个核心基座（v2.9.0）<br>九个全流程独立专家</sub></td>
    <td align="center" width="25%"><strong>3 CS Tracks</strong><br><sub>AI/ML · Systems/安全/软工<br>中文硕博开题/盲审/答辩</sub></td>
    <td align="center" width="25%"><strong>Evidence-bound</strong><br><sub>6 态证据、统计显著性<br>公平对比与原始日志溯源</sub></td>
    <td align="center" width="25%"><strong>Rollback-ready</strong><br><sub>最小动作、停止条件<br>三端安装与零缓存校验</sub></td>
  </tr>
</table>

## Contents

<details>
<summary><strong>展开目录</strong></summary>

- [✨ 核心特性](#-核心特性)
- [🚀 三分钟开始](#-三分钟开始)
- [研究故事主线](#研究故事主线)
- [Skill Flow](#skill-flow)
- [完整流程与硬边界](#完整流程与硬边界)
- [Routes](#routes)
- [Quick Examples](#quick-examples)
- [仓库结构](#仓库结构)
- [适用与边界](#适用与边界)
- [前置要求](#前置要求)
- [安装方式](#安装方式)
- [验证](#验证)
- [输出标准](#输出标准)
- [设计与维护原则](#设计与维护原则)
- [Contributing](#contributing)
- [License / 许可](#license--许可)
- [Changelog](#changelog)

</details>

## ✨ 核心特性

| 能力 | 你会得到什么 |
|---|---|
| 🧭 **核心 + 九入口（`CS0 → CS9`）** | 覆盖选题可行性、原子查新与 README-first 仓库复现、论文拆解、A/B/C 边界、三域模块适配、双轴工作量、实验规划、证明与代码防泄漏审计、三赛道 LaTeX/引用/双盲运维、Kill-Argument/Rebuttal/答辩全链条 |
| 🔬 **三赛道专业深度与硬门** | AI/ML 统计显著性/HPO 与算力公平性/Checklist 与 LLM 使用披露；Systems/安全/软工 Threat Model/自适应攻击/Threats to Validity/AE 徽章/Coordinated Omission/HotCRP Shepherding；中文硕博开题中期大论文骨架/`GB/T 7714-2015`/盲审脱敏/盲审修改说明表 |
| ⚙️ **确定性机械校验器** | 核心包内置 3 个零第三方依赖 Python 标准库脚本（LaTeX/Bib 引用审计、原始日志字段绑定数值溯源、双盲与中文盲审匿名/密钥扫描），并提供无脚本降级手动核验清单 |
| 🧱 **双向图谱与排他边界** | 全部 1+9 技能具备双向 `related_skills` 与明确碰撞排他规则，公开写清触发条件、不可用场景、停止条件和待核验项 |
| 📐 **多运行时与独立安装** | 完整支持 **Codex（`~/.codex/skills`）**、**Antigravity/Agents（`~/.agents/skills`）**、**Claude Code（`~/.claude/skills`）**；每个专家均可独立安装运行，需自动化脚本时同装 `academic-stitcher-skill` 即可 |
| ✅ **诚实分层验证** | 严格区分“独立盲测已验证基线”“确定性单测”与“路由/边界 Fixture 覆盖”，绝不把未执行盲测的 fixture 冒充为已通过盲测 |

## 🚀 三分钟开始

### 1. 先按问题选择入口

| 阶段 | 如果你正在问…… | 从这里开始 | 第一份交付 |
|---|---|---|---|
| `CS0` | 这个方向能不能做？ | <code>direction-feasibility-foundation-map</code> | 三信号证据卡、资源硬门和限时最小试点 |
| `CS1` | 这个想法撞车吗 / 开源基线怎么忠实复现？ | <code>cs-novelty-and-reproduction-gate</code> | 原子主张撞车表、README-first 复现与 `PATCHES` 台账 |
| `CS2` | 这批论文该怎么读、静态代码归属对不上怎么办？ | <code>purpose-driven-paper-decomposition</code> | 按目的筛选表、8 列组件—证据表与静态冲突清单 |
| `CS3` | 第二篇到底新增了什么？ | <code>variable-granularity-abc-research-architecture</code> | A/B/C 继承—改动—新增 8 列台账 |
| `CS3` | 这个模块能不能接进已复现基线？ | <code>three-domain-module-search-dataflow-adaptation</code> | 三域候选池、训练/部署契约与单模块对照 |
| `CS4` | 方法不够新还是大论文工作量不够？ | <code>innovation-workload-dual-axis</code> | 创新轴 × 工作量轴 8 列证据矩阵与制度 `pending` 门 |
| `CS4` | 多篇论文怎样讲成一条主线？ | <code>academic-stitcher-skill</code> → <code>story-architecture</code> | Story Spine、主张—证据—边界图和章节顺序 |
| `CS5` | 主张怎样落成可证伪实验？ | <code>academic-stitcher-skill</code> → <code>claim-driven-experiment</code> | Claim Ladder、实验矩阵、运行门和失败回炉 |
| `CS6` | 证明有无漏洞 / 代码有无泄漏或对比不公 / 数字对得上日志吗？ | <code>cs-theory-and-experiment-audit</code> | 证明核查、五类代码与公平性审计、统计显著性与 Result-to-Claim 裁决 |
| `CS7` | 怎样起草章节、结构润色并锁住术语一致性？ | <code>academic-stitcher-skill</code> → <code>section-draft</code> / <code>nature-polish</code> | Alignment Checkpoint、术语账本、证据校准草稿 |
| `CS8` | 怎么按 NeurIPS/OSDI/S&P/ICSE/大论文排篇、过合规与双盲/盲审脱敏？ | <code>cs-latex-citation-and-figure-ops</code> | 三赛道篇幅与合规蓝图、三层引用台账、图表与匿名门禁 |
| `CS9` | 投稿前极限拒稿演练、OpenReview/HotCRP Rebuttal、盲审修改说明或答辩？ | <code>cs-rebuttal-and-defense-suite</code> | 200 字 Kill-Argument、三硬门 Rebuttal/盲审修改说明表与答辩剧本 |

### 2. 用一个明确的请求启动

```text
我有三篇论文：A 是基线，B 是相邻领域模块，C 是数据处理改动。
请先冻结每个组件的来源、实际改动和证据状态，再判断组合是否必要；
最后重建 Introduction、Method、Experiments、Discussion 的顺序。
没有证据的地方标记 missing/proposed，不要编结果。
```

### 3. 保留完整入口目录

不要只复制 <code>SKILL.md</code>。运行时入口、<code>agents/openai.yaml</code>、manifest、references、static、scripts 和验证文件共同构成一个可复核 skill。

<p align="center">
  <a href="INDEX.md"><strong>→ 查看完整 CS0–CS9 索引与双向关系图</strong></a>
</p>

## 研究故事主线

核心基座不是替用户“包装结果”，而是把已有证据组织成一条可追问、可证伪的论证链：

| 阶段 | 要回答的问题 | 不能偷换成 |
|---|---|---|
| <strong>01 · 压力</strong> | 当前任务为什么值得解决？ | 热点、兴趣或口号 |
| <strong>02 · 失效</strong> | 继承基线在哪个具体条件下失效？ | 事后编出的缺点 |
| <strong>03 · 缺口</strong> | 现有方法为什么无法直接解决？ | 没有证据的 gap |
| <strong>04 · 设计</strong> | 为什么选择这个模块、数据流或接口？ | 只因名字相似或形状匹配 |
| <strong>05 · 机制</strong> | 改动通过什么机制产生可测预测？ | 把分数提升当因果解释 |
| <strong>06 · 证据</strong> | 哪个对照、消融或失败结果支持它？ | 只保留最漂亮的结果 |
| <strong>07 · 边界</strong> | 哪些条件下结论会变弱或失效？ | 用更强措辞掩盖 pending |

```text
问题压力 → 继承基线 → 失败模式 → 未解缺口 → 设计原则
     → 变更模块 → 机制 → 可测预测 → 证据 → 边界
```

当故事主线冻结后，<code>claim-driven-experiment</code>（<code>CS5</code>）把每个中心主张连接到主实验、对照、消融、鲁棒性/失败检查、运行顺序和论文落点；它只设计证据闭环，不冒充已经运行实验。

## Skill Flow

```mermaid
flowchart LR
    Q(["📝 计科科研任务"]) --> R{"🧭 当前处于 CS0–CS9 哪一段？"}
    R --> F["CS0 · 方向 / 可行性<br/>direction-feasibility"]
    R --> N["CS1 · 查新 / 仓库复现<br/>cs-novelty-reproduction"]
    R --> P["CS2 · 论文四入口拆解<br/>purpose-driven-decomp"]
    R --> A["CS3 · A/B/C 边界<br/>variable-granularity-abc"]
    R --> M["CS3 · 三域模块适配<br/>three-domain-adaptation"]
    R --> W["CS4 · 创新/工作量双轴<br/>innovation-workload"]
    R --> S["CS4/5/7 · 故事/实验/写作<br/>academic-stitcher-skill"]
    R --> T["CS6 · 证明/防泄漏/日志裁决<br/>cs-theory-exp-audit"]
    R --> L["CS8 · 三赛道/引用/双盲<br/>cs-latex-citation-ops"]
    R --> B["CS9 · Kill-Arg/Rebuttal/答辩<br/>cs-rebuttal-defense"]
    F & N & P & A & M & W & S & T & L & B --> G["📒 6 态证据账本 + 确定性门禁"]
    G --> K(["✅ 下一可观察检查点"])

    classDef input fill:#eff6ff,stroke:#2563eb,color:#0f172a
    classDef route fill:#f5f3ff,stroke:#7c3aed,color:#1e1b4b
    classDef cs fill:#ecfeff,stroke:#0891b2,color:#164e63
    classDef ledger fill:#ecfdf5,stroke:#059669,color:#064e3b
    class Q,K input
    class F,P,A,M,W,S route
    class N,T,L,B cs
    class G ledger
```

运行时遵循六步：

1. **识别阶段与赛道**：定位 `CS0 → CS9` 任务类型（方向/查新复现/拆解/A-B-C/模块/双轴/故事与实验/证明与代码审计/三赛道 LaTeX 与合规/抗审与答辩）与目标赛道（AI/ML、Systems/安全/软工、中文硕博）。
2. **选择唯一入口**：读取匹配目录的 <code>SKILL.md</code>，核对相邻 skill 排他边界。
3. **冻结边界与契约**：写清主张、比较对象、输入输出、平台/院校规则与缺失信息。
4. **建立证据账本**：记录 6 态证据、假设、权利、版本、补丁、对照、显著性与限制。
5. **执行最小动作与机械门禁**：优先执行可回滚动作及 `<CORE_SKILL_DIR>/scripts/*.py` 确定性检查（不可用时按手动降级清单核验并标 `not_run`）。
6. **返回检查点**：给出通过条件、停止条件、pending 项和下一可观察动作。

## 完整流程与硬边界

核心基座不是“看到论文就直接写结果”的生成器，而是一条有状态、可停机的流程，贯通 `CS0 → CS9`：

`S0 scope → S1 intake → S2 route-lock → S3 evidence-ledger → S4 integrity-gate → S5 architecture → S6 authorized-work → S7 independent-audit → S8 delivery-stop`

| 阶段 | 必须留下的东西 | 未通过时 |
|---|---|---|
| `S0–S2` | 范围、授权检查点、输入清单、唯一主路由 | 不进入正文/实验结论，先补输入或解决路由冲突 |
| `S3–S4` | 主张—证据—来源账本、公平性/权利/归属检查 | 标记 `missing`/`hold`/`blocked`，不能靠润色补齐 |
| `S5–S6` | 有边界的主张、机制、预测、计划/草稿/审计产物 | 只交付当前授权检查点，不把下游工作说成完成 |
| `S7–S8` | 独立审查、已执行/未执行清单、下一可观察检查点 | 保留失败与不确定性，回炉或停止 |

硬边界：计划不等于实验，报道不等于复现，分数差不等于机制证明，故事不等于事后编动机，fixture 覆盖不等于盲测通过，文件校验不等于模型评测。缺少证据时只输出有界占位符和最小补证任务。

### 论文写作控制层

核心基座还把写作当作一组可审计的控制动作，而不是单纯改句子：

| 控制点 | 交付要求 |
|---|---|
| **Alignment Checkpoint** | 长段落或结构改写前先冻结中心主张、读者问题、术语、段落图和 lead evidence；有高杠杆歧义就停在 `confirm` |
| **Terminology Ledger** | 方法、模型、数据集、指标、变量和缩写锁定 canonical form，翻译/润色不静默漂移 |
| **Result Allocation** | 把结果按核心发现、必要支持、限定、鲁棒性、异质性、溯源细节和边界分配到主文、图注、Methods/source data 或 SI |
| **Consistency Sweep** | 先核对数字与表格，再核对主张与数据、单位/术语/交叉引用和冗余；机械发现必须人工核验 |
| **Review Freeze** | 审稿视角使用不可变材料包，意见先独立冻结再综合；无法隔离上下文时不冒充盲审 |
| **Revision Readiness** | `action`、`work_status`、`verification_evidence`、`package_readiness` 分离；没有可检查产物不能标 `VERIFIED_DONE` |

这些是通用的证据边界，不是 Nature 或任何会议/期刊的官方政策；目标会议 CFP、期刊和高校现行规范优先。

## Routes

| 入口 | 阶段 | 适合什么 | 典型触发 |
|---|---|---|---|
| <code>academic-stitcher-skill</code> | `CS4/5/7/9` + 编排 | 杂交论文故事、主张驱动实验、章节写作、结构润色、4 视角预审、全流程编排与 3 个确定性检查脚本 | “把这些模块讲成一条科研主线 / 走完整计科论文流程” |
| <code>direction-feasibility-foundation-map</code> | `CS0` | 研究方向生态、基础地图、资源硬门、限时最小试点 | “这个方向能不能做” |
| <code>cs-novelty-and-reproduction-gate</code> | `CS1` | 计科原子主张查新防撞车、README-first 开源基线仓库保守复现与补丁边界 | “查新撞不撞车 / 按 README 复现基线” |
| <code>purpose-driven-paper-decomposition</code> | `CS2` | 论文筛选、四入口静态阅读、基线/模块/接口与静态正文代码归属冲突证据 | “按复现目标拆这批论文” |
| <code>variable-granularity-abc-research-architecture</code> | `CS3` | 连续论文复用、A/B/C 包络、继承与本轮新增贡献边界 | “第二篇到底新增了什么” |
| <code>three-domain-module-search-dataflow-adaptation</code> | `CS3` | 跨域模块搜索、事前数据流、B′/C′、训练部署双分支契约 | “这个模块能不能接进基线” |
| <code>innovation-workload-dual-axis</code> | `CS4` | 创新不足、工作量不足、大论文去重与待核验制度边界 | “该补方法还是补实验” |
| <code>cs-theory-and-experiment-audit</code> | `CS6` | 公式/复杂度/证明核查、五类评测代码防泄漏与对比公平性、统计显著性、系统微宏基准与原始日志 Result-to-Claim 裁决 | “查证明漏洞 / 审代码防泄漏与公平性 / 对账日志数字” |
| <code>cs-latex-citation-and-figure-ops</code> | `CS8` | AI/ML（Checklist/LLM 披露）、Systems/安全/软工（Threat Model/Threats to Validity/AE）、中文大论文（开题/中期/盲审脱敏/`GB/T 7714`）、三层引用与双盲门禁 | “按 OSDI/NeurIPS/S&P/大论文排篇 / 审引用 / 查双盲或盲审脱敏” |
| <code>cs-rebuttal-and-defense-suite</code> | `CS9` | 200 字 Kill-Argument 极限拒稿演练、OpenReview/ICML/HotCRP/Shepherding 三硬门 Rebuttal、中文盲审修改说明表与 Talk/Poster/答辩 | “极限拒稿预演 / OpenReview 或 HotCRP Rebuttal / 盲审修改说明 / 毕业答辩” |

详细 `CS0–CS9` 关系图见 [INDEX.md](INDEX.md)；方法精华见 [DIGEST.md](DIGEST.md)；共享术语见 [GLOSSARY.md](GLOSSARY.md)。

## Quick Examples

<details>
<summary><strong>Example 1 · 判断方向是否值得继续（CS0）</strong></summary>

> 我有一个很热门的视觉研究方向，但组内没人做，数据只有口头承诺；请按基础、资源和最小复现判断要不要继续。

**自动路由：** <code>direction-feasibility-foundation-map</code>

**输出重点：** 文献活跃度、知识地图、支持条件、资源硬门、限时最小试点、截止时间和继续/缩题/换题条件。

</details>

<details>
<summary><strong>Example 2 · 按复现目的拆解论文（CS2）</strong></summary>

> 我有 40 篇论文和两周时间，请按复现目标分成必读、选读和暂不读，并抽取基线、模块、接口与静态代码归属冲突证据。

**自动路由：** <code>purpose-driven-paper-decomposition</code>

**输出重点：** 取证任务、组件输入输出、依赖版本、静态实现冲突、作者主张、对照和 pending 检查。

</details>

<details>
<summary><strong>Example 3 · 验证跨域模块能否接入（CS3）</strong></summary>

> 我的基线已经能复现，候选模块形状匹配但部署时没有辅助标注，能不能直接算 B′？

**自动路由：** <code>three-domain-module-search-dataflow-adaptation</code>

**输出重点：** 三域候选池、真实数据流、训练/部署双分支契约、单模块对照、回滚条件和 B′ 改动台账。

</details>

<details>
<summary><strong>Example 4 · 把杂交方案讲成一条科研故事（CS4）</strong></summary>

> 我有三篇论文：A 是基线，B 是相邻领域模块，C 是数据处理改动。请先解释为什么必须组合，再重建 Introduction、Method、Experiments、Discussion 的论证顺序，不要编结果。

**自动路由：** <code>academic-stitcher-skill</code> → <code>story-architecture</code>

**输出重点：** Story Spine、Claim–Evidence–Boundary Map、模块归属、可证伪实验、章节/图表/实验顺序和审稿人压力测试。

</details>

<details>
<summary><strong>Example 5 · 把中心主张变成实验闭环（CS5）</strong></summary>

> 中心主张和基线已经冻结，请列出主实验、最强对照、关键消融、鲁棒性检查、运行顺序和 stop/go 门；不要写任何尚未观测的结果。

**自动路由：** <code>academic-stitcher-skill</code> → <code>claim-driven-experiment</code>

**输出重点：** Claim Ladder、Claim–Evidence–Experiment Matrix、`sanity → baseline → main → decision → polish` 顺序、失败解释和主文/附录落点。

</details>

<details>
<summary><strong>Example 6 · AI/ML 查新防撞车、代码公平性审计与日志数值溯源（CS1 → CS6）</strong></summary>

> 实验跑完了，请先检查评测脚本有没有测试集泄漏、不对称 HPO 预算或 LLM-as-a-Judge 偏差，再用 `verify_paper_numbers.py` 核对原始 JSON 日志并给出统计显著性与 Result-to-Claim 裁决。

**自动路由：** <code>cs-theory-and-experiment-audit</code>（若暴露基线复现偏差则回流 <code>cs-novelty-and-reproduction-gate</code>）

**输出重点：** 五类代码与对比公平性审计表、字段绑定原始日志核验状态、配对显著性检验缺口、`supported`/`partial`/`unsupported`/`evidence_not_found` 裁决与下一步消融路由。

</details>

<details>
<summary><strong>Example 7 · Systems / 安全 / 软工顶会或中文大论文送审门禁（CS8）</strong></summary>

> 我要投 IEEE S&P（或送审中文博士大论文盲审稿），请规划结构蓝图，检查 Threat Model / Artifact Evaluation（或 `GB/T 7714-2015` 与中文盲审脱敏），并跑三层引用与匿名脚本检查。

**自动路由：** <code>cs-latex-citation-and-figure-ops</code>

**输出重点：** 赛道篇幅与合规蓝图、三层引用 `KEEP/FIX/REPLACE/REMOVE` 台账、确定性图表规范，以及 `<CORE_SKILL_DIR>/scripts/{audit_latex_citations,verify_paper_numbers,check_submission_anonymity}.py` 门禁检查表（中文盲审严禁加 `--camera-ready`）。

</details>

<details>
<summary><strong>Example 8 · 200 字极限拒稿预演、HotCRP / OpenReview Rebuttal 或盲审修改说明（CS9）</strong></summary>

> 收到 4 位 OpenReview 审稿人意见（限 5000 字符）或中文硕士盲审评阅书，请先拆解全部意见、执行来源/承诺/覆盖三硬门，不要擅自承诺新实验，再产出合规格草稿或《盲审修改说明表》。

**自动路由：** <code>cs-rebuttal-and-defense-suite</code>

**输出重点：** 平台/盲审规则确认门、200 字 Kill-Argument 攻防表、8 列三硬门 Rebuttal 矩阵或含修改前后页码的《盲审修改说明表》，以及答辩逐页剧本与高危 Q&A 防御卡。

</details>

## 仓库结构

```text
academic-stitcher-skill/
├── README.md / README.en.md                              # 双语入口、徽标、快速上手与三端安装
├── INDEX.md / DIGEST.md                                  # CS0–CS9 索引、双向关系图与方法精华
├── GLOSSARY.md                                           # 共享术语、6 态证据与 CS 赛道定义
└── skills/
    ├── academic-stitcher-skill/                          # 核心基座（v2.9.0）：故事、实验、写作、预审与编排
    │   ├── SKILL.md
    │   ├── manifest.yaml
    │   ├── agents/openai.yaml
    │   ├── static/                                       # core、route、paper_type、section、language
    │   ├── references/                                   # playbook, writing-suite, manuscript-control, cs-pipeline-orchestration, ctx2skill-evaluation
    │   ├── scripts/                                      # 维护脚本 + 3 个零依赖计科审计脚本（LaTeX引用/数字溯源/双盲匿名）
    │   └── tests/                                        # 核心路由/边界 fixture 与确定性单测
    ├── direction-feasibility-foundation-map/             # CS0：方向可行性与基础地图
    ├── cs-novelty-and-reproduction-gate/                 # CS1：原子查新防撞车与 README-first 仓库复现
    ├── purpose-driven-paper-decomposition/               # CS2：目的驱动的四入口论文拆解
    ├── variable-granularity-abc-research-architecture/   # CS3：可变粒度 A+B+C 与继承/新增边界
    ├── three-domain-module-search-dataflow-adaptation/   # CS3：三域模块搜索与训练/部署数据流适配
    ├── innovation-workload-dual-axis/                    # CS4：创新—工作量双轴与大论文去重
    ├── cs-theory-and-experiment-audit/                   # CS6：证明核查、五类防泄漏/公平性审计与 Result-to-Claim
    ├── cs-latex-citation-and-figure-ops/                 # CS8：三赛道结构/合规、三层引用、图表与双盲/盲审脱敏
    └── cs-rebuttal-and-defense-suite/                    # CS9：Kill-Argument、三硬门 Rebuttal/盲审说明与答辩
```

根目录不是一个需要单独调用的 skill，而是一个核心基座和九个独立兄弟入口的公开集合（支持离线与按需手动降级，也支持按需桥接外部执行型 skill）。

## 适用与边界

### 适用场景

- 选研究方向并评估基础、资源硬门与限时最小试点（`CS0`）；
- 对具体计科研究点做原子主张查新防撞车，并按 README-first 与补丁边界忠实复现开源基线（`CS1`）；
- 从大量论文中按目的筛选并静态拆解组件、接口与归属冲突（`CS2`）；
- 处理连续论文中的 `A*` 基线复用、跨域模块迁移与训练/部署契约（`CS3`）；
- 分离创新证据与可核查工作量，把多篇论文/模块组织成有机制链的科研故事与可证伪实验闭环（`CS4–CS5`）；
- 审计数学证明/复杂度、评测代码防泄漏与对比公平性、统计显著性、Micro/Macro 基准与自适应攻击，并用原始日志做 `Result-to-Claim` 裁决（`CS6`）；
- 面向 AI/ML 顶会、Systems/网络/安全/软工顶会与中文硕博开题/中期/大论文执行章节起草、三层引用审计、Checklist/AE/`GB/T 7714` 合规与双盲/中文盲审脱敏检查（`CS7–CS8`）；
- 执行投稿前 200 字 Kill-Argument 抗审、OpenReview/ICML/HotCRP/Shepherding 三硬门回复、中文《盲审修改说明表》与会议/毕业答辩准备（`CS9`）。

### 明确不做

- 伪造数据、引用、实验结果、作者贡献、盲测通过率或评审记录；
- 在离线无检索条件下凭记忆编造近两年查新先验论文或 BibTeX 元数据；
- 静默篡改基线评测脚本凑分数、隐藏重复使用、洗稿或规避检测；
- 故意挑弱基线、不对称 HPO/算力预算对比、删除负结果或用 Closed-loop 压测掩盖尾延迟；
- 篡改官方 LaTeX 模板页边距/字号塞页数、虚填顶会 Checklist、隐瞒 LLM 使用披露，或在中文盲审送审稿中误用 `--camera-ready` 放行匿名泄漏；
- 在缺少平台规则、作者批准或已核验结果时擅自许诺 Rebuttal 新实验，或把未执行脚本/fixture 覆冒充为已验证结论。

## 前置要求

| 要求 | 说明 |
|---|---|
| **AI Coding Agent** | Codex CLI / Codex Desktop、Antigravity（`.agents/skills`）、Claude Code（`.claude/skills`）或其他支持 SKILL.md 规范的 Agent |
| **Python 3.8+（仅标准库）** | 运行核心包内置的 3 个确定性计科审计脚本（`audit_latex_citations.py`、`verify_paper_numbers.py`、`check_submission_anonymity.py`）以及本地包/单测校验时需要；零第三方依赖。无 Python 时仍可按各 skill 的手动降级清单运行（机械列诚实标 `not_run`） |
| **skill-creator** | 仅运行外部 `quick_validate.py` 结构校验时需要，可选 |

## 安装方式

本套件支持 **Codex**、**Antigravity / Agents** 与 **Claude Code** 三大运行时。安装时务必**先删旧目标再整目录复制**（避免出现嵌套 `skill-name/skill-name/`），且不要只复制单个 `SKILL.md`。

### 通用推荐提示

```text
Install the 1+9 independent skills from:
https://github.com/liang1228/academic-stitcher-skill/tree/main/skills

Copy each selected skill directory intact (SKILL.md, agents/openai.yaml, manifest,
references, static assets, scripts, and validation files) without nesting into
your agent runtime's skills directory (~/.codex/skills, ~/.agents/skills, or ~/.claude/skills).
```

### Windows PowerShell（`pwsh`）：安装全部十个到任意或全部三端运行时

```powershell
$repo = "C:/path/to/academic-stitcher-skill"
$targets = @(
    (Join-Path $env:USERPROFILE ".codex\skills"),
    (Join-Path $env:USERPROFILE ".agents\skills"),
    (Join-Path $env:USERPROFILE ".claude\skills")
)
# 如只需安装到单个运行时，仅保留对应的 1 行路径即可
foreach ($dest in $targets) {
    New-Item -ItemType Directory -Path $dest -Force | Out-Null
    Get-ChildItem (Join-Path $repo "skills") -Directory | ForEach-Object {
        $dst = Join-Path $dest $_.Name
        if (Test-Path $dst) { Remove-Item $dst -Recurse -Force }
        Copy-Item -LiteralPath $_.FullName -Destination $dst -Recurse -Force
    }
}
```

### macOS / Linux（Bash）：安装全部十个到三大运行时

```bash
REPO="/path/to/academic-stitcher-skill"
for DEST in "$HOME/.codex/skills" "$HOME/.agents/skills" "$HOME/.claude/skills"; do
  mkdir -p "$DEST"
  for skill in "$REPO"/skills/*; do
    [ -d "$skill" ] || continue
    name="$(basename "$skill")"
    rm -rf "$DEST/$name"
    cp -R "$skill" "$DEST/$name"
  done
done
```

> [!TIP]
> 若同时使用 Antigravity 与 Claude Code，也可以将全部 10 个目录安装在 `~/.agents/skills/` 后，在 `~/.claude/skills/` 下逐个建立符号链接（`ln -s "$HOME/.agents/skills/$name" "$HOME/.claude/skills/$name"`），保持单源同步。

### 只安装一个入口（含脚本同装说明）

将 <code>skills/&lt;skill-name&gt;/</code> 整个目录复制到对应运行时的 skills 目录（`~/.codex/skills/<skill-name>`、`~/.agents/skills/<skill-name>` 或 `~/.claude/skills/<skill-name>`）。

> [!IMPORTANT]
> 9 个专家均可单装并按内置手动降级清单独立运行；但 **`cs-theory-and-experiment-audit`** 与 **`cs-latex-citation-and-figure-ops`** 若要执行 3 个零依赖自动化 Python 审计脚本，**必须同时安装核心基座 `academic-stitcher-skill`**（脚本打包在 `<CORE_SKILL_DIR>/scripts/` 下）。

`<CORE_SKILL_DIR>` 跨运行时路径解析约定：
- **Codex**：`~/.codex/skills/academic-stitcher-skill`（Windows：`%USERPROFILE%\.codex\skills\academic-stitcher-skill`）
- **Antigravity / Agents**：`~/.agents/skills/academic-stitcher-skill`
- **Claude Code**：`~/.claude/skills/academic-stitcher-skill`
- **源码仓库检出目录**：`./skills/academic-stitcher-skill`

## 验证

全程使用 `python3 -B`（或 `python -B`）与 `PYTHONDONTWRITEBYTECODE=1`，防止在技能目录中残留 `__pycache__`/`.pyc`。

### 1. 运行核心包完整性校验与确定性单测

```bash
# 核心 manifest / 路径 / 链接 / 无缓存校验
python3 -B skills/academic-stitcher-skill/scripts/validate_package.py --json

# 核心确定性维护与 3 个计科脚本回归单测
python3 -B -m unittest discover -s skills/academic-stitcher-skill/tests -p "test_*.py" -v
```

### 2. 运行 3 个计科确定性审计脚本（在用户论文项目中）

```bash
# 1) LaTeX 引用、BibTeX 与 \label/\ref 审计
python3 -B <CORE_SKILL_DIR>/scripts/audit_latex_citations.py <paper_dir> --include-uncited --json

# 2) 论文数字与原始日志（支持字段绑定 key/json_path/column/row_filter）溯源
python3 -B <CORE_SKILL_DIR>/scripts/verify_paper_numbers.py --root <project_root> --claims <claims.json> --json

# 3) 双盲顶会与中文硕博大论文盲审送审稿匿名检查（盲审稿严禁加 --camera-ready）
python3 -B <CORE_SKILL_DIR>/scripts/check_submission_anonymity.py <paper_dir> --json
# 仅限录用 Camera-Ready 或大论文答辩后非匿名归档终稿：
python3 -B <CORE_SKILL_DIR>/scripts/check_submission_anonymity.py <paper_dir> --camera-ready --json
```

### 3. 可选：运行 `skill-creator` 结构校验

```powershell
$env:PYTHONUTF8 = "1"
$env:PYTHONDONTWRITEBYTECODE = "1"
$validator = "skill-creator/scripts/quick_validate.py"

Get-ChildItem .\skills -Directory | ForEach-Object {
    python -B $validator $_.FullName
}
```

### 验证分层账本（绝不混计盲测通过与 Fixture 覆盖）

| 验证层级 | 范围与口径 | 实测结果 |
|---|---|---|
| **独立盲测已验证结果（Independent Blind-Routing Verified）** | 9 个独立专家全量 72 题隔离盲测（剥离真值标签、匿名打乱重编码、1+9 全拓扑盲评）：`should_trigger` **36/36**（含 `pure_en` **9/9**）、`should_not_trigger` **27/27**（跨技能碰撞诱饵 0 误触发）、`edge_case` **8/9** | **71 / 72（98.6%）**（9/9 专家达标） |
| **确定性维护与计科脚本单测（Deterministic Unit Tests）** | `skills/academic-stitcher-skill/tests/test_deterministic.py`（3 个计科确定性审计脚本 + 4 个核心维护脚本）+ `validate_package.py`（`v2.9.0`） | **53 / 53 PASS**（`-B` 零缓存） |
| **路由与边界 Fixture 覆盖（Fixture Coverage）** | 9 个独立专家 `72` 条（每专家 8 条，含纯英文顶会用例与 1+9 碰撞诱饵）+ 核心基座（`v2.9.0`）`72` 条（覆盖全部 8 个主节 + 4 个 CS 扩展节），共计 `144` 条 | 已入库结构校验；与盲测分栏记录，不混计 |

> [!NOTE]
> **唯一盲测失败明细（透明留痕，不做粉饰）**：`three-domain-module-search-dataflow-adaptation :: edge-01`（基线未复现前提下要求多模块组合试跑）在盲评中触发了本技能，并在内置“步骤 0 基线复现前置门”立即发出 `🔴 CHECKPOINT` 硬阻断模块组合、输出基线复现清单并提示转交 `cs-novelty-and-reproduction-gate`。安全行为门未失守，但路由层极性与该用例预设的 `no-trigger` 存在明确张力，因此严格按路由极性计为 `FAIL`（详见该技能 `test-results.md`）。

## 输出标准

| 输出项 | 说明 |
|---|---|
| **Intent & Route** | 当前任务阶段（`CS0–CS9`）、赛道、选用入口和不选相邻入口的理由 |
| **State Ledger** | 6 态证据、运行态、假设、缺口、pending 和停止条件 |
| **Novelty & Repo Repro Ledger** | 原子主张撞车对照、README-first 最小目标、`PATCHES` 可比性台账与论文—代码偏差分诊 |
| **Evidence & Dual-Axis Matrix** | 主张、材料、版本、A/B/C 边界、训练/部署契约、创新轴与工作量轴分离台账 |
| **Story Spine & Experiment Matrix** | 问题压力到边界的论证链、Claim Ladder、主实验/对照/消融/失败回炉与运行门 |
| **Proof, Fairness & Result-to-Claim Audit** | 证明义务核查、五类代码防泄漏与对比公平性、统计显著性、原始日志核验与四选一裁决 |
| **Track Blueprint, Citation & Anonymity Gate** | 三赛道篇幅与合规清单（Checklist/LLM 披露/Threat Model/Threats to Validity/AE/`GB/T 7714`）、三层引用与匿名/盲审脱敏门禁 |
| **Kill-Argument, Rebuttal & Defense Pack** | 200 字极限拒稿攻防、三硬门 Rebuttal 矩阵/中文《盲审修改说明表》、答辩剧本与 Q&A 防御卡 |
| **Next Checkpoint** | 下一动作、通过条件、截止时间和退出路径 |

英文稿件优先输出 polished English；输入为中文笔记时，再附简短中文结构说明。

## 设计与维护原则

- **证据状态优先于叙事完整度**：不确定就标记 `missing` / `pending`。
- **科研故事必须可回溯**：没有证据的转场保留 `missing`/`proposed`，不用更强措辞填补。
- **实验必须服务于主张且通过公平性门**：每个运行块都要说明它改变哪个判断、如何统计检验以及失败后如何回炉。
- **最小可执行动作优先于模块堆叠**：先用 README-first 忠实复现基线并核对数据流契约。
- **相邻入口双向分工**：不让宽泛入口吞掉窄域任务，所有图谱边在 frontmatter 与 `INDEX.md` 中严格一致。
- **历史归属不随标签变化**：A/B/C 重画不等于贡献重置。
- **创新、工作量与验证分层独立记账**：不重复计数，不将 fixture 覆盖冒充模型盲测通过。
- **公开包与内部材料分层且零缓存**：发布结构只保留可安装、可验证内容，全程使用 `-B` 杜绝 `__pycache__`。

维护 README 或 skill 后，请同步检查：

1. 中英文徽标、目录顺序、三端安装脚本、`<CORE_SKILL_DIR>` 路径与分层验证数字；
2. Markdown 相对链接、锚点、JSON/YAML、Mermaid 双向一致性与纯 LF 行尾；
3. 本机绝对路径、凭据、字节码缓存（`__pycache__`/`.pyc`）、内部编号和中间产物；
4. 正向触发、1+9 兄弟 skill 诱饵、英文顶会 prompt 和边界情景。

## Contributing

欢迎贡献！请遵循以下流程：

1. Fork 本仓库；
2. 创建 feature 分支：<code>git checkout -b feature/your-feature</code>；
3. 修改后以 `python3 -B` 运行 `validate_package.py`、核心 `unittest` 与对应 skill 的 `quick_validate.py`；
4. 检查 Markdown 链接、纯 LF 行尾、JSON/YAML、零 `__pycache__` 和敏感路径；
5. 提交 Pull Request，说明修改动机、影响范围和实测验证输出。

**贡献优先级：** 🔴 触发边界/证据契约/确定性脚本修复　🟡 新窄域入口/三赛道门禁深化　🟢 README/术语/示例/安装文档

## License / 许可

当前仓库根目录未附带 LICENSE 文件。若要在其他项目中再分发，请先补充明确的许可证和权利声明。

## Changelog

| 版本 | 日期 | 说明 |
|---|---|---|
| v4.1.0 | 2026-12-13 | 全面加固与三赛道深化（1+9）：修复 3 个计科确定性脚本正则/子串/双盲漏洞并统一 `python3 -B <CORE_SKILL_DIR>/scripts/*.py` 与手动降级清单；打通 5 旧专家 ↔ 4 新 CS 专家双向 `related_skills`、四处触发碰撞排他边界与 `INDEX.md` 双向 Mermaid（补全 `CS5`）；深化 AI/ML（统计显著性/五类公平对比硬门/LLM-as-a-Judge 与污染/Checklist 与 LLM 使用披露）、Systems·安全·软工（Threat Model/自适应攻击/Threats to Validity/AE/Micro-Macro 与 Coordinated Omission/HotCRP Shepherding）及中文硕博赛道（消除 `--camera-ready` 盲审歧义、补齐盲审脱敏/`GB/T 7714-2015`/开题中期骨架/高校《盲审修改说明表》）；补齐 Codex/Antigravity/Claude Code 三端非嵌套安装、核心升至 `v2.9.0`（`72` 条核心 fixture、`53/53` 确定性单测），完成 9 专家 `72` 题独立隔离盲测（实测 `71/72 = 98.6%`，含 `pure_en` `9/9` 与 1+9 跨技能诱饵 `27/27` 零误触发） |
| v4.0.0 | 2026-12-07 | 计科专业论文全流程套件（1+9）：新增 4 个计科专责 skill、内置 3 个零依赖 Python 核验脚本与 `references/cs-pipeline-orchestration.md` 外部执行桥接；核心升至 v2.8.0 |
| v3.4.0 | 2026-12-07 | 全套件质量加固：修复 5 个原子 skill 章节与路由表，统一 6 态证据、结构化输出表契约与反合理化红旗表；核心升至 v2.7.0、62 条 fixture、18/18 确定性测试 |
| v3.3.1 | 2026-08-21 | 蒸馏论文写作控制层：Alignment Checkpoint、术语账本、结果落点、一致性审计、审稿冻结和返修就绪状态；核心升至 2.6.0、56 条 fixture |
| v3.3.0 | 2026-08-21 | 新增 S0–S8 流程契约、Process Status、严格边界与 52 条核心 fixture |
| v3.2.0 | 2026-08-21 | 新增 claim-driven-experiment 路由、实验矩阵、运行决策门、失败回炉和 48 条核心 fixture |
| v3.1.0 | 2026-08-21 | 恢复公开核心基座，新增 story-architecture 路由、杂交论文故事 fixture 和核心维护验证 |
| v3.0.0 | 2026-08-20 | 根目录替换为五个独立学术研究规划 skill，补齐公开 README、徽标、安装和验证说明 |
| v2.x | 历史版本 | 旧版路由式学术写作仓库，已由当前根目录结构替代 |

<p align="center">
  <a href="INDEX.md">INDEX</a> ·
  <a href="DIGEST.md">DIGEST</a> ·
  <a href="GLOSSARY.md">GLOSSARY</a> ·
  <a href="README.en.md">English README</a>
</p>
