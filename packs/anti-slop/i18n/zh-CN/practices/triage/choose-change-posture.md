# 选择结构变更姿态并框定范围

**决策：**
在既有非平凡代码中设计或实现新功能、修复或重构前——尤其面对杂乱、冗长、多职责混杂、标志繁多或缺乏测试的模块时——先选定一种具体变更姿态、把结构范围严格框定在本次需求内，并按需拉取下方 1–3 条精确匹配的后续 Practice（仅拼写、文案或单常量小改可直接跳过）。

- **按工程所处阶段选定一种姿态：**
  - **0->1 全新模块 -> 锚定难逆边界：**
    把严谨度投入数据模型、状态迁移和外部契约，内部实现保持扁平易删。
  - **1->100 持续演进 -> 干净重塑活跃边界：**
    在保持既有契约的前提下，严格限定在当前变更区域内拆分分叉流程、统一必须同改的业务规则或退场失效内部路径，不触碰无关模块。
  - **缠结遗留代码 -> 开接缝隔离：** 在脏边界切出一道窄接缝承载新逻辑，周边未触及的旧腐化保持不动。
  - **线上故障应急 -> 最小止血遏制：**
    在恢复预算内优先修复上游不变量；当根因修复超出恢复时限时，仅遏制受影响路径并保留告警与错误可见性，同时登记根因修复与可观察的退出测试（Exit
    Test）。
- **琐碎改动直接豁免：** 拼写、文案或单一干净边界内的单常量小改直接跳过结构分流。
- **严控结构改动范围：**
  路过旧腐化绝不等于获得重写授权；把新工作干净隔离，不把需求或修复擅自扩张成无关重构。
- **按精确 ID 拉取 1–3 条匹配的后续 Practice**（每条 `lore get <id>`
  独立执行——支持时并行调用，严禁用 `;` 拼接、与文件转储混拼或截断）：
  - _杂乱/高耦合旧代码：_
    `anti-slop.legacy.isolate-new-behavior-with-a-seam`（脏边界开窄接缝）、`anti-slop.legacy.contain-inherited-representations`（`-1`/魔数/过载标志边界翻译）、`anti-slop.legacy.characterize-uncertain-behavior-before-changing`（调用方与兜底不明时先刻画现状）。
  - _分叉流程、共享规则、分层与 0->1：_
    `anti-slop.evolution.split-diverging-flows-instead-of-flag-soup`、`anti-slop.evolution.share-rules-that-change-together`、`anti-slop.evolution.require-real-job-for-layers-and-splits`、`anti-slop.evolution.anchor-greenfield-on-durable-boundaries`。
  - _状态权威、错误区分与根因修复：_
    `anti-slop.semantics.keep-one-authority-for-state`、`anti-slop.semantics.preserve-failure-and-state-distinctions`、`anti-slop.semantics.fix-the-broken-assumption-not-the-symptom`。
  - _迁移、退场与调试重塑：_
    `anti-slop.lifecycle.bound-temporary-paths-and-dual-worlds`、`anti-slop.lifecycle.retire-superseded-code-and-fake-shims`、`anti-slop.lifecycle.reset-shape-after-trial-and-error-fixes`。仅在需要对照四种工程阶段或六个变更探针时再查阅
    [结构探针与症状索引](resource:references/probes-and-symptom-index.md)。

**边界：** 本条与 `agentic-coding.planning.decide-scope-and-stop-conditions`
边界分明——后者管理任务准入与交付停机条件，本条负责结构修改姿态。不要把分流变成拼写、文案或单常量等琐碎改动的必经流程，也不要借口范围控制而在自己新写的代码里放任新腐化。选定一种姿态、划清结构边界并确定不超过 1–3 条后续 Practice
ID 后即可停止。
