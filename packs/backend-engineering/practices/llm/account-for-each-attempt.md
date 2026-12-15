---
id: backend-engineering.llm.account-for-each-attempt
title: Account for Each LLM Provider Attempt and Usage Stream
stage: design
severity: warn
tech_stack: [backend]
applies_when: tracking, metering, reconciling, or billing token usage and cost across LLM or AI model provider calls, streaming responses, retries, or model fallbacks
anti_patterns:
  - id: backend-engineering.llm.lost-or-duplicate-usage
    name: Lose an incurred LLM attempt or settle usage twice
    description: A retry or model fallback overwrites an earlier attempt before its usage is recorded, cumulative or overlapping token counts are double-counted, or replayed settlement events charge twice.
    severity: warn
---

**Decision:** When metering, attributing cost, or billing LLM usage, record the logical operation and each **observable** provider attempt separately under a stable attempt ID—keeping internal provider cost, customer billing, and quota records distinct.
- **Preserve failed and interrupted attempts:** Trace completion, partial streams, errors, timeouts, and disconnects—stopping a stream early does not erase processed tokens. Separate authoritative final usage, partial usage, missing usage (pending reconciliation), and labeled local estimates; never coerce missing usage to `0` or bill from local tokenizer estimates (verify what SDK-internal retries or provider fallbacks actually emit).
- **Handle streaming usage shapes & nested subcategories accurately:** **OpenAI Chat Completions:** `stream_options.include_usage` requests a trailing chunk before `[DONE]` that may not arrive on interruption (Responses API differs—check endpoint). **Anthropic Messages:** merge initial input/cache counts from `message_start.message.usage` with the latest cumulative `message_delta.usage` (never sum every delta or overwrite `message_start`). Verify whether `cached_tokens`, `reasoning_tokens`, or `tool_use` are **subsets already inside** `input_tokens`/`output_tokens` or **additive** before summing.
- **Reconcile missing usage & deduplicate settlement:** Persist provider request/response IDs for invoice/log reconciliation. Key settlement records on an atomic settlement ID so replays cannot double-charge, and post corrections as adjustments to the original attempt.

**Limits:** Workloads without per-request metering/cost attribution/billing need no attempt ledgers, and token-quota-only systems need no price versions/currencies; if an existing ledger records failed attempts, overwriting a local response variable is not lost usage.

**Example:** A streaming LLM call fails after 400 tokens and falls back to another provider—overwriting one record loses the first cost, and summing Anthropic `message_delta` events inflates tokens. Per-attempt ledger entries, merging `message_start` + latest `message_delta`, and atomic settlement IDs fix both.
