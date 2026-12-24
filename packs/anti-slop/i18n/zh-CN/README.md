# `anti-slop` 简体中文审阅版

这里是 `anti-slop@0.1.1`（未发布候选版；最新 Registry 发布版 `0.1.0`）的 14 条 Practice 中文审阅稿，聚焦编码与修改阶段的**跨时间结构防腐**——防止今天能过测试的代码在后续 5–50 个 PR 里持续腐化。`0.1.1` 仅同步更新 `share-rules-that-change-together` 中对 `agentic-coding@0.9.2` 新 ID（`agentic-coding.implementation.place-shared-cross-boundary-rules-in-owning-component`）的交叉引用，不改动任何 `anti-slop` Practice ID。

[`../../practices`](../../practices/) 中的英文 canonical 文件是运行时权威：Practice ID、anti-pattern ID、触发条件、决策动作与边界均由英文文件控制。中文文件通过相同相对路径与 canonical 对应，不复制 runtime frontmatter。

配套参考文档：[结构探针与症状索引](../../references/probes-and-symptom-index.md)

## 与相邻 Pack 的分工

- **`anti-slop`（本 Pack）：** 编码与修改时的结构判断——遗留接缝、0→1 边界、共享与拆分、分叉流程、分层理由、状态权威、失败区分、根因修复、有界迁移、退场清理与调试后重塑补丁。
- **`agentic-coding`：** 单任务执行纪律——目标、范围与停机条件、端到端候选方案比较、入站校验归属、故障恢复归属、测试验证与提交前减法复查。
- **`code-review`：** 在仓库语境下审查已有 diff 与 PR。

## 导航（14 条，5 个阶段）

### 分流 `triage/`（1）

- [在高风险结构改动前选择变更姿态并框定范围](practices/triage/choose-change-posture.md)

### 遗留代码 `legacy/`（3）

- [在脏边界开窄接缝隔离新行为](practices/legacy/isolate-new-behavior-with-a-seam.md)
- [在读取与适配边界一次性翻译历史怪癖](practices/legacy/contain-inherited-representations.md)
- [改动不明确的遗留代码前先刻画现状行为](practices/legacy/characterize-uncertain-behavior-before-changing.md)

### 演进与建模 `evolution/`（4）

- [从 0 到 1 聚焦难逆边界，保持内部扁平易删](practices/evolution/anchor-greenfield-on-durable-boundaries.md)
- [只共享必须同改的业务规则，分离偶然相似代码](practices/evolution/share-rules-that-change-together.md)
- [语义分叉时拆出独立入口，拒绝标志位汤](practices/evolution/split-diverging-flows-instead-of-flag-soup.md)
- [每层封装与每次函数拆分都必须承担真实边界职责](practices/evolution/require-real-job-for-layers-and-splits.md)

### 语义与状态 `semantics/`（3）

- [保持状态单一权威源，派生值默认实时计算](practices/semantics/keep-one-authority-for-state.md)
- [明确区分失败、未知、缺失与合法空值](practices/semantics/preserve-failure-and-state-distinctions.md)
- [修复被打破的上游假设，而不是在崩溃点消音](practices/semantics/fix-the-broken-assumption-not-the-symptom.md)

### 生命周期 `lifecycle/`（3）

- [用单权威与退出测试约束临时路径和双写双读](practices/lifecycle/bound-temporary-paths-and-dual-worlds.md)
- [替换完成后删除失效内部路径、伪兼容壳与复述注释](practices/lifecycle/retire-superseded-code-and-fake-shims.md)
- [多轮试错修通后重塑最终补丁形状](practices/lifecycle/reset-shape-after-trial-and-error-fixes.md)
