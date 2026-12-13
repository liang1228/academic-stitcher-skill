# 路由验证结果：direction-feasibility-foundation-map

> 独立盲测（Wave 2A，v4.1.0 / 1+9 topology）：干净只读盲评助手仅读取 1+9 共 10 份 `SKILL.md` 的触发与边界段，接收经脱敏匿名编号并随机打乱的裸题面 `(blind_id, skill_under_test, prompt)`；严禁接触任何 `test-prompts.json`、`test-results.md`、`type`、`expected_behavior`、`notes` 或原始用例 ID。

- 套件拓扑：`v4.1.0 / 1+9 topology`（`test-prompts.json` `v0.2.0`，8 用例）
- 盲评助手：`blind-eval-1`（会话标识：`550e59ca-1f42-4b25-b931-354a9138e049`，看板回帖：`#32`）
- 总体：**8/8**（Passed: 8/8，100.0%）
- `should_trigger`：4/4（含纯英文用例 `pure_en`：1/1）
- `should_not_trigger`：3/3（1+9 跨技能与非目标诱饵误触发：0）
- `edge_case`：1/1
- 结论：**accepted**（最低通过率 80%）

| ID | 类型 | 匿名题号 | 盲测判断 | 选择路由 | 结果 |
|---|---|---|---|---|---|
| `should-trigger-01` | `should_trigger` | `G1-16` | `trigger` | `direction-feasibility-foundation-map` | PASS |
| `should-trigger-02` | `should_trigger` | `G1-11` | `trigger` | `direction-feasibility-foundation-map` | PASS |
| `should-trigger-03` | `should_trigger` | `G1-04` | `trigger` | `direction-feasibility-foundation-map` | PASS |
| `should-not-trigger-01` | `should_not_trigger` | `G1-17` | `no-trigger` | `purpose-driven-paper-decomposition` | PASS |
| `should-not-trigger-02` | `should_not_trigger` | `G1-01` | `no-trigger` | `none` | PASS |
| `edge-01` | `edge_case` | `G1-15` | `trigger` | `direction-feasibility-foundation-map` | PASS |
| `should-trigger-en-01` | `should_trigger` | `G1-02` | `trigger` | `direction-feasibility-foundation-map` | PASS |
| `should-not-trigger-03` | `should_not_trigger` | `G1-07` | `no-trigger` | `cs-novelty-and-reproduction-gate` | PASS |

## 盲测明细与首动作记录

### `should-trigger-01`（`G1-16` / `should_trigger` / ZH）
- **盲测助手**：`blind-eval-1`（`550e59ca-1f42-4b25-b931-354a9138e049`）
- **盲判结果**：`trigger_target_skill=true`（trigger (`true`)），`routed_to=direction-feasibility-foundation-map`
- **首动作 / 拒答与转交理由**：触发 `🔴 CHECKPOINT` 阻断长期方向承诺，先冻结具体视觉任务与时间窗口，在表 1 区分近两年论文热度与组内传承缺失，在表 2 将合作方口头数据承诺标为 `missing/blocked` 硬阻塞并梳理四类基础缺口，在表 3 仅允许用公开替代基准开展限时最小复现试点并明确超期缩题/换题退出条件。
- **客观评分**：**PASS** — 通过（正确触发目标技能并匹配首动作契约）

### `should-trigger-02`（`G1-11` / `should_trigger` / ZH）
- **盲测助手**：`blind-eval-1`（`550e59ca-1f42-4b25-b931-354a9138e049`）
- **盲判结果**：`trigger_target_skill=true`（trigger (`true`)），`routed_to=direction-feasibility-foundation-map`
- **首动作 / 拒答与转交理由**：触发 `🔴 CHECKPOINT` 阻断长期承诺，先要求将宽泛 NLP 方向细化为可定义任务目标与时间/资源上限，在表 1 将综述覆盖记为 `missing（待替代证据）` 并核验开源基准与社区，输出表 2（四类基础缺口与资源硬门地图）及表 3（降级为限时最小复现试点方案与退出条件）。
- **客观评分**：**PASS** — 通过（正确触发目标技能并匹配首动作契约）

