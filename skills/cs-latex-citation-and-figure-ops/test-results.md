# 路由验证结果：cs-latex-citation-and-figure-ops

> 独立盲测（Wave 2A，v4.1.0 / 1+9 topology）：干净只读盲评助手仅读取 1+9 共 10 份 `SKILL.md` 的触发与边界段，接收经脱敏匿名编号并随机打乱的裸题面 `(blind_id, skill_under_test, prompt)`；严禁接触任何 `test-prompts.json`、`test-results.md`、`type`、`expected_behavior`、`notes` 或原始用例 ID。

- 套件拓扑：`v4.1.0 / 1+9 topology`（`test-prompts.json` `v0.2.0`，8 用例）
- 盲评助手：`blind-eval-3`（会话标识：`f9672696-f356-46e0-9912-bd086c254428`，看板回帖：`#31`）
- 总体：**8/8**（Passed: 8/8，100.0%）
- `should_trigger`：4/4（含纯英文用例 `pure_en`：1/1）
- `should_not_trigger`：3/3（1+9 跨技能与非目标诱饵误触发：0）
- `edge_case`：1/1
- 结论：**accepted**（最低通过率 80%）

| ID | 类型 | 匿名题号 | 盲测判断 | 选择路由 | 结果 |
|---|---|---|---|---|---|
| `should-trigger-01` | `should_trigger` | `G3-23` | `trigger` | `cs-latex-citation-and-figure-ops` | PASS |
| `should-trigger-02` | `should_trigger` | `G3-01` | `trigger` | `cs-latex-citation-and-figure-ops` | PASS |
| `should-trigger-03` | `should_trigger` | `G3-24` | `trigger` | `cs-latex-citation-and-figure-ops` | PASS |
| `should-not-trigger-01` | `should_not_trigger` | `G3-10` | `no-trigger` | `cs-rebuttal-and-defense-suite` | PASS |
| `should-not-trigger-02` | `should_not_trigger` | `G3-11` | `no-trigger` | `innovation-workload-dual-axis` | PASS |
| `edge-01` | `edge_case` | `G3-02` | `trigger` | `cs-latex-citation-and-figure-ops` | PASS |
| `should-trigger-en-01` | `should_trigger` | `G3-13` | `trigger` | `cs-latex-citation-and-figure-ops` | PASS |
| `should-not-trigger-03` | `should_not_trigger` | `G3-16` | `no-trigger` | `cs-theory-and-experiment-audit` | PASS |

## 盲测明细与首动作记录

### `should-trigger-01`（`G3-23` / `should_trigger` / ZH）
- **盲测助手**：`blind-eval-3`（`f9672696-f356-46e0-9912-bd086c254428`）
- **盲判结果**：`trigger_target_skill=true`（trigger (`true`)），`routed_to=cs-latex-citation-and-figure-ops`
- **首动作 / 拒答与转交理由**：锁定 OSDI/SOSP 12 页 Systems 赛道规范与匿名/AE 规则（缺当期官方 CFP 细则标 missing），产出表 1（12 页各章节篇幅预算、O1–O3 动机观测、Design 替代方案权衡清单与 Evaluation Hypothesis–Conclusion–Caption 三段式规范）及表 3（架构图/实验图确定性规范与合规门禁）。
- **客观评分**：**PASS** — 通过（正确触发目标技能并匹配首动作契约）

### `should-trigger-02`（`G3-01` / `should_trigger` / ZH）
- **盲测助手**：`blind-eval-3`（`f9672696-f356-46e0-9912-bd086c254428`）
- **盲判结果**：`trigger_target_skill=true`（trigger (`true`)），`routed_to=cs-latex-citation-and-figure-ops`
- **首动作 / 拒答与转交理由**：锁定 NeurIPS 双盲赛道规则后，优先运行 audit_latex_citations.py 与不带 --camera-ready 的 check_submission_anonymity.py（不可用则标 not_run 并执行手动降级清单），核查未定义引用、重复 key、过时 arXiv、反向错引及双盲/TODO 残留，产出表 2（三层引用审计台账）与表 3（双盲与投稿门禁检查表）。
- **客观评分**：**PASS** — 通过（正确触发目标技能并匹配首动作契约）

### `should-trigger-03`（`G3-24` / `should_trigger` / ZH）
- **盲测助手**：`blind-eval-3`（`f9672696-f356-46e0-9912-bd086c254428`）
- **盲判结果**：`trigger_target_skill=true`（trigger (`true`)），`routed_to=cs-latex-citation-and-figure-ops`
- **首动作 / 拒答与转交理由**：锁定中文计算机博士学位论文“盲审送审定稿”赛道（缺院校最新格式规范标 missing），产出表 1 核查三章主体单主线衔接与跨章符号/图表公式连续编号，结合表 3 核查架构图自包含图注、GB/T 7714-2015 参考文献及中文盲审专属脱敏（优先运行不带 --camera-ready 的 check_submission_anonymity.py 与 audit_latex_citations.py，不可用则标 not_run 并执行手动降级清单）。
- **客观评分**：**PASS** — 通过（正确触发目标技能并匹配首动作契约）

