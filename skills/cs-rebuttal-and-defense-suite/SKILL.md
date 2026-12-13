---
name: cs-rebuttal-and-defense-suite
description: |
  当用户在计科顶会投稿前需要执行 Kill-Argument 200 字极限拒稿攻防预演，或在收到 OpenReview/ICML/HotCRP（含短字数无新实验回复与 Major Revision/Shepherding）外审意见或中文硕博盲审评阅书后需要按三硬门（来源门/承诺门/覆盖门）撰写 Rebuttal 或高校《盲审修改说明表》，或需要把定稿论文转为会议 Talk/Poster/毕业答辩讲稿与 Q&A 防御卡时调用；输出致命攻击拆解表、三硬门覆盖矩阵/盲审修改说明表与答辩剧本。不用于初稿撰写、LaTeX 编译与双盲体检、大论文创新/工作量双轴诊断或自动执行新实验。触发词：rebuttal、kill argument、极限拒稿、OpenReview、ICML 回复、HotCRP、Shepherding、审稿回复、盲审回复、盲审修改说明表、毕业答辩、conference talk、poster。
metadata:
  tags: [cs-research, kill-argument, rebuttal, peer-review, defense-talk]
  related_skills:
    - slug: cs-latex-citation-and-figure-ops
      relation: composes-with
    - slug: cs-theory-and-experiment-audit
      relation: composes-with
    - slug: innovation-workload-dual-axis
      relation: composes-with
    - slug: academic-stitcher-skill
      relation: composes-with
---

# 计科 Kill-Argument 极限抗审、Rebuttal 三硬门与答辩交付

## R — 问题识别（Reading）

这个 skill 专攻计科论文最决定生死的收官战场：**投稿前暴露最致命的单点拒稿论据（Kill-Argument）**、**外审/盲审期在严格字数与平台规则下写出零幻觉零空头支票的 Rebuttal**，以及**录用/送审后的会议报告、Poster 与毕业答辩防御**。它绝不靠编造补充实验、擅自许诺未批准修改或回避尖锐质疑来糊弄审稿人与答辩委员。

---

## I — 方法论骨架（Interpretation）

1. **Kill-Argument 极限拒稿对抗演练（投稿前防盲区）**：常规打分式自审容易产出四平八稳的均分意见列表，漏掉领域主席（AC）一票否决的“致命一击”；本流程先强制构造一篇 **200 字单段最强拒稿备忘录**（只打最要害的单一主攻击线），再拆出 3–7 个原子致命点逐条辩护，归类为 `answered_by_current_text` / `partially_answered` / `still_unresolved`，把真正撑不起结论的缺口推到台面。
2. **先锁平台与审稿模式再写一个字的 Rebuttal**：动笔前必须明确投稿平台、审稿流程与硬约束——会议/院校名称、回复模式（① `single_document` 共享总回复如 ICML、② `per_reviewer_thread` 独立审稿人线程如 OpenReview/NeurIPS、③ `hotcrp_short_response` Systems/安全顶会 500–1000 词短字数无新实验 Author Response、④ `major_revision_shepherding` OSDI/ASPLOS/S&P/VLDB 绑定可验收修订清单与 Shepherd 验收、⑤ `thesis_blind_review` 中文高校《盲审修改说明表》）、严格字符/词数上限、是否允许新实验/贴图/修订 PDF 或外部链接；上述规则缺失时必须**先停机询问**，绝不盲写。
3. **Rebuttal 三硬门（任一未过禁止定稿）**：
   - **来源门（Provenance Gate）**：回复中每一条事实与数字必须精确映射到 `paper` / `review` / `user_confirmed_result` / `user_confirmed_derivation` / `future_work` 五类之一，无来源直接阻断。
   - **承诺门（Commitment Gate）**：每一项修改或补实验承诺必须标记为 `already_done`（须有可检查位置）/ `approved_for_rebuttal` / `future_work_only`，严禁擅自许诺或在缺乏可行性/推导依据时按截稿施压承诺“终稿一定补跑多组大基准或补齐完整定理证明”。
   - **覆盖门（Coverage Gate）**：把全部审稿人意见原子化拆解为跨审稿人共享关切 + 个人专属关切，每条最终必须落到 `answered` / `deferred_intentionally` / `needs_user_input`，确保 **0 条漏答**。
