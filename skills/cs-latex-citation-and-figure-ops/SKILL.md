---
name: cs-latex-citation-and-figure-ops
description: |
  当用户需要按计科三大赛道（AI/ML 顶会、CS Systems/网络/安全/软工顶会、中文硕博开题/中期/大论文）规划篇幅骨架、制定架构图/实验图规范、核查顶会 Checklist/LLM 披露/安全威胁模型/软工 Threats to Validity/Artifact Evaluation/GB/T 7714 规范、执行三层引用审计，或在定稿提交前运行 LaTeX/Bib/数字防漂移/双盲匿名（含中文盲审脱敏）机械检查时调用；输出赛道结构预算表、三层引用审计台账与投稿前门禁检查表。不用于立项查新、实验跑完后的代码防泄漏与首次 Result-to-Claim 裁决，或 Rebuttal 撰稿。触发词：LaTeX、BibTeX、引用审计、citation audit、OSDI、NeurIPS、ICML、S&P、ICSE、figure spec、双盲匿名、GB/T 7714、大论文格式、Checklist、Artifact Evaluation。
metadata:
  tags: [cs-research, latex, citation-audit, figure-spec, double-blind, systems-ml-thesis]
  related_skills:
    - slug: cs-theory-and-experiment-audit
      relation: depends-on
    - slug: cs-rebuttal-and-defense-suite
      relation: composes-with
    - slug: innovation-workload-dual-axis
      relation: composes-with
    - slug: academic-stitcher-skill
      relation: composes-with
---

# 计科三赛道写作模板、LaTeX/Bib 三层引用审计与图表双盲运维

## R — 问题识别（Reading）

这个 skill 打通计科论文从“冻结真实结果”到“可提交定稿 PDF/LaTeX 包”的工程最后一公里。它同时覆盖 **AI/ML/CV/NLP 顶会**、**CS Systems/网络/安全/软工顶会**与**中文硕博学位大论文**三大赛道，用结构化篇幅蓝图、确定性图表规范、三层引用防错引审计以及零依赖机械检查脚本（引用/数字/双盲匿名）把低级拒稿雷区清零。

---

## I — 方法论骨架（Interpretation）

