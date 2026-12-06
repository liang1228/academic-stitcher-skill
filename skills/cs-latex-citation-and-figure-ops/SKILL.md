---
name: cs-latex-citation-and-figure-ops
description: |
  当用户需要按计科三大赛道（AI/ML 顶会、CS Systems/网络/安全/软工顶会、中文硕博学位大论文）规划论文篇幅与章节骨架、制定确定性架构图/实验图规范、执行三层引用防幻觉审计（存在性/元数据/引文语境），或运行 LaTeX/Bib/数字溯源/双盲匿名投稿前机械检查时调用；输出赛道结构预算表、三层引用审计台账与投稿前门禁检查表。不用于立项查新、实验代码防泄漏或 Rebuttal 回复。触发词：LaTeX、BibTeX、引用审计、citation audit、OSDI、NeurIPS、ICML、架构图规范、figure spec、双盲匿名、投稿前检查、大论文格式。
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

1. **三大计科赛道结构分治（拒绝一刀切模板）**：
   - **AI/ML/CV/NLP 顶会（NeurIPS / ICML / ICLR / CVPR / ACL，8–9 页主体）**：问题与失效模式 → 方法机制与形式化 → 同协议主对比表 + 关键消融 + 鲁棒性/效率代价 → 局限性与伦理/Checklist（超参、完整推导与扩展结果规范落入 Appendix）。
   - **CS Systems / 网络 / 安全 / 软工顶会（OSDI / SOSP / ASPLOS / SIGCOMM / S&P / ICSE，10–12 页主体）**：Abstract 5 句铁律（不得使用正文才定义的生造术语）→ Intro（1.5–2p：Problem → Gap → Key Insight → 带章节定位的可测贡献）→ Background & Motivation（1–1.5p：先定义后使用 + 生产/实测观测 O1–O3）→ Design（3–4p：先画总体架构图；**每个核心设计抉择必须讨论替代方案与权衡**）→ Implementation（0.5–1p：语言、LOC 与关键工程抉择）→ Evaluation（3–4p：Setup + 端到端 + 消融 + 可扩展性/尾延迟；贯彻**三段式陈述法则**：段首假设 Hypothesis、段尾结论 Conclusion、图注自包含 Caption）→ Related Work（1p 按方法论显式对比）→ Conclusion（0.5p）。
   - **中文硕博学位大论文（开题 / 中期 / 盲审定稿）**：绪论（研究背景、国内外现状按脉络归类、核心问题、全文单主线与章节安排）→ 理论/技术基础 → 2–3 个围绕统一核心问题递进的研究章（严禁无主线小论文简单拼贴；跨章符号、图表与公式编号严格连续）→ 总结与展望；制度/排版格式以所在学校最新正式规范为准。
2. **三层引用防幻觉审计（Citation Audit）**：只检查 `.bib` 格式远远不够，每条被 `\cite` 的文献必须过三层关——① **存在性**（arXiv ID / DOI / 官方会议录真实存在）、② **元数据准确性**（作者顺序、年份、已中顶会须替换过时 arXiv 预印本、标题无版本漂移）、③ **引文语境适配性**（被引论文的真实结论确实支持你引用它那句话的主张，拦截“真实论文但反向错引”）；返修或冻结参考文献时支持 `soft-only` 模式（不动 `.bib`，仅修订正文引用措辞）。
3. **确定性图表规范（Figure & Table Spec）**：坚持“一图一主张”；系统架构图先明确数据流/控制流/信任边界与图例；实验图优先矢量格式（PDF/SVG）、色盲友好配色、标明坐标单位/误差棒/指标优劣方向（↑/↓）与基线参照；图注独立可读，正文负责解读机制与异常点而非机械朗读图表数字。
4. **机械门禁先于人眼自查**：投稿/送盲审前必须运行核心包内置的 3 个确定性检查脚本——`audit_latex_citations.py`（未定义 `\cite`/`\ref`、重复 key、占位条目）、`verify_paper_numbers.py`（正文数字 ↔ 原始日志对账）、`check_submission_anonymity.py`（双盲作者/机构/邮箱/ORCID/个人仓库 URL/致谢/本地路径/`TODO`/`[missing:` 残留扫描）。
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

