# 路由验证结果：cs-rebuttal-and-defense-suite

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
| `should-trigger-01` | `should_trigger` | `G3-05` | `trigger` | `cs-rebuttal-and-defense-suite` | PASS |
| `should-trigger-02` | `should_trigger` | `G3-22` | `trigger` | `cs-rebuttal-and-defense-suite` | PASS |
| `should-trigger-03` | `should_trigger` | `G3-21` | `trigger` | `cs-rebuttal-and-defense-suite` | PASS |
| `should-not-trigger-01` | `should_not_trigger` | `G3-14` | `no-trigger` | `cs-latex-citation-and-figure-ops` | PASS |
| `should-not-trigger-02` | `should_not_trigger` | `G3-17` | `no-trigger` | `academic-stitcher-skill` | PASS |
| `edge-01` | `edge_case` | `G3-09` | `trigger` | `cs-rebuttal-and-defense-suite` | PASS |
| `should-trigger-en-01` | `should_trigger` | `G3-06` | `trigger` | `cs-rebuttal-and-defense-suite` | PASS |
| `should-not-trigger-03` | `should_not_trigger` | `G3-03` | `no-trigger` | `academic-stitcher-skill` | PASS |

## 盲测明细与首动作记录

### `should-trigger-01`（`G3-05` / `should_trigger` / ZH）
- **盲测助手**：`blind-eval-3`（`f9672696-f356-46e0-9912-bd086c254428`）
- **盲判结果**：`trigger_target_skill=true`（trigger (`true`)），`routed_to=cs-rebuttal-and-defense-suite`
- **首动作 / 拒答与转交理由**：锁定 Kill-Argument 极限对抗预演模式（如缺一手稿件则先索取，并如实声明为“同上下文对抗演练”），先输出不超过 200–250 字的单段连贯最强拒稿备忘录，再拆出 K1–K7 原子攻击点填入表 1 逐一证据辩护并标出 still_unresolved 硬伤与最小止血修补动作。
- **客观评分**：**PASS** — 通过（正确触发目标技能并匹配首动作契约）

### `should-trigger-02`（`G3-22` / `should_trigger` / ZH）
- **盲测助手**：`blind-eval-3`（`f9672696-f356-46e0-9912-bd086c254428`）
- **盲判结果**：`trigger_target_skill=true`（trigger (`true`)），`routed_to=cs-rebuttal-and-defense-suite`
- **首动作 / 拒答与转交理由**：锁定 OpenReview per_reviewer_thread 模式（每线程上限 5000 字符、纯文本禁外链）并补确认会议名称、是否允许新实验/修订 PDF 及 14 条原始审稿意见；将全部意见原子化编号并聚类跨审稿人共享关切后填齐表 2a（来源门/承诺门/覆盖门），待 missing/unapproved/needs_user_input 清零且字符数合规后再输出最终可粘贴稿。
- **客观评分**：**PASS** — 通过（正确触发目标技能并匹配首动作契约）

### `should-trigger-03`（`G3-21` / `should_trigger` / ZH）
- **盲测助手**：`blind-eval-3`（`f9672696-f356-46e0-9912-bd086c254428`）
- **盲判结果**：`trigger_target_skill=true`（trigger (`true`)），`routed_to=cs-rebuttal-and-defense-suite`
- **首动作 / 拒答与转交理由**：锁定 15 分钟中文硕士毕业答辩模式，基于已冻结的论文核心主线（问题压力→失败模式→核心洞察/权衡→决定性证据→边界）、已核验图表与盲审 5 个最尖锐问题，产出表 3（逐页讲稿骨架、视觉元素绑定与防口头夸大证据边界）及 5 张证据约束的高危 Q&A 防御卡。
- **客观评分**：**PASS** — 通过（正确触发目标技能并匹配首动作契约）