1. **三大计科赛道结构与合规门禁分治（拒绝一刀切模板）**：
   - **AI/ML/CV/NLP 顶会（NeurIPS / ICML / ICLR / CVPR / ACL，8–9 页主体）**：问题与失效模式 → 方法机制与形式化 → 同协议主对比表 + 关键消融 + 鲁棒性/效率代价 → 强制合规尾节：**NeurIPS Paper Checklist / ACL Responsible NLP Checklist**（逐项附正文定位，严禁漏填或虚勾 `[Yes]`）、**ICLR/ICML/ACL LLM 使用披露声明（LLM Usage Disclosure）**、**ACL 强制独立 Limitations 节**与 **Ethics / Broader Impact / IRB / 数据集许可与 PII 声明**（超参、完整推导与扩展结果规范落入 Appendix）。
   - **CS Systems / 网络 / 安全 / 软工顶会（OSDI / SOSP / ASPLOS / SIGCOMM / S&P / ICSE，10–12 页主体）**：Abstract 5 句铁律（不得使用正文才定义的生造术语）→ Intro（1.5–2p：Problem → Gap → Key Insight → 带章节定位的可测贡献）→ Background & Motivation（1–1.5p：先定义后使用 + 实测观测 O1–O3）→ **安全赛道强制增设 Threat Model（攻击者能力/TCB 信任边界/安全假设与保证）与 Security Analysis，及 Responsible Disclosure / 实网测量伦理** → Design（3–4p：总体架构图 + **每个核心设计抉择必须讨论替代方案与权衡**）→ Implementation（0.5–1p：语言、LOC 与关键工程抉择）→ Evaluation（3–4p：Setup + Micro/Macro 基准互证与端到端 + 消融 + 可扩展性/尾延迟；贯彻**三段式陈述法则**：段首 Hypothesis、段尾 Conclusion、自包含 Caption）→ **软工赛道（ICSE/FSE）强制增设 Threats to Validity（内部/外部/构念/结论效度）** → Related Work（1p）→ Conclusion（0.5p）；涉及 **ACM/USENIX Artifact Evaluation（AE）** 时须同步核查 `Available` / `Functional` / `Reproducible` 准备项（Artifact Appendix、容器/一键 kick-the-tires 脚本、主张—脚本映射表、硬件/内核依赖与 DOI 归档）。
   - **中文硕博学位大论文（严格区分开题 / 中期 / 盲审定稿 / 归档终稿）**：
     - **开题报告**：选题依据与意义 → 国内外研究现状按脉络评述 → 研究内容与拟解决的关键科学/技术问题 → 研究方案与技术路线图 → 可行性分析与预期创新点 → 进度安排与已具备算力/数据条件 → 参考文献。
     - **中期考核**：对照开题计划的已完成进展 → 阶段性实验/工程成果 → 遇阻与路线调整方案 → 后续倒排计划。
     - **盲审定稿与归档终稿**：中英文摘要与关键词语义及量化指标一致 → 符号与缩略语对照表 → 绪论 → 理论/技术基础 → 2–3 个围绕统一主线递进的研究章（严禁无主线小论文拼贴；跨章符号及 `图 3-1`/`表 4-2`/`式 (3-5)` 编号严格连续）→ 总结与展望 → 严格遵循 **`GB/T 7714-2015`** 参考文献国家标准（中英文双语文献、`[J]/[C]/[D]/[M]/[EB/OL]` 文献类型标识、“等/et al.”截断、标点规范）与本人已发表小论文查重/自引归属披露。**盲审送审稿必须执行中文盲审专属脱敏**（作者姓名/学号/导师姓名/学院校名页眉/致谢整节隐去/攻读学位期间发表论文专利与基金项目列表脱敏/PDF 元数据与截图水印），仅答辩后归档终稿才按非匿名模式处理。
2. **三层引用防幻觉审计（Citation Audit）**：只检查 `.bib` 格式远远不够，每条被 `\cite` 的文献必须过三层关——① **存在性**（arXiv ID / DOI / 官方会议录真实存在）、② **元数据准确性**（作者顺序、年份、已中顶会须替换过时 arXiv 预印本、标题无版本漂移；中文大论文另核 `GB/T 7714-2015` 标识与中英文格式）、③ **引文语境适配性**（被引论文的真实结论确实支持你引用它那句话的主张，拦截“真实论文但反向错引”）；返修或冻结参考文献时支持 `soft-only` 模式（不动 `.bib`，仅修订正文引用措辞）。
3. **确定性图表规范（Figure & Table Spec）**：坚持“一图一主张”；系统/安全架构图先明确数据流/控制流/信任边界（TCB）与图例；实验图优先矢量格式（PDF/SVG）、色盲友好配色、标明坐标单位/误差棒/指标优劣方向（↑/↓）与基线参照；图注独立可读，正文负责解读机制与异常点而非机械朗读图表数字。
4. **机械门禁先于人眼自查（同装核心脚本优先，不可用则显式降级）**：投稿/送盲审前优先运行核心包 `<CORE_SKILL_DIR>/scripts/` 下的 3 个零依赖 Python 标准库脚本——`audit_latex_citations.py`（未定义 `\cite`/`\ref`、重复 key、占位条目）、`verify_paper_numbers.py`（终稿正文数字 ↔ 原始日志防漂移复核）、`check_submission_anonymity.py`（顶会双盲宏/元数据/作者/机构/邮箱/ORCID/个人仓库 URL/致谢/中文盲审信息/本地路径/密钥/`TODO`/`[missing:` 残留扫描）；若单装本 skill 未同装核心包或无 Python 环境，必须标 `not_run` 并执行手动降级核验清单，绝不伪称机械通过。
5. **严禁破坏 LaTeX 源码与编译完整性**：改稿遵循最小局部修改，保护宏定义、跨文件 `\label`/`\ref`、表格列对齐与模板合规（不得私改页边距、字号或行距以塞页数）。
6. 全程使用统一 6 态证据体系（`supplied` / `reported` / `reproduced` / `inferred` / `proposed` / `missing`）；无联网检索条件时禁止凭记忆“核实”文献 DOI/年份，必须标 `missing/待联网核验`。