- 与 `cs-theory-and-experiment-audit` 的区别：理论与实验审计先确认“公式对不对、实验代码有没有泄漏、数字是否真实存在”；本 skill 在内容真实性冻结后，管**赛道结构排篇、LaTeX/Bib 三层引用审计、图表工程与双盲投稿门禁**。
- 与 `cs-rebuttal-and-defense-suite` 的区别：本 skill 负责投稿前稿件工程与编译/匿名门禁；Rebuttal 与答辩 skill 负责极限拒稿对抗预演、收到外审意见后的三硬门回复及答辩讲稿。
- 与 `innovation-workload-dual-axis` 的区别：中文大论文若尚在诊断“创新够不够、工作量够不够、两篇重叠小论文怎么去重”，先走双轴架构；边界冻结后由本 skill 落实大论文跨章骨架、编号一致性与送审体检。
- 与 `academic-stitcher-skill` 的区别：本 skill 专攻计科赛道结构、LaTeX/Bib/图表与双盲工程门禁；逐段起草（`section-draft`）、句法与证据校准润色（`nature-polish`）及跨轮次一致性审计（`references/manuscript-control.md`）由核心基座协同完成。

---

## E — 可执行步骤（Execution）

当 skill 被激活后，agent 必须先锁目标赛道与投稿规则（含双盲/单盲、页数限制、模板约束），再按顺序执行结构、引用、图表与机械门禁。

### 固定输出契约与检查点

按任务类型输出对应固定表（结构规划必填表 1，引用审计必填表 2，图表/投稿前体检必填表 3，全审则三表齐全）；缺证字段显式填 `missing`，不得删列：

**表 1：计科赛道结构与篇幅预算规划表（最低 6 列）**

| 赛道（AI/ML 顶会 / Systems 顶会 / 中文大论文）与章节 | 篇幅预算（页/字） | 核心论证任务（含关键设计抉择或三段式法则要求） | 绑定图表 / 表格编号 | 依赖的已核验主张与证据状态 | 风险提示与合规门（防模板篡改 / 防小论文拼贴） |
|---|---|---|---|---|---|

**表 2：三层引用防幻觉审计台账（引用审计必填，最低 7 列）**

| BibTeX Key | 正文引用位置（文件:行） | 存在性核验（DOI/arXiv/官方录） | 元数据核验（作者/年份/顶会版本） | 引文语境核验（是否支持该句主张） | 判定（`KEEP`/`FIX`/`REPLACE`/`REMOVE`/`missing`） | 最小修改动作（`soft-only` 时仅改正文） |
|---|---|---|---|---|---|---|

**表 3：图表规范与双盲匿名 / 编译门禁检查表（最低 6 列）**

| 检查类别（架构图 / 实验图 / LaTeX 引用与标签 / 数字溯源 / 双盲匿名 / 模板与占位符） | 检查对象或运行命令 | 发现项与定位 | 阻断等级（`pass` / `warning` / `blocker` / `not_run`） | 证据状态 | 最小修复动作与复核条件 |
|---|---|---|---|---|---|

- **🔴 CHECKPOINT — 投稿与送审工程阻断**：触发以下任一条件时，先原样输出：`🔴 CHECKPOINT — 投稿/送盲审工程门禁已阻断：检测到篡改官方模板版式、未定义引用/标签、疑似幻觉或反向错引、双盲匿名信息泄漏、未清除占位符或数字与日志不一致；当前禁止标记 ready_to_submit，须先逐项修复并重跑机械校验。`

### 执行流程

1. **步骤 1 — 锁定赛道规范、页限与匿名模式**
   - 明确目标会议/期刊或学位院校规范（页数上限、单盲/双盲、是否允许附录/补充材料、参考文献是否计入页限）；未提供最新官方 CFP/院校模板时标 `missing`，严禁凭旧年份记忆拍板页限。
   - 按目标赛道输出表 1 结构与篇幅蓝图（Systems 赛道强制检查“替代方案讨论 + Implementation + 三段式评测陈述”；大论文赛道强制检查“单主线串联 + 跨章符号/编号连续”）。