4. **专业且有骨气的学术回应原则**：对有效批评爽快承认、精确指出修改与证据位置；对审稿人误读或脱离证据/范围的不合理要求，用原稿定位、数据与规则冷静回应，绝不盲从附和、绝不硬塞无关引文、绝不伪称代码或结果已改完。
5. **高密度报告、Poster 与毕业答辩转化**：围绕已冻结的“问题压力 → 失败模式 → 核心洞察/设计权衡 → 决定性证据 → 边界”五段主线构建 10–15 分钟顶会 Talk / 15–30 分钟硕博毕业答辩逐页剧本与三栏 Poster 视觉流，并把 Kill-Argument 与外审高危问题直接转化为答辩 Q&A 防御卡。
6. 全程使用统一 6 态证据体系（`supplied` / `reported` / `reproduced` / `inferred` / `proposed` / `missing`）；同上下文演练的 Kill-Argument 必须如实声明为“同上下文对抗演练”，不冒充跨模型/独立第三方盲审。

---

## A1 — 方法示例（Past Application）

- **投稿前 Kill-Argument 暴露核心标题过宽**：某篇理论+实证论文常规自审得分不错，但 200 字极限拒稿备忘录直指“主定理依赖无噪声假设而所有实验均在强噪声真实系统上进行，理论与实验割裂”；拆解后判定为 `still_unresolved`，促使作者在提交前收窄摘要/定理表述并补充噪声界实验，避免直接被拒。
- **ICML / OpenReview 严格字数 Rebuttal**：面对 4 位审稿人共 19 条意见与 5000 字符上限，先聚类出 3 个共性核心问题放在共享总回复开头，再逐条核对来源门、承诺门与覆盖门，对尚未跑完的补充实验标为 `needs_user_input` 并暂停输出最终粘贴稿，防止写出虚假数字或未授权承诺。

---

## A2 — 触发场景（Future Trigger）

### 用户会在什么情境下需要这个 skill？

1. 用户的论文已过常规写作与工程检查，在顶会截稿前想做一次“最坏情况 Reviewer 2 200 字致命拒稿攻击”演练，揪出可能被 AC 直接拍死的核心软肋。
2. 用户刚收到 OpenReview / ICML / NeurIPS / HotCRP 外审意见或中文硕博盲审评阅书，需要拆解全部意见、规划策略并撰写严格符合字数、模式与三硬门要求的 Rebuttal 或修改说明。
3. 用户论文已录用或即将毕业答辩，需要把已冻结的论文主线、图表与审稿高危问题整理成会议 Talk、Poster 布局或硕博答辩逐页讲稿与 Q&A 防御卡。

### 语言信号（用户的话里出现这些就应激活）

- 中文：“投稿前帮我模拟一个最狠的 Reviewer 2 写 200 字拒稿攻击，再逐点辩护” / English: "Run a 200-word kill-argument adversarial review and defend point-by-point."
- 中文：“帮我写 ICML/OpenReview Rebuttal（或中文盲审回复），字数上限 5000 字符，严禁乱承诺” / English: "Draft a venue-compliant OpenReview/ICML rebuttal with strict provenance, commitment, and coverage gates."
- 中文：“把这篇定稿论文拆成 15 分钟会议报告 / 毕业答辩逐页讲稿和尖锐 Q&A 备答卡” / English: "Build a conference talk / poster / thesis defense outline and hostile Q&A defense cards."

### 与相邻 skill 的区分

- 与 `cs-latex-citation-and-figure-ops` 的区别：前者管投稿前赛道排篇、LaTeX/Bib 三层引用审计、图表规范与双盲匿名检查；本 skill 管**极限拒稿对抗预演、外审 Rebuttal 三硬门与口头报告/答辩交付**。
- 与 `cs-theory-and-experiment-audit` 的区别：若 Rebuttal 期间补跑了新实验或补写了新推导，须先经理论与实验审计核验原始日志真伪，再作为 `user_confirmed_result` 写入本 skill 的回复。
- 与 `innovation-workload-dual-axis` 的区别：若盲审意见质疑的是大论文“创新不够/工作量不够”且需要重新统筹章节与补强工作项，先走双轴架构诊断；再由本 skill 生成盲审逐条回复与答辩防御卡。
- 与 `academic-stitcher-skill` 的区别：核心基座的 `reviewer-audit` 负责标准 4 视角全面预审与通用返修状态追踪；本 skill 在其之上专攻计科 **200 字单点 Kill-Argument 攻防**、**顶会平台字数/线程模式 Rebuttal 三硬门**与**会议/答辩交付**。