---

## A1 — 方法示例（Past Application）

- **Systems 顶会（OSDI/SOSP）结构与三段式评测重构**：原草稿把背景和设计混写、Design 只讲最终方案不讨论替代设计、Evaluation 仅贴折线图无假设与图注结论；按 12 页蓝图拆出 O1–O3 动机观测、为每个设计模块补齐替代方案权衡，并对每组实验图落实 Hypothesis–Conclusion–Caption 三段式规范。
- **NeurIPS 双盲投稿前机械门禁拦截**：运行 `audit_latex_citations.py` 与 `check_submission_anonymity.py`，当场拦住 1 处未定义 `\cite`、2 处未替换的旧 arXiv 年份、致谢章节未注释、正文残留个人 GitHub 链接与 1 处 `[missing: runtime]` 占位符，避免桌面拒稿（Desk Reject）。

---

## A2 — 触发场景（Future Trigger）

### 用户会在什么情境下需要这个 skill？

1. 用户准备把已核验的研究成果写成 NeurIPS/ICML/ICLR/CVPR/ACL、OSDI/SOSP/ASPLOS/SIGCOMM/S&P/ICSE 或中文硕博学位大论文，需要按目标赛道制定精确篇幅预算、段落蓝图与 LaTeX 文件结构。
2. 用户完成了 LaTeX 初稿和 `.bib` 文件，想在投稿或盲审前做三层引用防幻觉审计（查假引用、元数据错配、过时 arXiv 与反向错引）和跨文件 `\cite`/`\ref` 核对。
3. 用户需要为方法架构图或实验对比图输出确定性设计规范（Figure Spec），或在双盲投稿前执行匿名化、占位符、致谢与本地路径泄漏全面体检。

### 语言信号（用户的话里出现这些就应激活）

- 中文：“帮我按 OSDI/NeurIPS/中文博士大论文规范规划这篇论文的篇幅和各节骨架” / English: "Plan section page budgets and blueprint for an OSDI/NeurIPS/CS thesis manuscript."
- 中文：“投稿前帮我审计 LaTeX 的所有引用、.bib 元数据和上下文有没有错引” / English: "Run a three-layer citation audit and check all LaTeX citations and labels."
- 中文：“帮我做双盲投稿匿名检查、占位符扫描和架构图/实验图规范” / English: "Check double-blind anonymity leaks and specify publication-grade figures before submission."

### 与相邻 skill 的区分

- 与 `cs-theory-and-experiment-audit` 的区别（数值溯源排他边界）：理论与实验审计在**写正文前（`CS6`）**负责证明核验、评测代码防泄漏/公平对比与首次 `Result-to-Claim` 日志裁决；本 skill 在**定稿提交前（`CS8`）**管赛道结构排篇、合规清单、LaTeX/Bib 三层引用、图表规范、双盲门禁与终稿数字防漂移复核（发现正文数字偏离原始日志须回流 `cs-theory-and-experiment-audit` 重裁）。
- 与 `cs-rebuttal-and-defense-suite` 的区别：本 skill 负责投稿/送盲审前稿件工程与合规/匿名门禁；Rebuttal 与答辩 skill 负责极限拒稿对抗预演、收到外审/盲审意见后的回复（含高校《盲审修改说明表》）及答辩讲稿。
- 与 `innovation-workload-dual-axis` 的区别（中文大论文与盲审排他边界）：中文大论文若尚在诊断“创新够不够、工作量够不够、两篇重叠小论文如何去重”，先走双轴架构；边界冻结后由本 skill 落实开题/中期/大论文结构骨架、`GB/T 7714-2015` 参考文献、跨章编号一致性与盲审送审脱敏体检。
- 与 `academic-stitcher-skill` 的区别：本 skill 专攻计科赛道结构、LaTeX/Bib/图表与双盲工程门禁；逐段起草（`section-draft`）、句法与证据校准润色（`nature-polish`）及跨轮次一致性审计（`references/manuscript-control.md`）由核心基座协同完成。