2. **步骤 2 — 运行确定性机械门禁脚本（优先代码核验）**
   - 在本地环境可用时，按需执行核心包内置的 3 个零依赖脚本，并将真实输出写入表 3（未执行则诚实标 `not_run`）：
     - 引用与标签检查：`python skills/academic-stitcher-skill/scripts/audit_latex_citations.py <paper_dir> --include-uncited --json`
     - 数字溯源检查：`python skills/academic-stitcher-skill/scripts/verify_paper_numbers.py --root <project_root> --claims <claims.json> --json`
     - 双盲匿名与占位符检查：`python skills/academic-stitcher-skill/scripts/check_submission_anonymity.py <paper_dir> --json`（终稿/大论文非匿名模式加 `--camera-ready`）

3. **步骤 3 — 三层引用语义核查与确定性图表规范输出**
   - 对机械脚本抽出的引用条目逐项完成存在性、元数据与引文语境三层核查，填齐表 2（无联网检索能力时，存在性与最新顶会元数据标 `missing/待联网核验`，严禁凭记忆伪造 DOI 或会议年份）。
   - 为每张核心图/表输出确定性规范（主张、数据来源、坐标/图例/误差棒/优劣箭头、矢量格式与自包含图注），汇总剩余 `blocker` 项与下一检查点。

### 跨 skill 路由、本地回退与可选外部执行桥接

精确 slug 在当前 runtime 清单可见且 `SKILL.md` 可读时才算可达；转交前展示触发条件、目标 slug、已交接证据、预期返回件与 fallback，等待用户回复 `继续转交 <slug>` 后转交。

| 触发场景 | 精确目标 slug（本套件优先 / 可选外部执行） | 不可达或用户未确认时的本地 fallback |
|---|---|---|
| 正文数字与实验日志不一致，或需要回查实验代码/定理证明 | `cs-theory-and-experiment-audit` | 留在当前 skill，先把冲突数字标为 `blocker` 并在表 3 阻断提交 |
| 稿件工程门禁通过，需在投稿前做 Kill-Argument 极限拒稿演练或写 Rebuttal | `cs-rebuttal-and-defense-suite` | 留在当前 skill，交付已通过工程门禁的稿件清单与待审稿风险 |
| 需要逐节起草正文、结构润色或执行多轮次术语/一致性控制 | `academic-stitcher-skill`（`section-draft` / `nature-polish` + `references/manuscript-control.md`） | 留在当前 skill，仅输出赛道蓝图、引用台账与图表规范，不直接大段补写缺证正文 |
| （可选外部执行）需自动 LaTeX 编译排错、绘图代码生成、Overleaf 同步或跨模型联网引文深审 | 外部可达时可选：`writing-systems-papers` / `ml-paper-writing` / `citation-audit` / `paper-claim-audit` / `figure-spec` / `paper-figure` / `paper-write` / `paper-compile` / `overleaf-sync` | 不依赖外部 skill；本 skill 结合核心包配套的 3 个确定性 Python 脚本独立完成全量工程门禁 |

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
- **双盲投稿桌面拒稿（Desk Reject）**：忘记注释 `\acknowledgments`、正文贴了带个人用户名的 GitHub 链接、图表截图或代码里残留本机绝对路径（如个人主目录路径）、或 PDF 编译残留 `\todo{}` 批注。
- **违规压缩模板版式**：私改 `\vspace` 负值、缩小图注字号或修改官方 `.sty` 边距以强行过页限，极易被程序委员会直接 Desk Reject。
- **Systems 论文写成纯说明书**：Design 章节只罗列组件长什么样，完全不解释“为什么选 A 不选 B”的替代方案权衡，也不给尾延迟与扩展性评测。

### 常见合理化借口与硬约束（Red Flags）

| 常见合理化借口 | 事实与硬约束 |
|---|---|
| “LaTeX 能编译出 PDF 且没有红字报错，说明投稿包已经没问题了” | 编译通过不查反向错引、不查双盲匿名泄漏、不查数字与日志不符；必须跑全三项机械检查与三层引用审计。 |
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
