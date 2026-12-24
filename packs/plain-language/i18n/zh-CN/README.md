# 说人话

`plain-language@0.2.0`（未发布候选版；最新 Registry 发布版 `0.1.0`）包含 2 条 Practice：

- 读者还得自己猜一个动作和他关心的结果有什么关系时，用[具体动作讲清工程工作](practices/delivery/explain-engineering-work-plainly.md)。
- 读者要根据已有工作作判断时，把影响这个判断的事实放在一起，见[按读者要做的判断来总结](practices/delivery/summarize-evidence-and-status-for-handoff-or-decision.md)。

中文稿供阅读和审阅，英文正文是运行时来源。

答案和依据已经齐全、只是藏在排查过程后面时，使用 `agentic-coding.delivery.lead-with-engineering-conclusion`。

## 版本变更

- `0.2.0`（未发布候选版）：按 #70 纯 ID 可读性门禁将摘要条目重命名（不改变决策含义）：
  - `plain-language.delivery.summarize-for-the-readers-decision` → `plain-language.delivery.summarize-evidence-and-status-for-handoff-or-decision`
- `0.1.0`：首发版本。已有 `agentic-coding@0.9.0` 的用户可执行 `lore pack update agentic-coding` 和 `lore pack install plain-language`，通过新 ID 读取工程解释指导。