---

## E — 可执行步骤（Execution）

当 skill 被激活后，agent 必须先锁目标赛道与投稿规则（含双盲/单盲、页数限制、模板约束），再按顺序执行结构、引用、图表与机械门禁。

### 固定输出契约与检查点

按任务类型输出对应固定表（结构规划必填表 1，引用审计必填表 2，图表/投稿前体检必填表 3，全审则三表齐全）；缺证字段显式填 `missing`，不得删列：

**表 1：计科赛道结构与篇幅预算规划表（最低 6 列）**

| 赛道（AI/ML 顶会 / Systems·网络·安全·软工顶会 / 中文开题·中期·大论文）与章节 | 篇幅预算（页/字） | 核心论证与赛道必填项（替代权衡 / 三段式法则 / Threat Model / Threats to Validity / Checklist·LLM披露·Limitations / GB/T 7714） | 绑定图表 / 表格编号 | 依赖的已核验主张与证据状态 | 风险提示与合规门（防模板篡改 / 防小论文拼贴 / AE 徽章准备） |
|---|---|---|---|---|---|

**表 2：三层引用防幻觉审计台账（引用审计必填，最低 7 列）**

| BibTeX Key | 正文引用位置（文件:行） | 存在性核验（DOI/arXiv/官方录） | 元数据与格式核验（作者/年份/顶会版本/`GB/T 7714`） | 引文语境核验（是否支持该句主张） | 判定（`KEEP`/`FIX`/`REPLACE`/`REMOVE`/`missing`） | 最小修改动作（`soft-only` 时仅改正文） |
|---|---|---|---|---|---|---|

**表 3：图表规范、赛道合规与双盲匿名 / 编译门禁检查表（最低 6 列）**

| 检查类别（架构图 / 实验图 / LaTeX 引用与标签 / 数字防漂移 / 双盲与中文盲审脱敏 / Checklist·LLM披露·Ethics·AE / `GB/T 7714` 与模板占位符） | 检查对象或运行命令 | 发现项与定位 | 阻断等级（`pass` / `warning` / `blocker` / `not_run`） | 证据状态 | 最小修复动作与复核条件 |
|---|---|---|---|---|---|

- **🔴 CHECKPOINT — 投稿与送审工程阻断**：触发以下任一条件时，先原样输出：`🔴 CHECKPOINT — 投稿/送盲审工程门禁已阻断：检测到篡改官方模板版式、缺失赛道强制合规项（Checklist/LLM 披露/Limitations/Threat Model/Threats to Validity/GB/T 7714）、未定义引用/标签、疑似幻觉或反向错引、双盲或中文盲审脱敏泄漏、未清除占位符或数字与日志不一致；当前禁止标记 ready_to_submit，须先逐项修复并重跑核验。`

### 执行流程

1. **步骤 1 — 锁定赛道规范、页限、合规项与匿名模式**
   - 明确目标会议/期刊或学位院校阶段（AI/ML / Systems·安全·软工 / 中文开题·中期·盲审定稿·归档终稿）、页数上限、单盲/双盲模式、Checklist/LLM 使用披露/Limitations/Artifact Evaluation 强制要求；未提供最新官方 CFP 或院校规范时标 `missing`，严禁凭旧年份记忆拍板。
   - 按目标赛道输出表 1 结构与篇幅蓝图（AI/ML 检查 Checklist+LLM 披露+Limitations+Ethics；Systems 检查替代方案权衡+Implementation+三段式评测+AE；安全增设 Threat Model/Responsible Disclosure；软工增设 Threats to Validity；中文大论文区分开题/中期/盲审定稿并检查单主线+跨章编号+`GB/T 7714-2015`）。