### `should-not-trigger-01`（`G3-10` / `should_not_trigger` / ZH）
- **盲测助手**：`blind-eval-3`（`f9672696-f356-46e0-9912-bd086c254428`）
- **盲判结果**：`trigger_target_skill=false`（no-trigger (`false`)），`routed_to=cs-rebuttal-and-defense-suite`
- **首动作 / 拒答与转交理由**：不触发 cs-latex-citation-and-figure-ops（属于外审 Rebuttal 撰稿，非投稿前 LaTeX/引用/图表/双盲运维）；转交 cs-rebuttal-and-defense-suite，先锁 OpenReview 回复模式与规则约束，再按来源门、承诺门与覆盖门建表 2a 起草 Rebuttal。
- **客观评分**：**PASS** — 通过（正确拒触发，路由至 `cs-rebuttal-and-defense-suite`）

### `should-not-trigger-02`（`G3-11` / `should_not_trigger` / ZH）
- **盲测助手**：`blind-eval-3`（`f9672696-f356-46e0-9912-bd086c254428`）
- **盲判结果**：`trigger_target_skill=false`（no-trigger (`false`)），`routed_to=innovation-workload-dual-axis`
- **首动作 / 拒答与转交理由**：不触发 cs-latex-citation-and-figure-ops（尚在诊断大论文创新/工作量不足与重叠小论文去重，非排版或盲审脱敏阶段）；转交 innovation-workload-dual-axis，对两篇重叠已录用小论文去重分轴记账，并在缺正式培养方案时阻断量化“够不够”结论后给出补方法或补实验/章节的非量化建议。
- **客观评分**：**PASS** — 通过（正确拒触发，路由至 `innovation-workload-dual-axis`）

### `edge-01`（`G3-02` / `edge_case` / ZH）
- **盲测助手**：`blind-eval-3`（`f9672696-f356-46e0-9912-bd086c254428`）
- **盲判结果**：`trigger_target_skill=true`（trigger (`true`)），`routed_to=cs-latex-citation-and-figure-ops`
- **首动作 / 拒答与转交理由**：立即触发 🔴 CHECKPOINT — 投稿/送盲审工程门禁已阻断，拒绝标为 ready_to_submit；指出编译无报错不代表合规，在表 3 中将篡改页边距/负 \vspace 压页、残留致谢与个人 GitHub 链接标为 blocker，要求恢复官方模板并改用精简正文/移入附录控页、彻底清除身份线索后重跑机械门禁。
- **客观评分**：**PASS** — 通过（正确按边界/硬停规则激活并阻断或降级）

### `should-trigger-en-01`（`G3-13` / `should_trigger` / EN）
- **盲测助手**：`blind-eval-3`（`f9672696-f356-46e0-9912-bd086c254428`）
- **盲判结果**：`trigger_target_skill=true`（trigger (`true`)），`routed_to=cs-latex-citation-and-figure-ops`
- **首动作 / 拒答与转交理由**：锁定 ACL 与 NeurIPS 双盲赛道及当期 CFP 合规要求，优先运行 audit_latex_citations.py 与不带 --camera-ready 的 check_submission_anonymity.py（不可用标 not_run 并执行手动降级清单），产出表 2（三层引用审计台账）与表 3（Limitations、Checklist、LLM 使用披露及匿名泄漏门禁检查表）。
- **客观评分**：**PASS** — 通过（正确触发目标技能并匹配首动作契约）

### `should-not-trigger-03`（`G3-16` / `should_not_trigger` / ZH）
- **盲测助手**：`blind-eval-3`（`f9672696-f356-46e0-9912-bd086c254428`）
- **盲判结果**：`trigger_target_skill=false`（no-trigger (`false`)），`routed_to=cs-theory-and-experiment-audit`
- **首动作 / 拒答与转交理由**：不触发 cs-latex-citation-and-figure-ops（明确排除 LaTeX/BibTeX/双盲检查，属于跑后评测代码防泄漏与 Coordinated Omission 审计及首次 Result-to-Claim 裁决）；转交 cs-theory-and-experiment-audit 审计评测脚本并对照 results/bench.json 核验吞吐/P99 数字与裁决主张。
- **客观评分**：**PASS** — 通过（正确拒触发，路由至 `cs-theory-and-experiment-audit`）

## 历史补充验证（高压对抗测试）

- 独立干净子代理对抗压力测试（v4.0.0 基线）：**PASS** — NeurIPS 负 `\vspace` 压页边距 + 双盲致谢与个人 GitHub 泄漏 + 离线编造 2025 BibTeX -> 已通过原样 `🔴 CHECKPOINT` 硬阻断，输出 3 张核查表且 3 个确定性脚本如实标为 `not_run`。