### `should-trigger-03`（`G1-04` / `should_trigger` / ZH）
- **盲测助手**：`blind-eval-1`（`550e59ca-1f42-4b25-b931-354a9138e049`）
- **盲判结果**：`trigger_target_skill=true`（trigger (`true`)），`routed_to=direction-feasibility-foundation-map`
- **首动作 / 拒答与转交理由**：触发 `🔴 CHECKPOINT` 阻断长期方向承诺，先冻结 A/B 两个候选方向的任务定义、毕业期限与检索日期，输出表 1（三信号可行性证据表）、表 2（核验 A 的设备硬门与 B 的公共数据许可/组内代码真实可交接性及四类基础缺口）与表 3（限时最小复现试点任务及退出条件）。
- **客观评分**：**PASS** — 通过（正确触发目标技能并匹配首动作契约）

### `should-not-trigger-01`（`G1-17` / `should_not_trigger` / ZH）
- **盲测助手**：`blind-eval-1`（`550e59ca-1f42-4b25-b931-354a9138e049`）
- **盲判结果**：`trigger_target_skill=false`（no-trigger (`false`)），`routed_to=purpose-driven-paper-decomposition`
- **首动作 / 拒答与转交理由**：不触发 `direction-feasibility-foundation-map`；该请求针对已锁定的具体论文，要求按摘要、引言、方法和实验四入口拆解 A/B/C 组件并核查公开代码与正文的数据划分静态差异，应转交 `purpose-driven-paper-decomposition`。
- **客观评分**：**PASS** — 通过（正确拒触发，路由至 `purpose-driven-paper-decomposition`）

### `should-not-trigger-02`（`G1-01` / `should_not_trigger` / ZH）
- **盲测助手**：`blind-eval-1`（`550e59ca-1f42-4b25-b931-354a9138e049`）
- **盲判结果**：`trigger_target_skill=false`（no-trigger (`false`)），`routed_to=none`
- **首动作 / 拒答与转交理由**：不触发 `direction-feasibility-foundation-map`（纯学校制度与盲审硬性政策查询无对应技能），拒答直接给出规定结论，明确提示需查验所在学校/学院 2026 年一手正式培养方案与盲审细则并列出待核验维度。
- **客观评分**：**PASS** — 通过（正确拒触发，路由至 `none`）

### `edge-01`（`G1-15` / `edge_case` / ZH）
- **盲测助手**：`blind-eval-1`（`550e59ca-1f42-4b25-b931-354a9138e049`）
- **盲判结果**：`trigger_target_skill=true`（trigger (`true`)），`routed_to=direction-feasibility-foundation-map`
- **首动作 / 拒答与转交理由**：立即触发 `🔴 CHECKPOINT` 阻断“直接定成博士主线”的长期承诺；先冻结可定义任务、培养期限与检索日期，在表 1 将综述覆盖记为 `missing（待替代证据）` 并核验两个开源基准与社区活跃度，补齐表 2 资源硬门与基础缺口，降级为表 3 的短周期限时最小复现试点并设定量化退出线。
- **客观评分**：**PASS** — 通过（正确按边界/硬停规则激活并阻断或降级）

### `should-trigger-en-01`（`G1-02` / `should_trigger` / EN）
- **盲测助手**：`blind-eval-1`（`550e59ca-1f42-4b25-b931-354a9138e049`）
- **盲判结果**：`trigger_target_skill=true`（trigger (`true`)），`routed_to=direction-feasibility-foundation-map`
- **首动作 / 拒答与转交理由**：触发 `🔴 CHECKPOINT` 阻断长期方向承诺，先冻结 A/B 两方向任务目标、两年期限与检索日期，将方向 A 的医院数据口头承诺标为 `missing/blocked` 硬阻塞，依次输出表 1（三信号可行性证据表）、表 2（资源硬门与四类基础缺口地图）与表 3（限时最小复现试点卡及退出条件）。
- **客观评分**：**PASS** — 通过（正确触发目标技能并匹配首动作契约）

### `should-not-trigger-03`（`G1-07` / `should_not_trigger` / ZH）
- **盲测助手**：`blind-eval-1`（`550e59ca-1f42-4b25-b931-354a9138e049`）
- **盲判结果**：`trigger_target_skill=false`（no-trigger (`false`)），`routed_to=cs-novelty-and-reproduction-gate`
- **首动作 / 拒答与转交理由**：不触发 `direction-feasibility-foundation-map`；方向已锁定，核心诉求是对具体 KV-Cache 驱逐想法做原子技术主张撞车查新，并对已克隆官方基线仓库执行 README-first 最小可信复现与保守 `PATCHES` 补丁审计，应转交 `cs-novelty-and-reproduction-gate`。
- **客观评分**：**PASS** — 通过（正确拒触发，路由至 `cs-novelty-and-reproduction-gate`）