---

## E — 可执行步骤（Execution）

当 skill 被激活后，agent 必须按任务模式严格执行对应检查点与三硬门，严禁跳过规则确认直接生成最终粘贴稿。

### 固定输出契约与检查点

按模式输出对应固定表（Kill-Argument 必填表 1，顶会 Rebuttal/HotCRP/Shepherding 必填表 2a，中文高校盲审修改说明必填表 2b，Talk/Poster/答辩必填表 3）；缺证字段显式填 `missing`，不得删列：

**表 1：Kill-Argument 200 字致命攻击拆解与裁决表（对抗预演必填，最低 6 列）**

| 原子攻击点 ID（K1–K7） | 致命拒稿论点摘录 | 指向的论文主张/假设/实验位置 | 逐点证据辩护与局限 | 裁决状态（`answered_by_current_text`/`partially_answered`/`still_unresolved`） | 最小止血修补动作（改表述 / 补实验 / 收窄范围） |
|---|---|---|---|---|---|

- **表 2a：顶会 Rebuttal / HotCRP / Shepherding 三硬门控制矩阵（顶会外审必填，最低 8 列）**

| 意见 ID（如 R1-Q1 / 共享主题 / Shepherd 强制条款） | 审稿人核心关切与条款级别（强制验收 / 建议） | 有效性判断与回应立场 | 来源门（`paper`/`review`/`user_confirmed_result`/`user_confirmed_derivation`/`future_work`/`missing`） | 承诺门（`already_done`/`approved_for_rebuttal`/`future_work_only`/`unapproved`） | 覆盖门（`answered`/`deferred_intentionally`/`needs_user_input`） | 对应稿件/代码 diff 位置 | 字数/线程分配与草稿要点（HotCRP 短答严控词数） |
|---|---|---|---|---|---|---|---|

- **表 2b：中文硕博《盲审修改说明表》（`thesis_blind_review` 模式必填，最低 8 列）**

| 评审专家编号与意见 ID | 原盲审意见摘录 | 是否采纳与学术理由 | 对应来源门与承诺门状态 | 修改前页码与章节位置 | 修改后页码与具体改动说明（文字/图表/实验/脱敏） | 覆盖门状态（`answered`/`deferred_intentionally`/`needs_user_input`） | 导师审核 / 学位分委会复核状态（`pending`/`approved`） |
|---|---|---|---|---|---|---|---|

**表 3：学术报告 / Poster / 毕业答辩逐页剧本与 Q&A 防御卡（答辩模式必填，最低 6 列）**

| 页次/区块与时长 | 核心传递句（每页 1 句） | 绑定视觉元素（架构图 / 主表 / 消融图 / 失败案例） | 必须守住的证据边界（防口头夸大） | 高频尖锐提问预测 | 证据约束的标准备答要点 |
|---|---|---|---|---|---|

- **🔴 CHECKPOINT — Rebuttal 规则缺失或三硬门阻断**：触发以下任一条件时，先原样输出：`🔴 CHECKPOINT — Rebuttal 定稿已阻断：缺少投稿平台回复模式/字数上限、存在无来源事实或未获作者批准的承诺，或有关键补充实验处于 missing 状态；当前仅输出问题拆解矩阵与待确认清单，禁止输出可直接提交的最终粘贴稿。`

### 执行流程

1. **步骤 1 — 确认模式与硬性外部规则（Rebuttal 必检）**
   - 明确当前执行模式：Kill-Argument 极限预演 / 外审 Rebuttal（`single_document`、`per_reviewer_thread`、`hotcrp_short_response`、`major_revision_shepherding`）/ 中文高校盲审修改说明（`thesis_blind_review`）/ 会议 Talk・Poster・毕业答辩。
   - Rebuttal 模式下必须先确认四项硬规则：① 会议/院校名称、② 回复形态与模式（是否属 HotCRP 短字数无新实验回复、Major Revision/Shepherding 强制条款验收，或高校盲审修改说明表）、③ 字符/词数硬上限、④ 是否允许新实验/新图/修订 PDF；任一缺失则暂停起草粘贴稿并列出最小确认问题。

