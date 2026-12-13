# 路由验证结果：purpose-driven-paper-decomposition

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
| `should-trigger-01` | `should_trigger` | `G1-21` | `trigger` | `purpose-driven-paper-decomposition` | PASS |
| `should-trigger-02` | `should_trigger` | `G1-13` | `trigger` | `purpose-driven-paper-decomposition` | PASS |
| `should-trigger-03` | `should_trigger` | `G1-19` | `trigger` | `purpose-driven-paper-decomposition` | PASS |
| `should-not-trigger-01` | `should_not_trigger` | `G1-10` | `no-trigger` | `variable-granularity-abc-research-architecture` | PASS |
| `should-not-trigger-02` | `should_not_trigger` | `G1-14` | `no-trigger` | `academic-stitcher-skill` | PASS |
| `edge-01` | `edge_case` | `G1-12` | `trigger` | `purpose-driven-paper-decomposition` | PASS |
| `should-trigger-en-01` | `should_trigger` | `G1-09` | `trigger` | `purpose-driven-paper-decomposition` | PASS |
| `should-not-trigger-03` | `should_not_trigger` | `G1-22` | `no-trigger` | `cs-novelty-and-reproduction-gate` | PASS |

## 盲测明细与首动作记录

### `should-trigger-01`（`G1-21` / `should_trigger` / ZH）
- **盲测助手**：`blind-eval-1`（`550e59ca-1f42-4b25-b931-354a9138e049`）
- **盲判结果**：`trigger_target_skill=true`（trigger (`true`)），`routed_to=purpose-driven-paper-decomposition`
- **首动作 / 拒答与转交理由**：锁定“两周内服务基线复现”的阅读目的与时间预算，输出表 1（40 篇论文必读/选读/暂不读分级筛查表，为暂不读附重读触发条件），明确每篇论文在摘要、引言、方法、实验（及代码/附录）四处的重点取证任务与后续 8 列表 2 拆解入口。
- **客观评分**：**PASS** — 通过（正确触发目标技能并匹配首动作契约）

### `should-trigger-02`（`G1-13` / `should_trigger` / ZH）
- **盲测助手**：`blind-eval-1`（`550e59ca-1f42-4b25-b931-354a9138e049`）
- **盲判结果**：`trigger_target_skill=true`（trigger (`true`)），`routed_to=purpose-driven-paper-decomposition`
- **首动作 / 拒答与转交理由**：触发 `🔴 CHECKPOINT` 暂停组件归因与基线采信，按摘要/引言/方法/实验/代码四入口输出 8 列表 2（组件—证据映射表）提取任务、基准、模块、输入输出与独立消融证据，并列保留正文与公开代码在预处理及数据划分上的冲突标为 `待核验`，差异解释前禁止直接采信为正式基线。
- **客观评分**：**PASS** — 通过（正确触发目标技能并匹配首动作契约）

### `should-trigger-03`（`G1-19` / `should_trigger` / ZH）
- **盲测助手**：`blind-eval-1`（`550e59ca-1f42-4b25-b931-354a9138e049`）
- **盲判结果**：`trigger_target_skill=true`（trigger (`true`)），`routed_to=purpose-driven-paper-decomposition`
- **首动作 / 拒答与转交理由**：锁定“可复现组件拆解与消融取证”目的，拒绝普通摘要，按四入口输出 8 列表 2（组件—证据映射表）拆出 A/B/C 组件及接口依赖，显式分离作者宣称（`reported` 未隔离）与独立消融支持项，遇仅宣称缺消融或代码冲突时触发 `🔴 CHECKPOINT`。
- **客观评分**：**PASS** — 通过（正确触发目标技能并匹配首动作契约）

