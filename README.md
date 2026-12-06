# academic-stitcher-skill

<div align="center">

<p>
  <a href="https://github.com/liang1228/academic-stitcher-skill"><img src="https://img.shields.io/badge/version-4.0.0-2563eb?style=for-the-badge" alt="Version 4.0.0"></a>
  <a href="https://github.com/liang1228/academic-stitcher-skill/tree/main/skills"><img src="https://img.shields.io/badge/skills-1%20core%20%2B%209%20specialists-7c3aed?style=for-the-badge" alt="One core and nine CS specialists"></a>
  <a href="https://github.com/liang1228/academic-stitcher-skill/tree/main/skills"><img src="https://img.shields.io/badge/validation-23%2F23%20core%20%7C%2054%2F54%20routes-16a34a?style=for-the-badge" alt="Validation status"></a>
</p>
<p>
  <a href="https://github.com/liang1228/academic-stitcher-skill"><img src="https://img.shields.io/badge/platform-Codex%20Skills-0f172a?style=flat-square" alt="Codex Skills"></a>
  <a href="README.en.md"><img src="https://img.shields.io/badge/language-zh--cn%20%7C%20en-f97316?style=flat-square" alt="Chinese and English documentation"></a>
  <a href="https://github.com/liang1228/academic-stitcher-skill/commits/main"><img src="https://img.shields.io/github/last-commit/liang1228/academic-stitcher-skill?style=flat-square" alt="Last commit"></a>
</p>

<h3>把科研问题变成可核查、可回滚、可交付的研究工作流</h3>

<p>
  面向 AI Coding Agent 的结构化学术研究 Skills：<br>
  用证据约束的研究故事、实验验证与写作基座，串起方向、论文证据、模块迁移、创新判断和论文交付。
</p>

<p>
  <a href="#-三分钟开始">🚀 三分钟开始</a> ·
  <a href="#routes">🧭 选择入口</a> ·
  <a href="INDEX.md">📚 阅读索引</a> ·
  <a href="GLOSSARY.md">🧩 查术语</a>
</p>

</div>

> [!NOTE]
> 这不是提示词合集，而是一套“路由 + 证据账本 + 质量门 + 下一检查点”的公开 skill 集合。故事可以组织证据，但不能替代缺失实验、隐藏负结果或补造归属。

<table align="center">
  <tr>
    <td align="center" width="25%"><strong>1 + 9</strong><br><sub>一个核心基座<br>九个计科全流程入口</sub></td>
    <td align="center" width="25%"><strong>Story-first</strong><br><sub>问题压力 → 机制 → 证据<br>让论文主线可回溯</sub></td>
    <td align="center" width="25%"><strong>Evidence-bound</strong><br><sub>主张、材料、对照、消融<br>和边界逐项对齐</sub></td>
    <td align="center" width="25%"><strong>Rollback-ready</strong><br><sub>最小动作、停止条件<br>和下一步都可验收</sub></td>
  </tr>
</table>

## Contents

<details>
<summary><strong>展开目录</strong></summary>

