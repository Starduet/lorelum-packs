---
id: backend-engineering.resilience.instrument-logs-metrics-and-traces
title: Prevent High-Cardinality Metric Explosion and Broken Async Trace Context
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: adding or modifying metric labels or tags (Prometheus, OpenTelemetry, Datadog, CloudWatch, StatsD), or propagating trace/correlation context and deadlines across async tasks, queues, thread pools, or detached contexts
anti_patterns:
  - id: backend-engineering.resilience.high-cardinality-labels-or-broken-context
    name: Put unbounded IDs in metric labels or drop trace context and deadlines on detached work
    description: Unbounded IDs or raw URLs in metric tags exhaust time-series memory or custom-metric billing, while dropping async trace context—or detaching contexts without a fresh deadline—breaks diagnosis or leaks work.
    severity: warn
---

**Reminder:** Keep metric labels/tags strictly low-cardinality and propagate trace context across async hops without stripping execution deadlines.
- **No unbounded metric tags:** Tagged time-series backends (Prometheus, OpenTelemetry without View/cardinality caps, Datadog, CloudWatch, DogStatsD) allocate a series per unique label tuple—never put `user_id`, unbounded `tenant_id`, `request_id`, `order_id`, emails, or raw URLs (`/users/123`) in metric tags. Use matched route templates (`/users/:id`), status classes, and fixed error categories; place diagnostic IDs on logs/spans only within PII redaction and retention/cost bounds.
- **Async trace & deadline preservation:** Forward `traceparent`/`request_id` across queues, outbound calls, `AsyncLocalStorage`/`contextvars`, and Rust `tracing` `.instrument(span)`. In Go, `context.WithoutCancel(ctx)` preserves trace values **but strips the deadline too**—when detaching I/O or background work, attach a fresh `context.WithTimeout(...)` (span links connect traces without providing execution deadlines). Keep raw secrets/tokens out of all telemetry.

**Limits:** Tiny fixed-enum dimensions are safe; short non-blocking context-value reads with `WithoutCancel` need no extra timeout; match the repo's existing telemetry stack rather than adding SDKs unasked.
