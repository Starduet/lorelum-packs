# Plain Language · 说人话

`plain-language@0.2.0` (unreleased candidate; latest Registry release `0.1.0`) contains two Practices:

- When a reader would have to guess how an action produces the outcome they care about, use [Explain Engineering Work with Concrete Actions](practices/delivery/explain-engineering-work-plainly.md).
- When a reader needs to judge what the work so far establishes, bring together the relevant facts using [Summarize Engineering Work for the Reader's Decision](practices/delivery/summarize-evidence-and-status-for-handoff-or-decision.md).

See the [worked examples](references/engineering-communication.md) and the [中文阅读版](i18n/zh-CN/README.md).

Install from the official Registry with `lore pack install plain-language` (current published release `0.1.0`; `0.2.0` is an unreleased candidate). List both entries with `lore pack list plain-language`, then read the applicable ID with `lore get <id>`.

When the conclusion and evidence are already there but come after the work log, use `agentic-coding.delivery.lead-with-engineering-conclusion`. Catalog metadata helps the host discover the two Plain Language entries. The host decides whether to retrieve either one.

## Release history

- `0.2.0` (unreleased candidate): renames one Practice ID for ID-only (`L0`) selection readability (issue #70) without changing its decision meaning:
  - `plain-language.delivery.summarize-for-the-readers-decision` → `plain-language.delivery.summarize-evidence-and-status-for-handoff-or-decision`
- `0.1.0`: initial release; moved the engineering explanation Practice from `agentic-coding@0.9.0` and added the reader-decision summary Practice. Users upgrading from `agentic-coding@0.9.0` can run `lore pack update agentic-coding` and `lore pack install plain-language`.