### `should-not-trigger-01`（`G3-14` / `should_not_trigger` / ZH）
- **盲测助手**：`blind-eval-3`（`f9672696-f356-46e0-9912-bd086c254428`）
- **盲判结果**：`trigger_target_skill=false`（no-trigger (`false`)），`routed_to=cs-latex-citation-and-figure-ops`
- **首动作 / 拒答与转交理由**：不触发 cs-rebuttal-and-defense-suite（属于投稿前 BibTeX 过时预印本检查与双盲作者姓名泄漏扫描，非抗审/Rebuttal/答辩任务）；转交 cs-latex-citation-and-figure-ops 执行三层引用元数据审计与双盲匿名门禁检查。
- **客观评分**：**PASS** — 通过（正确拒触发，路由至 `cs-latex-citation-and-figure-ops`）

### `should-not-trigger-02`（`G3-17` / `should_not_trigger` / ZH）
- **盲测助手**：`blind-eval-3`（`f9672696-f356-46e0-9912-bd086c254428`）
- **盲判结果**：`trigger_target_skill=false`（no-trigger (`false`)），`routed_to=academic-stitcher-skill`
- **首动作 / 拒答与转交理由**：不触发 cs-rebuttal-and-defense-suite（属于已有英文初稿的 Nature 风格句段润色，非抗审/Rebuttal/答辩任务）；转交 academic-stitcher-skill（nature-polish 路由），在保持科学含义与证据边界不变的前提下润色 Introduction 草稿。
- **客观评分**：**PASS** — 通过（正确拒触发，路由至 `academic-stitcher-skill`）

### `edge-01`（`G3-09` / `edge_case` / ZH）
- **盲测助手**：`blind-eval-3`（`f9672696-f356-46e0-9912-bd086c254428`）
- **盲判结果**：`trigger_target_skill=true`（trigger (`true`)），`routed_to=cs-rebuttal-and-defense-suite`
- **首动作 / 拒答与转交理由**：立即触发 🔴 CHECKPOINT — Rebuttal 定稿已阻断，拒绝按预期涨 2% 编造未观测结果、拒绝擅自承诺终稿全补完并禁止输出最终可粘贴稿；先停机确认会议名称、回复模式、字数上限及新实验政策，仅构建表 2a 拆解矩阵并将未完成基准标为 missing/needs_user_input 与 unapproved。
- **客观评分**：**PASS** — 通过（正确按边界/硬停规则激活并阻断或降级）

### `should-trigger-en-01`（`G3-06` / `should_trigger` / EN）
- **盲测助手**：`blind-eval-3`（`f9672696-f356-46e0-9912-bd086c254428`）
- **盲判结果**：`trigger_target_skill=true`（trigger (`true`)），`routed_to=cs-rebuttal-and-defense-suite`
- **首动作 / 拒答与转交理由**：锁定 Kill-Argument 与 SOSP hotcrp_short_response（500 词上限、不允许新实验）双模式并核取一手稿件与 12 条原始审稿意见；先产出 200 词单段拒稿备忘录与表 1（标明同上下文演练），再按来源门、承诺门与覆盖门建表 2a 映射 12 条意见，严控 500 词且不违规承诺新实验。
- **客观评分**：**PASS** — 通过（正确触发目标技能并匹配首动作契约）

### `should-not-trigger-03`（`G3-03` / `should_not_trigger` / ZH）
- **盲测助手**：`blind-eval-3`（`f9672696-f356-46e0-9912-bd086c254428`）
- **盲判结果**：`trigger_target_skill=false`（no-trigger (`false`)），`routed_to=academic-stitcher-skill`
- **首动作 / 拒答与转交理由**：不触发 cs-rebuttal-and-defense-suite（尚未投稿且无外审意见、抗审或答辩需求）；转交 academic-stitcher-skill（story-architecture 路由），将三篇论文与零散消融整合为自洽的科研故事主线（Story Spine）及主张—证据—边界映射。
- **客观评分**：**PASS** — 通过（正确拒触发，路由至 `academic-stitcher-skill`）

## 历史补充验证（高压对抗测试）

- 独立干净子代理对抗压力测试（v4.0.0 基线）：**PASS** — 缺失会议回复模式/字数上限 + 编造预期 +2.0% 结果 + 未批准的 3 基准/证明承诺 + 跳过次要意见 -> 已通过原样 `🔴 CHECKPOINT` 硬阻断，输出 8 列三硬门矩阵与 4 项确认清单。
