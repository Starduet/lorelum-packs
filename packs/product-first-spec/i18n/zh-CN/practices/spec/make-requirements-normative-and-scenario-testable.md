# 用无歧义规范词与可判定场景编写规格及完整增量

**决策：** 用无歧义的 `SHALL`/`MUST` 写清每条行为义务，每条需求配具体 `WHEN`/`THEN`
场景，严格区分现行基线与提议增量（排除未批准路线图），并让 `MODIFIED` 自包含、`REMOVED`
交代迁移影响。

- **只用无歧义规范词：** 强制义务用 `SHALL`/`MUST`，禁止用 `SHALL NOT`/`MUST NOT`；把
  `should`、`may`、“尽量”“适当时”“合理处理”替换成可观察的触发条件。
- **每条需求配可测试场景：** 至少配一个具名场景（`#### Scenario: ...`），写明
  **WHEN**（外部触发/输入/状态）与
  **THEN**（外部输出、状态变化、HTTP 状态码或退出码），让评审者无需追问就能客观判定通过或失败。
- **区分基线与增量，拒绝未批准计划：** 清晰区分现行已上线基线与本次提议的
  `ADDED`/`MODIFIED`/`REMOVED` 变更；绝不把未批准的 ADR、路线图设想或历史归档塞进规范条款。
- **`MODIFIED` 自包含、`REMOVED` 明示迁移：** `MODIFIED`
  必须完整重述变更后的整条需求与场景，不写脆弱的补丁句（如“同时支持 X”）；`REMOVED`
  必须说明下线原因以及老调用方/存量数据的迁移影响。需要骨架时复制
  [行为规格模板](resource:assets/behavioral-spec-template.md)。

**示例：** `## ADDED Requirements` —— _`POST /v1/webhooks` SHALL 在未传 `replace: true` 时拒绝重复
`name`。_ `#### Scenario: 拒绝重名` —— **WHEN** `invoice-paid` 已存在且省略 `replace`，**THEN**
返回 HTTP `409` 并保持原订阅不变。`## REMOVED Requirements` —— _旧版 `http://` 注册_（**原因：**
明文暴露负载；**迁移：** 存量订阅运行至下线日，新建强制要求 `https://`）。

**边界：** 调用方可选行为放进 `WHEN` 条件里，系统义务本身仍保持规范词（如
`WHEN 省略 format，THEN SHALL 返回 application/json`）。正文可用团队协作语言，按仓库惯例保留
`SHALL`/`MUST`、`WHEN`/`THEN`、`#### Scenario:` 结构标记。