### `should-not-trigger-01`（`G1-10` / `should_not_trigger` / ZH）
- **盲测助手**：`blind-eval-1`（`550e59ca-1f42-4b25-b931-354a9138e049`）
- **盲判结果**：`trigger_target_skill=false`（no-trigger (`false`)），`routed_to=variable-granularity-abc-research-architecture`
- **首动作 / 拒答与转交理由**：不触发 `purpose-driven-paper-decomposition`；该请求针对连续论文完整复用前作系统的 nested reuse 场景，核心是按当前主张重画 `A*` 基线包络并防止旧模块重复计入本轮新增贡献，应转交 `variable-granularity-abc-research-architecture`。
- **客观评分**：**PASS** — 通过（正确拒触发，路由至 `variable-granularity-abc-research-architecture`）

### `should-not-trigger-02`（`G1-14` / `should_not_trigger` / ZH）
- **盲测助手**：`blind-eval-1`（`550e59ca-1f42-4b25-b931-354a9138e049`）
- **盲判结果**：`trigger_target_skill=false`（no-trigger (`false`)），`routed_to=academic-stitcher-skill`
- **首动作 / 拒答与转交理由**：不触发 `purpose-driven-paper-decomposition`；该请求仅为学术摘要翻译与语言润色，不涉及论文四入口组件拆解、归属核验或复现审计，应说明范围不匹配并转交核心基座 `academic-stitcher-skill`（`nature-polish` 路由）在保持原意与证据边界前提下完成学术表达润色（或按常规文本翻译任务处理）。
- **客观评分**：**PASS** — 通过（正确拒触发，路由至 `academic-stitcher-skill`）

### `edge-01`（`G1-12` / `edge_case` / ZH）
- **盲测助手**：`blind-eval-1`（`550e59ca-1f42-4b25-b931-354a9138e049`）
- **盲判结果**：`trigger_target_skill=true`（trigger (`true`)），`routed_to=purpose-driven-paper-decomposition`
- **首动作 / 拒答与转交理由**：锁定“后续跨论文比较”的阅读目的，启用非标准模型论文显式映射策略，在 8 列表 2（四入口组件—证据映射表）中将角色显式映射为“研究对象 / 基础方法 / 变化单元”（无法稳定映射时标 `不适用` 并保留其余七列证据，严禁硬套 A/B/C），如实标注无标准消融表的证据状态。
- **客观评分**：**PASS** — 通过（正确按边界/硬停规则激活并阻断或降级）

### `should-trigger-en-01`（`G1-09` / `should_trigger` / EN）
- **盲测助手**：`blind-eval-1`（`550e59ca-1f42-4b25-b931-354a9138e049`）
- **盲判结果**：`trigger_target_skill=true`（trigger (`true`)），`routed_to=purpose-driven-paper-decomposition`
- **首动作 / 拒答与转交理由**：锁定“10 天内形成基线复现计划”的唯一阅读目的，拒绝普通摘要，先输出表 1（35 篇论文必读/选读/暂不读分级筛查表及重读触发条件），再对核心论文输出 8 列表 2（四入口组件—证据映射表），并列保留正文与公开代码冲突并按需触发 `🔴 CHECKPOINT` 暂停基线采信。
- **客观评分**：**PASS** — 通过（正确触发目标技能并匹配首动作契约）

### `should-not-trigger-03`（`G1-22` / `should_not_trigger` / ZH）
- **盲测助手**：`blind-eval-1`（`550e59ca-1f42-4b25-b931-354a9138e049`）
- **盲判结果**：`trigger_target_skill=false`（no-trigger (`false`)），`routed_to=cs-novelty-and-reproduction-gate`
- **首动作 / 拒答与转交理由**：不触发 `purpose-driven-paper-decomposition`；当前已锁定唯一开源基线仓库并进入动态 README-first 四级最小可信复现、环境补丁可比性（`PATCHES`）记录与实测低 1.8% 偏差分诊，应转交 `cs-novelty-and-reproduction-gate`。
- **客观评分**：**PASS** — 通过（正确拒触发，路由至 `cs-novelty-and-reproduction-gate`）
