---
id: code-review.reliability.check-bounds-and-external-calls
title: Check Resource Bounds, External Calls, and Cache Boundaries
stage: review
severity: warn
tech_stack: [code-review]
applies_when: reviewing a diff that adds or changes database queries, loops over collections or files, outbound HTTP/RPC/subprocess calls, retry loops, connection/file handles, caching, or read-after-write flows
anti_patterns:
  - id: code-review.reliability.unbounded-work-or-unguarded-io
    name: Ship unbounded work, timeout-less I/O, or incomplete cache keys
    description: Code that passes on tiny test fixtures causes OOM, N+1 blowups, hung workers, retry storms, leaked handles, or cross-tenant/stale cache hits under realistic data or downstream failures.
    severity: warn
---

**Decision:** Trace data volume, external failure modes, and resource lifetimes along changed paths—proven handle/memory leaks, missing outbound timeouts, unbounded work on growing inputs, unbounded or non-idempotent retries, or incomplete/stale-mutable cache boundaries are **Fix in this PR**.
- **Unbounded work & N+1 amplification:** Check queries without `LIMIT`/pagination, per-item DB/RPC calls inside loops (N+1), full-file/response buffering in memory, and blocking CPU/file/sync I/O inside async event loops. Verify whether an upstream cap or fixed small dataset already bounds the size.
- **Outbound calls, retries & resource lifetimes:** Verify outbound HTTP/RPC/DB/subprocess calls set explicit timeouts (or inherit a verified client/context deadline) and cancellation; check retries have bounded attempts, backoff, and safe idempotency (never blindly retry non-idempotent writes or amplify 4xx/overload failures). Ensure files, streams, cursors, locks, and pooled connections close on early returns and error paths.
- **Caches & read-after-write visibility:** Check cache keys include every varying dimension (tenant/org, actor/role, locale, query params, schema/format version) and have explicit TTL or invalidation for mutable data so upgrades or multi-tenant callers cannot read stale or cross-tenant entries. Flag writes immediately followed by reads from replicas or async search indexes when read-your-writes is required.

**Limits:** Do not block on theoretical scale for provably small or bounded inputs (fixed config tables, capped batches), shared client wrappers already enforcing timeouts and pooling, immutable/content-addressed caches (which need capacity eviction, not TTL), or local CLI/streaming subprocesses governed by caller cancellation or process lifetime. When workload size or replica lag cannot be confirmed from repo code/config, raise it as a **non-blocking note or open question**. For deep pool sizing, retry budgets, or cache invalidation tradeoffs, run `lore query` naming the runtime mechanism.