2. **步骤 2 — 运行确定性机械门禁脚本（需同装 `academic-stitcher-skill` + Python 3.8+ 标准库）**
   - 先按当前运行时解析 `<CORE_SKILL_DIR>`：Codex 为 `~/.codex/skills/academic-stitcher-skill`（Windows：`%USERPROFILE%\.codex\skills\academic-stitcher-skill`）、Antigravity/Agents 为 `~/.agents/skills/academic-stitcher-skill`、Claude Code 为 `~/.claude/skills/academic-stitcher-skill`、仓库检出目录为 `./skills/academic-stitcher-skill`。
   - 当 `<CORE_SKILL_DIR>/scripts/` 与本地 Python 可达时，执行以下 3 个零依赖脚本并将真实结果写入表 3（未执行则诚实标 `not_run`）：
     - 引用与标签检查：`python3 -B <CORE_SKILL_DIR>/scripts/audit_latex_citations.py <paper_dir> --include-uncited --json`
     - 终稿数字防漂移复核：`python3 -B <CORE_SKILL_DIR>/scripts/verify_paper_numbers.py --root <project_root> --claims <claims.json> --json`
     - **双盲投稿（含 AI/ML·Systems 顶会双盲与中文硕博大论文盲审送审稿）**：`python3 -B <CORE_SKILL_DIR>/scripts/check_submission_anonymity.py <paper_dir> --json`（**严禁在盲审送审稿加 `--camera-ready`**！）
     - **仅限顶会录用终稿（Camera-Ready）或大论文答辩后非匿名归档终稿**：`python3 -B <CORE_SKILL_DIR>/scripts/check_submission_anonymity.py <paper_dir> --camera-ready --json`
   - **无脚本降级手动核验清单**：若仅单装本 skill 未同装 `academic-stitcher-skill` 或本地无 Python，表 3 机械门禁列必须标 `not_run`（不得伪称 `pass`），并执行手动降级检查：① 逐文件搜索 `\cite`/`\ref`/`\label` 对照 `.bib` 与重复 key；② 人工抽检主表核心数字与原始结果文件一致；③ 逐项手查顶会去匿名宏（`[final]`/`\iclrfinalcopy`/`\cvprfinalcopy`/`[accepted]`/`acmart`）、`\hypersetup`、致谢、个人仓库/邮箱/ORCID、本机路径、密钥与 `TODO`/`[missing:` 占位符；④ 中文盲审额外手查作者/学号/导师/校名页眉/致谢/攻读学位期间发表成果与基金号脱敏；⑤ 标注须在同装核心包后补跑机械校验。

3. **步骤 3 — 三层引用语义核查、赛道合规与确定性图表规范输出**
   - 对机械脚本（或手动清点）抽出的引用条目逐项完成存在性、元数据/格式（含 `GB/T 7714-2015`）与引文语境三层核查，填齐表 2（无联网检索能力时，存在性与最新顶会元数据标 `missing/待联网核验`，严禁凭记忆伪造 DOI 或会议年份）。
   - 逐项核对赛道强制合规清单（NeurIPS/ACL Checklist、LLM 使用披露、Limitations/IRB/PII、Security Threat Model/Responsible Disclosure、SE Threats to Validity、ACM/USENIX AE `Available/Functional/Reproducible` 清单、中文大论文中英文摘要一致与盲审脱敏）并输出确定性图表规范，汇总剩余 `blocker` 项与下一检查点。

### 跨 skill 路由、本地回退与可选外部执行桥接

精确 slug 在当前 runtime 清单可见且 `SKILL.md` 可读时才算可达；转交前展示触发条件、目标 slug、已交接证据、预期返回件与 fallback，等待用户回复 `继续转交 <slug>` 后转交。

