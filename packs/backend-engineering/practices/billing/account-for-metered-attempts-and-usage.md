---
id: backend-engineering.billing.account-for-metered-attempts-and-usage
title: Account for Every Metered Provider Attempt, Partial Usage, and Settlement
stage: design
severity: warn
tech_stack: [backend]
applies_when: metering, attributing vendor cost, reconciling, or billing usage across paid external providers or metered resources (LLM streams, SMS/voice/email gateways, paid third-party APIs, cloud compute/storage, retries, or provider fallbacks)
anti_patterns:
  - id: backend-engineering.billing.lost-or-duplicate-metered-usage
    name: Lose an incurred provider attempt, double-count cumulative usage, or misprice replayed settlement
    description: Overwriting an earlier attempt on retry or fallback loses vendor cost, summing cumulative usage snapshots or overlapping subcategories inflates billing, and non-idempotent or unversioned settlement double-charges or reprices history.
    severity: warn
---

**Decision:** Whenever a backend meters, attributes cost, or bills external or resource usage, record the logical user operation and each **observable provider attempt** separately under a stable attempt ID—keeping internal vendor cost, customer charge, and quota usage distinct, and pinning price versions and billing periods on settlement.
- **Preserve failed, retried, and interrupted attempts:** Retries, provider fallbacks, timeouts, and mid-stream/mid-call client disconnects can still incur vendor charges (an SMS carrier attempt, a cloud GPU job killed halfway, or 400 tokens generated before an LLM stream drops). Separate authoritative final usage, partial observed usage, missing usage (flagged for reconciliation), and labeled local estimates—never coerce missing usage to `0` or bill from unverified estimates (also check whether SDK-internal retries or provider-managed fallbacks emit separate events).
- **Separate delta vs. cumulative snapshots and nested subcategories:** Verify whether provider usage events are **per-event deltas** or **running cumulative totals** before summing—for example, Anthropic Messages `message_delta.usage` emits cumulative totals (merge `message_start` initial counts with the latest `message_delta`), OpenAI Chat Completions `stream_options.include_usage` emits a trailing chunk before `[DONE]` that can vanish on abort, and carrier/compute webhooks often report cumulative totals. Also check whether nested subcategories (`cached_tokens`, `reasoning_tokens`, `tool_use`, itemized surcharges) are **already included inside** the parent total or **additive**.
- **Pin price versions, billing periods & idempotent append-only settlement:** Attribute each settled attempt to its contracted **price version / effective rate** and **billing period** so late replays or reconciliations never reprice yesterday's consumption with today's rate. Persist provider request/job IDs for invoice reconciliation, enforce atomic settlement IDs against duplicate billing events, and post corrections as explicit adjustment/credit entries rather than mutating history.

**Limits:** Internal tools or workloads without per-request metering, cost attribution, or usage billing need no per-attempt ledgers, and quota-only systems need no price versions/currencies; if an existing ledger already records failed attempts, overwriting a local response variable is not lost usage.

**Example:** A metered gateway falls back to Provider B after Provider A times out mid-execution; overwriting one record loses Provider A's cost, summing cumulative snapshots inflates customer totals, and replaying yesterday's event after a price change overcharges. Per-attempt rows, cumulative-vs-delta handling, pinned rate versions, and atomic settlement IDs fix all three.
