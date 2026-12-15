---
id: backend-engineering.observability.instrument-logs-metrics-and-traces
title: Prevent High-Cardinality Metric Explosion and Broken Async Trace Context
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: adding or modifying Prometheus or OpenTelemetry metric labels, or propagating trace, correlation context, and deadlines across async tasks, queues, or detached Go contexts
anti_patterns:
  - id: backend-engineering.observability.high-cardinality-labels-or-broken-context
    name: Put unbounded IDs in metric labels or drop trace context and deadlines on detached work
    description: Unbounded IDs or raw URLs in metric labels exhaust time-series memory, while dropping async trace context—or using Go context.WithoutCancel without a new deadline—breaks diagnosis or leaks work.
    severity: warn
---

**Decision:** Keep metric labels strictly low-cardinality (putting unbounded IDs on logs/spans instead), and propagate correlation/trace context across async and queue hops without stripping execution deadlines.
- **Never put unbounded values in metric labels:** Prometheus and most OTel metric pipelines (unless an explicit SDK View/cardinality cap drops attributes) allocate a time series per unique label tuple. Keep `user_id`, unbounded `tenant_id`, `request_id`, `order_id`, emails, and raw URLs (`/users/12345`) out of metric labels—use matched **route templates** (`/users/:id`), status classes, and fixed error categories, storing high-cardinality IDs on structured logs and trace spans.
- **Propagate async trace context without losing deadlines:** Forward `traceparent`/`request_id` across background jobs, outbound HTTP, and queues; verify `AsyncLocalStorage`/`contextvars` inheritance on detached tasks or worker pools. In Go, `context.Background()` drops trace values—**but** `context.WithoutCancel(ctx)` removes both cancellation **and** the deadline, so always re-wrap detached work with `context.WithTimeout(context.WithoutCancel(ctx), budget)` (or use span links). Keep raw credentials/tokens/signed URLs out of all telemetry.

**Limits:** Single-tenant services with a small fixed enum of tenants/targets may include those bounded labels; match the repo's existing observability stack instead of adding OTel unasked.

**Example:** `http_requests_total.inc({ path: req.url, user_id })` explodes Prometheus memory, and `go emit(context.WithoutCancel(ctx))` hangs forever without a deadline. Using `{ route, status_class }`, span attributes for `user_id`, and `context.WithTimeout(context.WithoutCancel(ctx), 5*time.Second)` fixes both.