| 触发场景 | 精确目标 slug（本套件优先 / 可选外部执行） | 不可达或用户未确认时的本地 fallback |
|---|---|---|
| 正文数字与实验日志不一致，或需要回查实验代码/定理证明 | `cs-theory-and-experiment-audit` | 留在当前 skill，先把冲突数字标为 `blocker` 并在表 3 阻断提交 |
| 稿件工程门禁通过，需在投稿前做 Kill-Argument 极限拒稿演练或写 Rebuttal | `cs-rebuttal-and-defense-suite` | 留在当前 skill，交付已通过工程门禁的稿件清单与待审稿风险 |
| 需要逐节起草正文、结构润色或执行多轮次术语/一致性控制 | `academic-stitcher-skill`（`section-draft` / `nature-polish` + `references/manuscript-control.md`） | 留在当前 skill，仅输出赛道蓝图、引用台账与图表规范，不直接大段补写缺证正文 |
| （可选外部执行）需自动 LaTeX 编译排错、绘图代码生成、Overleaf 同步或跨模型联网引文深审 | 外部可达时可选：`writing-systems-papers` / `ml-paper-writing` / `citation-audit` / `paper-claim-audit` / `figure-spec` / `paper-figure` / `paper-write` / `paper-compile` / `overleaf-sync` | 不依赖外部 skill；本 skill 结合 `<CORE_SKILL_DIR>/scripts/` 配套 3 个确定性 Python 脚本（或上述无脚本手动降级清单）独立完成全量工程门禁 |

---

## B — 边界（Boundary）

### 不要在以下情况使用此 skill

- 用户的实验尚未核查代码诚实度或数字溯源，要求先把未证实结果排进漂亮的 LaTeX 表格；先走 `cs-theory-and-experiment-audit`。
- 用户核心诉求是分析外审意见、控制 OpenReview Rebuttal 字数或准备答辩讲稿；使用 `cs-rebuttal-and-defense-suite`。
- 用户要求“调小行距/页边距/字体把 11 页硬塞进 9 页”或“隐瞒个人致谢/仓库检查直接标通过”；触发硬拒绝。
- 用户要求在离线无检索环境下凭记忆补全缺失论文的完整 BibTeX（DOI/页码/作者列表）；禁止编造，仅允许标 `[unverified]`/`missing`。

### 常见反例与失败模式

- **反向错引（Wrong-Context Citation）**：引用的论文真实存在、BibTeX 字段也全对，但原论文主张恰恰与你句子里声称的观点相反，或原论文从未做过你归功于它的设定。
- **过时 arXiv 预印本污染参考文献**：已被 CVPR/ICML/OSDI 正式录用两年的论文仍引用早期 arXiv 版本，或把 v1/v3 改动后的标题混在一起。
- **双盲投稿与中文盲审桌面拒稿（Desk Reject / 盲审退回）**：忘记注释 `\acknowledgments`/`\iclrfinalcopy`/`[final]`、正文贴了带个人用户名的 GitHub 链接、中文盲审送审稿未隐去导师/学号/致谢/在读发表成果中的作者名与基金号（误按 `--camera-ready` 放行）、图表或代码残留本机路径，或残留 `\todo{}` 批注。
- **跳过顶会强制合规声明**：NeurIPS/ACL Checklist 留空或虚填 `[Yes]`、隐瞒 ICLR/ICML/ACL 要求披露的 LLM 辅助使用、ACL 缺失独立 Limitations 节、安全论文无 Threat Model/Responsible Disclosure、软工论文无 Threats to Validity、中文大论文违反 `GB/T 7714-2015`。
- **违规压缩模板版式**：私改 `\vspace` 负值、缩小图注字号或修改官方 `.sty` 边距以强行过页限，极易被程序委员会直接 Desk Reject。
- **Systems 论文写成纯说明书**：Design 章节只罗列组件长什么样，完全不解释“为什么选 A 不选 B”的替代方案权衡，也不给尾延迟、Micro/Macro 基准分解与 Artifact 复现准备。