2. **步骤 2 — 执行对应攻防 / 三硬门矩阵 / 报告构建**
   - **Kill-Argument 模式**：先输出不超过 200–250 字的单段连贯最强拒稿备忘录（不写成零散清单），再拆出 3–7 个原子致命点填入表 1 并如实标明“同上下文对抗演练”。
   - **顶会 Rebuttal / HotCRP / Shepherding 模式**：将全部原始评审意见原子化编号，聚类跨审稿人共享关切，逐条填齐表 2a 并执行来源门、承诺门与覆盖门自检；HotCRP 短回复严格聚焦澄清误读、设计权衡与已有数据定位，不违规承诺新实验；Shepherding 模式把每条强制验收条件绑定具体文本/代码 diff 与实测日志；任何待补数据标 `needs_user_input`。
   - **中文盲审修改说明模式（`thesis_blind_review`）**：逐条填齐表 2b，精准列出评审专家编号、修改前/后页码与章节定位、不采纳项的学术依据及导师/学位分委会复核状态（未复核标 `pending`）；涉及创新/工作量不足质疑时先转交 `innovation-workload-dual-axis` 分轴诊断。
   - **Talk / Poster / 答辩模式**：以已冻结的 Story Spine 和已核验图表为唯一素材填入表 3，并附带至少 5 张高危 Q&A 防御卡（直接吸收 Kill-Argument 或外审最尖锐问题）。

3. **步骤 3 — 字符计数与最终门禁复核**
   - 仅当表 2a/2b 中 `missing` 来源为 0、`unapproved` 承诺为 0、`needs_user_input` 已全部由用户确认且严格落在字符/词数上限内时，才允许输出可直接粘贴的回复文本或终版修改说明；否则停留在策略矩阵与待确认检查点。

### 跨 skill 路由、本地回退与可选外部执行桥接

精确 slug 在当前 runtime 清单可见且 `SKILL.md` 可读时才算可达；转交前展示触发条件、目标 slug、已交接证据、预期返回件与 fallback，等待用户回复 `继续转交 <slug>` 后转交。

| 触发场景 | 精确目标 slug（本套件优先 / 可选外部执行） | 不可达或用户未确认时的本地 fallback |
|---|---|---|
| Rebuttal 新增补充实验或新定理推导，需先核验原始日志与证明严谨性 | `cs-theory-and-experiment-audit` | 留在当前 skill，把未核验结果暂标 `missing` / `needs_user_input`，阻断写入回复 |
| 审稿意见引发稿件大改、`.bib` 更新或双盲/终稿编译检查 | `cs-latex-citation-and-figure-ops` | 留在当前 skill，在表 2a/2b 标注待改文件与行位，禁止标 `already_done` |
| 盲审意见直指“大论文创新或工作量不够”，需先分轴统筹补强 | `innovation-workload-dual-axis` | 留在当前 skill，仅先拆解盲审意见条目，不擅自承诺补模块或量化达标 |
| 需要标准 4 视角全面预审或完整返修就绪状态追踪 | `academic-stitcher-skill`（`reviewer-audit`） | 留在当前 skill，先完成 Kill-Argument 与表 2a/2b 三硬门矩阵 |
| （可选外部执行）需自动生成 Beamer/PPTX/HTML Poster 或独立跨模型多轮抗审 | 外部可达时可选：`kill-argument` / `rebuttal` / `paper-slides` / `paper-poster-html` / `paper-talk` / `slides-polish` | 不依赖外部 skill；本 skill 独立交付攻防报告、三硬门矩阵、合规格回复草稿与逐页剧本 |

---

## B — 边界（Boundary）

### 不要在以下情况使用此 skill

- 论文尚未定稿、仍处于初稿撰写、LaTeX 编译排错或 `.bib` 引用审计阶段；使用 `cs-latex-citation-and-figure-ops` 或 `academic-stitcher-skill`（`section-draft`）。
- 用户要求本 skill 自动运行远程实验、凭预期补写 Rebuttal 补充实验表格，或伪造“已完成修改”；触发硬拒绝。
- 用户尚未决定研究架构或大论文创新/工作量分工；先走 `variable-granularity-abc-research-architecture` 或 `innovation-workload-dual-axis`。
- 用户要求用恭维措辞掩盖硬伤、盲目接受错误审稿要求，或为讨好审稿人强行添加无关自引/他引。

### 常见反例与失败模式