- [✨ 核心特性](#-核心特性)
- [🚀 三分钟开始](#-三分钟开始)
- [研究故事主线](#研究故事主线)
- [仓库结构](#仓库结构)
- [Skill Flow](#skill-flow)
- [完整流程与硬边界](#完整流程与硬边界)
- [Routes](#routes)
- [适用与边界](#适用与边界)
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
|------|--------------|
| 🧭 **核心 + 九入口** | 覆盖 AI/ML 顶会、CS Systems 顶会与中文硕博大论文的完整 `CS0→CS9` 研究到答辩闭环 |
| 🔬 **证据与代码门禁** | 内置 3 个零依赖 Python 机械校验器（LaTeX/Bib 引用、原始日志数字溯源、双盲匿名检查） |
| 🧱 **边界清晰** | 公开写清触发条件、相邻 skill、不可用场景、停止条件和待核验项 |
| 🔁 **可组合工作流** | 方向 → 论文证据 → A/B/C → 模块适配 → 故事/章节 → 交付 |
| 📐 **独立安装** | 每个目录都是可以单独复制、验证和调用的 Codex skill |
| ✅ **可验证交付** | 结构校验、路由 fixture、兄弟 skill 诱饵、边界测试和确定性维护测试 |

## 🚀 三分钟开始

### 1. 先按问题选择入口

| 如果你正在问…… | 从这里开始 | 第一份交付 |
|---|---|---|
| 这个方向能不能做？ | <code>direction-feasibility-foundation-map</code> | 基础、资源硬门和最小试点 |
| 这个想法撞车吗 / 开源基线怎么忠实复现？ | <code>cs-novelty-and-reproduction-gate</code> | 原子主张撞车表、README-first 最小复现与补丁台账 |
| 这批论文该怎么读？ | <code>purpose-driven-paper-decomposition</code> | 按目的筛选的证据卡和 8 列组件—证据表 |
| 第二篇到底新增了什么？ | <code>variable-granularity-abc-research-architecture</code> | A/B/C 继承—改动—新增 8 列台账 |
| 这个模块能不能接进基线？ | <code>three-domain-module-search-dataflow-adaptation</code> | 三域候选池、训练/部署契约与单模块对照 |
| 方法不够新还是实验不够？ | <code>innovation-workload-dual-axis</code> | 创新轴 × 工作量轴 8 列证据矩阵 |
| 多篇论文怎样讲成一条主线？ | <code>academic-stitcher-skill</code> → <code>story-architecture</code> | Story Spine、主张—证据—边界图和章节顺序 |
| 主张怎样落成可证伪实验？ | <code>academic-stitcher-skill</code> → <code>claim-driven-experiment</code> | Claim Ladder、实验矩阵、运行门和失败回炉 |
| 证明有无漏洞 / 代码有无泄漏 / 数字对得上日志吗？ | <code>cs-theory-and-experiment-audit</code> | 证明核查、代码防泄漏审计与 Result-to-Claim 裁决 |
| 怎么按 NeurIPS/OSDI/大论文排篇、审引用和查双盲？ | <code>cs-latex-citation-and-figure-ops</code> | 三赛道篇幅蓝图、三层引用台账、图表与双盲检查 |
| 投稿前极限拒稿演练、OpenReview Rebuttal 或答辩？ | <code>cs-rebuttal-and-defense-suite</code> | 200 字 Kill-Argument、三硬门 Rebuttal 矩阵与答辩剧本 |

### 2. 用一个明确的请求启动

```text
我有三篇论文：A 是基线，B 是相邻领域模块，C 是数据处理改动。
请先冻结每个组件的来源、实际改动和证据状态，再判断组合是否必要；
最后重建 Introduction、Method、Experiments、Discussion 的顺序。
没有证据的地方标记 missing/proposed，不要编结果。
```

### 3. 保留完整入口目录

不要只复制 <code>SKILL.md</code>。运行时入口、manifest、references、static、scripts 和验证文件共同构成一个可复核 skill。

<p align="center">
  <a href="INDEX.md"><strong>→ 查看入口关系图与推荐顺序</strong></a>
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

当故事主线冻结后，<code>claim-driven-experiment</code> 把每个中心主张连接到主实验、对照、消融、鲁棒性/失败检查、运行顺序和论文落点；它只设计证据闭环，不冒充已经运行实验。

## Skill Flow

```mermaid
flowchart LR
    Q(["📝 研究问题"]) --> R{"🧭 先冻结什么？"}
    R --> D["方向 / 可行性"]
    R --> P["论文 / 证据"]
    R --> A["A/B/C / 架构"]
    R --> M["模块 / 数据流"]
    R --> W["创新 / 工作量"]
    R --> S["科研故事 / 写作"]
    D & P & A & M & W & S --> L["📒 Evidence Ledger"]
    L --> T["🧵 Story Spine"]
    T --> X["🧪 实验 · 章节 · 审稿"]
    X --> K(["✅ 下一检查点"])

    classDef input fill:#eff6ff,stroke:#2563eb,color:#0f172a
    classDef route fill:#f5f3ff,stroke:#7c3aed,color:#1e1b4b
    classDef ledger fill:#ecfdf5,stroke:#059669,color:#064e3b
    classDef output fill:#fff7ed,stroke:#ea580c,color:#431407
    class Q,K input
    class D,P,A,M,W,S route
    class L,T ledger
    class X output
```

运行时遵循六步：

1. **识别任务**：判断是故事、写作、审稿，还是方向、论文、架构、模块和交付。
2. **选择入口**：读取匹配目录的 <code>SKILL.md</code>，检查相邻 skill 是否更合适。
3. **冻结边界**：写清主张、比较对象、输入输出、制度约束和缺失信息。
4. **建立证据账本**：记录事实、假设、权利、版本、改动、对照、消融和限制。
5. **执行最小动作**：优先选择可回滚、可复现、可验收的动作。
6. **返回检查点**：给出通过条件、停止条件、pending 项和下一动作。

## 完整流程与硬边界

核心基座不是“看到论文就直接写结果”的生成器，而是一条有状态、可停机的流程：

`S0 scope → S1 intake → S2 route-lock → S3 evidence-ledger → S4 integrity-gate → S5 architecture → S6 authorized-work → S7 independent-audit → S8 delivery-stop`

| 阶段 | 必须留下的东西 | 未通过时 |
|---|---|---|
| `S0–S2` | 范围、授权检查点、输入清单、唯一主路由 | 不进入正文/实验结论，先补输入或解决路由冲突 |
| `S3–S4` | 主张—证据—来源账本、公平性/权利/归属检查 | 标记 `missing`/`hold`/`blocked`，不能靠润色补齐 |
| `S5–S6` | 有边界的主张、机制、预测、计划/草稿/审计产物 | 只交付当前授权检查点，不把下游工作说成完成 |
| `S7–S8` | 独立审查、已执行/未执行清单、下一可观察检查点 | 保留失败与不确定性，回炉或停止 |

硬边界：计划不等于实验，报道不等于复现，分数差不等于机制证明，故事不等于事后编动机，文件校验不等于模型评测。缺少证据时只输出有界占位符和最小补证任务。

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

这些是通用的证据边界，不是 Nature 或任何期刊的官方政策；期刊、领域和机构的现行要求优先。

## Routes

| 入口 | 适合什么 | 典型触发 |
|---|---|---|
| <code>academic-stitcher-skill</code> | 杂交论文故事、主张驱动实验、章节写作、结构润色、审稿、全流程与计科编排（含 3 个确定性检查脚本） | “把这些模块讲成一条科研主线 / 走完整计科论文流程” |
| <code>direction-feasibility-foundation-map</code> | 研究方向、基础地图、资源硬门、最小试点 | “这个方向能不能做” |
| <code>cs-novelty-and-reproduction-gate</code> | 计科原子主张查新防撞车、README-first 开源基线仓库保守复现 | “查新撞不撞车 / 按 README 复现基线” |
| <code>purpose-driven-paper-decomposition</code> | 论文筛选、四入口阅读、基线/模块/接口与正文代码冲突证据 | “按复现目标拆这批论文” |
| <code>variable-granularity-abc-research-architecture</code> | 连续论文复用、A/B/C、继承与新增边界 | “第二篇到底新增了什么” |
| <code>three-domain-module-search-dataflow-adaptation</code> | 跨域模块搜索、数据流、B′/C′、训练部署双分支契约 | “这个模块能不能接进基线” |
| <code>innovation-workload-dual-axis</code> | 创新不足、工作量不足、大论文去重与盲审制度核验 | “该补方法还是补实验” |
| <code>cs-theory-and-experiment-audit</code> | 公式/复杂度/证明核查、评测代码防泄漏与原始日志 Result-to-Claim 裁决 | “查证明漏洞 / 审代码防泄漏 / 对账日志数字” |
| <code>cs-latex-citation-and-figure-ops</code> | AI/ML、Systems 顶会与中文大论文结构、三层引用审计、图表与双盲匿名检查 | “按 OSDI/NeurIPS 排篇 / 审引用 / 查双盲泄漏” |
| <code>cs-rebuttal-and-defense-suite</code> | 200 字 Kill-Argument 极限拒稿演练、三硬门 Rebuttal 与 Talk/Poster/答辩 | “极限拒稿预演 / OpenReview Rebuttal / 毕业答辩” |

详细关系图见 [INDEX.md](INDEX.md)；方法精华见 [DIGEST.md](DIGEST.md)；共享术语见 [GLOSSARY.md](GLOSSARY.md)。

## Quick Examples

<details>
<summary><strong>Example 1 · 判断方向是否值得继续</strong></summary>

> 我有一个很热门的视觉研究方向，但组内没人做，数据只有口头承诺；请按基础、资源和最小复现判断要不要继续。

**自动路由：** <code>direction-feasibility-foundation-map</code>

**输出重点：** 文献活跃度、知识地图、支持条件、资源硬门、最小试点、截止时间和继续/缩题/换题条件。

</details>

<details>
<summary><strong>Example 2 · 按复现目的拆解论文</strong></summary>

> 我有 40 篇论文和两周时间，请按复现目标分成必读、选读和暂不读，并抽取基线、模块、接口与消融证据。

**自动路由：** <code>purpose-driven-paper-decomposition</code>

**输出重点：** 取证任务、组件输入输出、依赖版本、实现冲突、作者主张、对照和 pending 检查。

</details>

<details>
<summary><strong>Example 3 · 验证跨域模块能否接入</strong></summary>

> 我的基线已经能复现，候选模块形状匹配但部署时没有辅助标注，能不能直接算 B′？

**自动路由：** <code>three-domain-module-search-dataflow-adaptation</code>

**输出重点：** 三域候选池、真实数据流、训练/部署契约、单模块对照、回滚条件和 B′ 改动台账。

</details>

<details>
<summary><strong>Example 4 · 把杂交方案讲成一条科研故事</strong></summary>

> 我有三篇论文：A 是基线，B 是相邻领域模块，C 是数据处理改动。请先解释为什么必须组合，再重建 Introduction、Method、Experiments、Discussion 的论证顺序，不要编结果。

**自动路由：** <code>academic-stitcher-skill</code> → <code>story-architecture</code>

**输出重点：** Story Spine、Claim–Evidence–Boundary Map、模块归属、可证伪实验、章节/图表/实验顺序和审稿人压力测试。

</details>

<details>
<summary><strong>Example 5 · 把中心主张变成实验闭环</strong></summary>

> 中心主张和基线已经冻结，请列出主实验、最强对照、关键消融、鲁棒性检查、运行顺序和 stop/go 门；不要写任何尚未观测的结果。

**自动路由：** <code>academic-stitcher-skill</code> → <code>claim-driven-experiment</code>

**输出重点：** Claim Ladder、Claim–Evidence–Experiment Matrix、sanity → baseline → main → decision → polish、失败解释和主文/附录落点。

</details>

## 仓库结构

```text
academic-stitcher-skill/
├── README.md / README.en.md       # 双语入口、徽标、快速上手和安装
├── INDEX.md / DIGEST.md           # 关系图、推荐顺序和方法精华
├── GLOSSARY.md                    # 共享术语与工作性定义
└── skills/
    ├── academic-stitcher-skill/   # 故事、写作、审稿和全流程核心基座
    │   ├── SKILL.md
    │   ├── manifest.yaml
    │   ├── static/                # core、route、paper type、section、language
    │   ├── references/            # planning, writing, manuscript-control, cs-pipeline-orchestration, evaluation
    │   ├── scripts/               # 验证脚本 + 3 个零依赖计科审计脚本（LaTeX引用/数字溯源/双盲匿名）
    │   └── tests/                 # 66 条基座路由/边界 fixture + 23 项确定性单测
    └── nine specialist entries/   # 方向、查新复现、论文、A/B/C、模块、双轴、证明实验审计、LaTeX双盲、抗审答辩
```

根目录不是一个需要单独调用的 skill，而是一个核心基座和九个独立兄弟入口的公开集合（支持 100% 离线/独立运行，也支持按需桥接外部热门执行型 skill）。

## 适用与边界

### 适用场景

- 选研究方向并评估基础、资源和期限风险；
- 从大量论文中按目的筛选和拆解证据；
- 处理连续论文中的基线复用与贡献边界；
- 跨域寻找模块并核对真实输入—输出数据流；
- 区分创新证据、工程工作量、实验覆盖和章节交付；
- 把多篇论文/多模块组合成有中心论点、机制链和证据边界的科研故事；再把主张落成可证伪实验闭环。

### 明确不做

- 伪造数据、引用、实验结果、作者贡献或评审记录；
- 隐藏重复使用、洗稿、规避检测或掩盖归属；
- 故意挑弱基线、删除负结果或制造不公平比较；
- 把指标提升、论文数量或经验阈值直接写成创新或制度结论；
- 在缺少当前正式规则、权利或关键实验时补造确定答案。

## 前置要求

| 要求 | 说明 |
|---|---|
| **AI Coding Agent** | Codex CLI、Codex Desktop、Claude Code 或其他支持 Codex Skills 的 Agent |
| **skill-creator** | 仅运行结构校验时需要，可选 |
| **Python 3.8+** | 仅本地批量验证测试文件时需要，可选 |

只使用运行时 skill 时，不需要额外 Python 依赖。

## 安装方式

### Codex 推荐提示

```text
Install the independent Codex skills from:
https://github.com/liang1228/academic-stitcher-skill/tree/main/skills

Copy the selected skill directory intact, including SKILL.md, agents/openai.yaml,
and its bundled manifest, references, static assets, scripts, and validation files,
into the Codex skills directory.
```

### Windows PowerShell：安装全部十个

```powershell
$repo = "C:/path/to/academic-stitcher-skill"
$dest = Join-Path $env:USERPROFILE ".codex\skills"
New-Item -ItemType Directory -Path $dest -Force | Out-Null
Get-ChildItem (Join-Path $repo "skills") -Directory | ForEach-Object {
    $target = Join-Path $dest $_.Name
    if (Test-Path $target) { Remove-Item $target -Recurse -Force }
    Copy-Item $_.FullName $target -Recurse -Force
}
```

### macOS / Linux：安装全部十个

```bash
mkdir -p "$HOME/.codex/skills"
for skill in skills/*; do
  [ -d "$skill" ] || continue
  name="$(basename "$skill")"
  rm -rf "$HOME/.codex/skills/$name"
  cp -R "$skill" "$HOME/.codex/skills/$name"
done
```

### 只安装一个入口

将 <code>skills/&lt;skill-name&gt;/</code> 整个目录复制到：

```text
%USERPROFILE%\.codex\skills\<skill-name>
~/.codex/skills/<skill-name>
```

不要只复制 <code>SKILL.md</code>；<code>agents/openai.yaml</code>、运行验证文件及该入口的 bundled assets 应与它一起保留。

## 验证

使用 skill-creator 的校验脚本：

```powershell
$env:PYTHONUTF8 = "1"
$validator = "skill-creator/scripts/quick_validate.py"

Get-ChildItem .\skills -Directory | ForEach-Object {
    python $validator $_.FullName
}
```

每个入口都应显示：

```text
Skill is valid!
```

当前候选发布包包含 9 个兄弟 skill 的 54 条路由案例（30 条既有 + 24 条计科新流程），以及核心基座（v2.8.0）的 66 条路由/边界 fixture 与 3 个零依赖计科审计脚本：

| 测试层 | 结果 |
|---|---:|
| should_trigger | 27 / 27 |
| should_not_trigger | 18 / 18 |
| edge_case | 9 / 9 |
| 核心确定性维护与计科脚本测试 | **23 / 23** |

新增的 <code>story-architecture</code> 与 <code>claim-driven-experiment</code> 题目属于 fixture 覆盖，不与独立模型盲测结果混计。

## 输出标准

| 输出项 | 说明 |
|---|---|
| **Intent & Route** | 当前任务、选用入口和不选相邻入口的理由 |
| **State Ledger** | 事实、假设、缺口、pending 和停止条件 |
| **Evidence Matrix** | 主张、材料、版本、代码、数据、对照和消融 |
| **Story Spine** | 问题压力、失效模式、缺口、机制、预测、证据和边界 |
| **Claim–Evidence–Experiment Matrix** | 中心主张、主实验、对照、消融、失败检查、运行门和论文落点 |
| **Work Packages** | 可执行、可回滚、可验收的实验/工程/章节步骤 |
| **Risks & Boundaries** | 权利、复现、归属、成本、泄漏和制度核验风险 |
| **Next Checkpoint** | 下一动作、通过条件、截止时间和退出路径 |

英文稿件优先输出 polished English；输入为中文笔记时，再附简短中文结构说明。

## 设计与维护原则

- **证据状态优先于叙事完整度**：不确定就标记 pending。
- **科研故事必须可回溯**：没有证据的转场保留 missing/proposed，不用更强措辞填补。
- **实验必须服务于主张**：每个运行块都要说明它改变哪个判断、如何失败以及失败后如何回炉。
- **最小可执行动作优先于模块堆叠**：先验证基线和契约。
- **相邻入口显式分工**：不让一个宽泛入口吞掉窄域任务。
- **历史归属不随标签变化**：A/B/C 重画不等于贡献重置。
- **创新与交付分轴记录**：两种证据可以交叉，但不能重复计数。
- **公开包与内部材料分层**：发布结构只保留可安装、可验证内容。

维护 README 或 skill 后，请同步检查：

1. 中英文徽标、目录、安装方式和验证数字；
2. Markdown 相对链接、JSON/YAML 和代码围栏；
3. 本机路径、凭据、缓存、内部审计和中间产物；
4. 正向触发、兄弟 skill 诱饵和边界情景。

## Contributing

欢迎贡献！请遵循以下流程：

1. Fork 本仓库；
2. 创建 feature 分支：<code>git checkout -b feature/your-feature</code>；
3. 修改后运行对应 skill 的 quick_validate.py；
4. 检查 Markdown 链接、JSON/YAML 和敏感路径；
5. 提交 Pull Request，说明修改动机、影响范围和验证结果。

**贡献优先级：** 🔴 触发边界/证据契约/验证修复　🟡 新窄域入口/关系图　🟢 README/术语/示例/安装文档

## License / 许可

当前仓库根目录未附带 LICENSE 文件。若要在其他项目中再分发，请先补充明确的许可证和权利声明。

## Changelog

| 版本 | 日期 | 说明 |
|---|---|---|
| v4.0.0 | 2026-12-07 | 计科专业论文全流程套件（1+9）：零破坏新增 4 个计科专责 skill（查新与 README-first 仓库复现、理论证明与实验防泄漏/Result-to-Claim 裁决、三赛道 LaTeX/三层引用/图表/双盲运维、Kill-Argument/三硬门 Rebuttal/答辩），内置 3 个零依赖 Python 确定性核验脚本与 `references/cs-pipeline-orchestration.md` 外部执行桥接；核心升至 v2.8.0、66 条 fixture、23/23 确定性测试、54 条兄弟路由测试 |
| v3.4.0 | 2026-12-07 | 全套件质量加固：修复 5 个原子 skill 清洗误删章节与空路由表，统一 6 态证据、结构化输出表契约、反合理化红旗表与跨 skill 回退协议；修复核心 `manifest.yaml` 路由优先级冲突、`ctx2skill-evaluation.md` 契约漂移、`claim-driven-experiment.md` 标题层级及维护脚本健壮性；核心升至 v2.7.0、62 条 fixture、18/18 确定性测试 |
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
