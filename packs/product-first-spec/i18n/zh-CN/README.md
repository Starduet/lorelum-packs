# 产品先行与轻量行为契约

`product-first-spec@0.2.1`（未发布候选版；最新 Registry 发布版 `0.2.0`）是一个零仪式、无工具绑定、原生适配存量/遗留代码库的知识包，面向从外部可观察用户行为出发规划、实现并验证软件变更的工程师与 AI Agent。它不再模仿重型 spec-CLI 框架的五件套脚手架（`proposal.md` / `specs/` / `design.md` / `tasks.md`）与增量合并仪式，而是以一份扎根真实运行现状的轻量**行为简报（Behavior Brief）**锚定整次变更。

[Canonical English](../../README.md) · 当前为简体中文配套阅读版

## 为什么做 Product-First Spec（对比重型 Spec 工作流）

重型契约驱动框架（如 OpenSpec 风格的多文件工作流）经常在两个地方失效，在遗留/高耦合代码库里尤为明显：

- **仪式劫持判断：** 详尽的五件套模板与步骤清单会把 Agent 拉向空洞提案、假想边界矩阵与内部技术细节，而用户真正在意的具体输出、冻结不动的老契约与失败恢复反而模糊不清。
- **绿地假设在遗留仓库里直接崩塌：** 默认每个仓库都有干净的 `specs/` 主规格树与一键可跑的本地 staging，会逼着 Agent 要么轻信过期提案压过真实代码，要么直接放弃产品纪律、滑回盲目防御。

**Product-First Spec 用具体认知动作取代文件仪式：**

1. **明确事实权威层级：** 当前用户授权 > 实测代码/运行路径与现行合同 > 仓库残留的 `openspec/`、旧模板或归档提案。绝不把写得更详细的流程模板悄悄升格为必须执行的仪式。
2. **追一条真实运行链 + 四态标签：** 在庞大或无文档的遗留仓库里，从真实入口顺着追完一条端到端运行链，明确区分 **Observed（实测现状）**、**Required（必达要求）**、**Proposed（拟改行为）** 与 **Deferred（延后项）**，严禁停下来给整个旧模块补写完整主规格。
3. **一份问题驱动的轻量行为简报：** 直接写在回复块、PR 描述或单份临时 Markdown 里。在进入内部技术设计或写代码之前，锁死 Before→After 逐字输出、冻结的遗留边界、现实失败恢复与最真实可达验证路径；上线后删掉临时草稿。

## 适用范围

全部 13 条 Practice 覆盖五个阶段：

- **`planning/`（3 条）：** 用单一轻量行为简报做变更分流并抵抗重型五件套仪式；从真实入口追一条完整运行链并用四态标签锚定现状；保持外部行为承诺与内部技术笔记职责分明、双向同步，核心意图转向时另起新简报。
- **`product/`（3 条）：** 用 Before→After 逐字输出样例走通端到端用户路径；明确现实用户失败、数据安全、辅助失败隔离与唯一可执行下一步；用普通产品语言写清默认值、显式同意、状态归属、冻结的遗留边界与带重开证据门槛的 `Deferred` 项。
- **`spec/`（4 条）：** 按产品预期通过三档分类与举证责任收束契约范围；只写黑盒外部可观察行为不泄漏内部实现；用可判定的 `SHALL`/`MUST` 与 `WHEN`/`THEN` 场景写清契约与移除迁移（无增量合并 DSL 仪式）；剔除假想防御与测试沙箱变通并守住数据与隐私底线。
- **`execution/`（1 条）：** 实现期撞上遗留耦合或摩擦时暂停给出选项，绝不静默缩水、打桩或推迟已约定行为。
- **`closure/`（2 条）：** 沿最真实可达路径阶梯验证正常与关键失败流；提案期不污染线上用户文档，落地后同步维护中的文档并删掉临时简报。

`assets/behavior-brief-starter.md` 提供一份极简起步大纲，同时覆盖存量聚焦改动与 0→1 扩展场景。

## 生态分工

- **`product-first-spec`** 负责外部可观察行为、冻结遗留红线、实现期履约与真实路径验收。
- 涉及复杂内部模块边界、数据流或分阶段架构演进时，自然衔接工程技术设计指南；涉及遗留代码内部接缝隔离与旧代码表征时，配合 **`anti-slop`** 使用。

## 安装与使用

从官方 Registry 安装 `product-first-spec@0.2.0`：

```sh
lore pack install product-first-spec@0.2.0
```

从 `0.1.1` 升级已有安装：

```sh
lore pack update product-first-spec
```

浏览全部 13 条 Practice，或直接从规划分流入口开始：

```sh
lore pack list product-first-spec
lore get product-first-spec.planning.decide-spec-and-product-plan-gate
```

## 非目标

本 Pack 不要求安装任何 spec CLI、建立 `openspec/` 或 `specs/` 活文档树、执行增量合并仪式，也不强制多文件变更目录。各仓库私有的架构红线与站点文档路径属于仓库自身规范或项目本地 Pack。

## 发布历史

- `0.1.0`（`product-first-spec-v0.1.0`）：首个官方 Registry 正式版本（14 条 Practice）。
- `0.1.1`（`product-first-spec-v0.1.1`）：精简中英文正文并补充每阶段检索预算，保留全部 14 个 ID。
- `0.2.0`（不可变发布 ref：`product-first-spec-v0.2.0`）：彻底脱离 OpenSpec 文件与 Delta DSL 仪式，强化遗留仓库落地——退役 `closure.merge-deltas-into-living-specs-and-retire-change-plans`（14 → 13 条），将 `planning.explore-current-specs-before-proposing` 重命名为 `planning.explore-observed-behavior-before-proposing`，内置权威层级与反仪式门禁，引入 `Observed`/`Required`/`Proposed`/`Deferred` 四态标签、单链探索与最真实可达验证阶梯，将两份旧模板合并精简为单一 `assets/behavior-brief-starter.md`，并对齐独立 `lore get` 读取规范。
- `0.2.1`（未发布候选版）：按 #70 跨模型纯 ID（`L0`）与检索回归门禁，对 2 条 Practice ID 完成更名（不改变 13 条条目数量与决策内容）：
  - `product-first-spec.planning.keep-change-layers-distinct-and-synced` → `product-first-spec.planning.sync-behavior-and-design-notes-or-restart-on-pivot`
  - `product-first-spec.product.state-defaults-consent-ownership-and-invariants` → `product-first-spec.product.specify-defaults-consent-state-ownership-and-unchanged-contracts`

溯源与蒸馏边界见 [SOURCES.md](../../SOURCES.md)。