### 常见合理化借口与硬约束（Red Flags）

| 常见合理化借口 | 事实与硬约束 |
|---|---|
| “LaTeX 能编译出 PDF 且没有红字报错，说明投稿包已经没问题了” | 编译通过不查反向错引、不查双盲/中文盲审泄漏、不查 Checklist/LLM 披露、不查数字与日志不符；必须跑全机械门禁（或手动降级清单）与三层引用审计。 |
| “中文大论文反正都要写作者和导师，直接加 `--camera-ready` 跳过匿名检查就行” | **严重违规隐患**：中文硕博大论文**盲审送审稿**必须严格双盲脱敏（含作者/学号/导师/校名页眉/致谢/在读成果与基金号）；仅答辩后归档终稿才可用 `--camera-ready`。 |
| “NeurIPS Checklist 全部勾 `[Yes]` 省事，LLM 润色也不写披露免得审稿人有偏见” | 虚填 Checklist 或违反顶会 LLM 使用披露政策属 Desk Reject / 伦理违规红线；必须逐项对照真实正文位置与当期 CFP 政策如实填写。 |
| “页数超了半页，把图间距和页边距用负 `\vspace` 压一下就行” | 篡改官方模板版式属 Desk Reject 高危违规；必须靠精简冗余文字、合理拆分 SI/Appendix 与删去重复图注解决。 |
| “这条 BibTeX 我记得很清楚，先直接补上作者年份和页码吧” | 凭记忆补写文献元数据极易幻觉；未查一手源（DBLP/arXiv/DOI）一律标 `[unverified]`。 |
| “致谢和 GitHub 链接放在末尾很小一行，审稿人不会注意的” | 双盲投稿中任何可识别身份线索均为硬阻断，必须移除或替换为匿名托管链接。 |
| “图里已经有完整数字了，正文再把每个柱子的数按顺序抄一遍显得充实” | 正文机械复述图表属于冗余噪声；正文应提炼机制规律、关键对比差与异常边界。 |

### 批判边界与常见盲点

- 会议页限、匿名细则（如双盲是否允许公开非匿名 arXiv、是否强制提交 Checklist/Artifact Evaluation）与高校学位论文排版规范每年均可能调整；执行时必须以当期官方 CFP 或学校最新格式文件为准。
- 机械脚本针对源码层（`.tex`/`.bib`/`.md`/`.py`）扫描；若已生成最终 PDF，还需额外检查 PDF 文档属性（Author/Creator 元数据）与嵌入图片内部是否含水印或作者路径。

### 容易混淆的邻近方法论

- **实验与证明审计（`cs-theory-and-experiment-audit`）**保障“内容真不真”；**本 skill** 保障“赛道结构、引用、图表与投稿包合不合规”。
- **结构润色（`academic-stitcher-skill` `nature-polish`）**侧重已有段落的清晰度与主张强度校准；**本 skill** 侧重计科顶会/大论文工程骨架、LaTeX/Bib 三层审计与匿名门禁。

---

## 相关 skills

- depends-on: `cs-theory-and-experiment-audit`：须先通过理论推导核验、实验代码防泄漏与 `result-to-claim` 数值溯源，再将核实后的结果排入正式稿件。
- composes-with: `cs-rebuttal-and-defense-suite`：投稿前工程门禁通过后，可交由对抗抗审模块执行 Kill-Argument 极限攻防预演；外审返回后进入 Rebuttal 三硬门与答辩准备。
- composes-with: `innovation-workload-dual-axis`：中文硕博学位大论文在通过双轴去重与工作量确认后，由本 skill 落实跨章编号、排版规范与盲审体检。
- composes-with: `academic-stitcher-skill`：本 skill 提供赛道蓝图与工程门禁，与核心基座的 `section-draft`、`nature-polish` 及 `references/manuscript-control.md` 协同完成高质量定稿。