- **空头支票型 Rebuttal**：未经作者确认就写下“我们将在终稿中新增 3 个大型基准并补齐收敛性证明”，事后根本来不及兑现，引发终稿违约或二审拒稿。
- **漏答次要但关键的审稿人问题**：把全部字数花在第一位审稿人的大问题上，忽略了另一位审稿人的提问或边缘澄清要求，导致对方维持低分。
- **突破平台字数或模式违规**：ICML 单文档限 5000 字符却写了 8000 字符，或在严禁外部链接/图片的纯文本 Rebuttal 中插入外部 URL 导致违规。
- **答辩讲稿脱离论文边界口头拔高**：PPT 口头宣称“全面超越现有方法、彻底解决长尾问题”，当场被答辩委员拿论文里的局限或负结果反问卡壳。

### 常见合理化借口与硬约束（Red Flags）

| 常见合理化借口 | 事实与硬约束 |
|---|---|
| “审稿人要求补一个耗时一周的新消融，先在 Rebuttal 里答应终稿会补上再说” | 未经作者明确确认的修改承诺违反承诺门（`unapproved`），必须先请用户确认可行性，否则只能降级为 `future_work_only` 或说明范围边界。 |
| “新实验还在跑，按之前趋势先写个大概提升写进 Rebuttal 草稿抢时间” | 严禁编造未观测结果（违反来源门）；未出结果的条目必须标 `needs_user_input` 并阻断最终粘贴稿。 |
| “审稿人意见很多，挑最严重的 3 条答就行，细节问题略过省字数” | 违反覆盖门；每条原子意见都必须有明确状态（回答、合并说明或诚实说明范围外），不得静默消失。 |
| “先不用管 OpenReview 还是 ICML、也不用管字数限制，直接给我写一版完美回复” | 缺少平台模式（含 HotCRP 短答 / Shepherding / 高校盲审修改说明表）与字数上限会造成结构全线返工；必须先锁规则再定稿。 |
| “HotCRP 只有 500 词且不让补新实验，我顺口承诺终稿一定补上大型集群实验稳住审稿人” | 违反 HotCRP 短回复规则与承诺门；不得空头许诺未批准或平台禁止的新实验，应以已有机制与数据边界精确回应。 |
| “中文盲审修改说明不用写修改前后页码，笼统写‘已在相应章节完善’就行” | 高校学位办与复审专家要求逐条核对修改前后页码与具体改动位置；无精确页码与改动位置禁止标 `already_done`。 |
| “常规 4 视角审稿没说拒稿，肯定稳了，不用做 Kill-Argument” | 平衡式自审常低估单点致命伤；投稿前 200 字极限拒稿演练能提前暴露 AC 级别一票否决风险。 |

### 批判边界与常见盲点

- 本 skill 无法预测真实审稿人的主观偏好、AC 权衡或会议录用率波动，也不保证按三硬门回复后必然录用或盲审全票通过。
- 在单会话同上下文内执行的 Kill-Argument 演练受限于共享上下文盲点，必须诚实披露为“同上下文对抗演练”，不可冒充独立第三方盲审。

### 容易混淆的邻近方法论

- **标准多视角预审（`academic-stitcher-skill` `reviewer-audit`）**做全方位平衡体检；**Kill-Argument（本 skill）**做极限单点拒稿压力测试，二者互补。
- **实验审计（`cs-theory-and-experiment-audit`）**验证补充实验本身的真伪；**Rebuttal 三硬门（本 skill）**约束如何合法、准确、不超限地向审稿人呈现这些已确认证据。

---

## 相关 skills

- composes-with: `cs-latex-citation-and-figure-ops`：投稿前工程门禁通过后由本 skill 执行 Kill-Argument 极限攻防；外审修订落稿后再回接 LaTeX/引用/双盲检查。
- composes-with: `cs-theory-and-experiment-audit`：Rebuttal 期新增的任何补充实验结果或推导，须先经理论与实验审计核验，再作为 `user_confirmed_result` 写入回复。
- composes-with: `innovation-workload-dual-axis`：中文硕博盲审涉及创新与工作量质疑时，先由双轴架构厘清缺口与去重边界，再由本 skill 生成盲审回复与答辩防御卡。
- composes-with: `academic-stitcher-skill`：与核心基座的 `reviewer-audit` 互补协同，并可把答辩/Rebuttal 中被压实的新边界回流更新到 `story-architecture` 与 `section-draft`。
