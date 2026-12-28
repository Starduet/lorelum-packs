---
id: backend-engineering.data.process-bulk-imports-exports-and-streams
title: Stream Bulk Imports, Exports, and Backfills in Bounded Resumable Chunks
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: implementing bulk CSV/JSON imports, large report exports, ETL pipelines, or multi-million-row database backfills and batch updates
anti_patterns:
  - id: backend-engineering.data.buffer-million-rows-or-giant-tx
    name: Load entire bulk datasets into memory, bundle unrelated items into failing batch transactions, or misalign checkpoints
    description: Buffering full exports causes OOMs, single giant transactions lock tables and bloat WAL, bundling unrelated records into one batch transaction rolls back valid items on single-item errors, and checkpoints advancing ahead of committed chunks silently skip rows on crash.
    severity: warn
---

**Decision:** Process large imports, exports, and backfills via **streaming I/O** and **bounded, resumable chunks** with crash-safe checkpoints—never buffering millions of rows in RAM or wrapping a whole job in one giant transaction, and always separating **throughput chunking** from **per-item fault-isolation transaction boundaries**.
- **Stream exports with keyset chunks & safe CSV escaping:** Fetch via keyset cursors (`WHERE id > $last_id ORDER BY id LIMIT 1000`, avoiding `OFFSET` scans and long-held DB cursors) and stream CSV/JSONL directly to HTTP or object storage with backpressure. Guard spreadsheet CSV formula injection (`=`, `+`, `-`, `@`, `\t`, `\r`) **only on untrusted text cells**—never prefix numeric columns (corrupts `-42.50`).
- **Separate throughput chunking from fault-isolation transactions & `COPY`:** Parse CSV/JSON as streams (with byte/row caps) in bounded chunks. For **bulk SQL upserts/ETL**, commit in ~500–2,000-row transactions (`INSERT ... VALUES ... ON CONFLICT`), or—since PostgreSQL `COPY` lacks `ON CONFLICT` and aborts on the first constraint error (PG 17 `ON_ERROR ignore` skips only datatype parse errors)—use a staging table + `INSERT ... SELECT ... ON CONFLICT`. When the contract requires **per-item/per-aggregate fault isolation (partial success that records bad rows and continues)**—especially via multi-table domain services—**never bundle unrelated items into one shared DB transaction** whose rollback reverts valid siblings; commit each aggregate in its own transaction, and **publish newly created shared entity IDs (e.g., shared lookups) to cross-item caches only after `COMMIT` succeeds** (discarding staged entries on rollback so later items never reuse dangling uncommitted IDs). **Never advance a checkpoint past uncommitted work**, and keep replays idempotent.
- **Throttle backfills & define traversal semantics:** Pace batch loops (backing off on replica lag or DB CPU) with conditional predicates (`WHERE new_col IS NULL`) so backfills never overwrite newer writes. Explicitly choose **point-in-time snapshot** (snapshot/versioned reads), **live-moving visibility** (high-watermark—scanned rows can still change), or **eventual convergence** (follow-up sweep or dual-write).

**Limits:** Small datasets (<1,000 items) or strict all-or-nothing imports legitimately stage chunks and switch atomically at the end. In schema-frozen legacy codebases where new staging/job tables are out of scope and partial progress is allowed, stream bounded chunks on existing tables with per-aggregate transactions or idempotent batched writes instead of adding tables (if strict all-or-nothing visibility is also required, surface the constraint conflict rather than silently breaking atomicity).

**Example:** Buffering 400k CSV rows in RAM OOMs a 512MB container, while wrapping 500 domain-service product imports in one DB tx rolls back 499 valid products when 1 SKU fails (and caching an uncommitted lookup ID mid-tx breaks later items after rollback). Streaming I/O, per-aggregate commits with post-commit cache publication for partial-success imports, batched upserts for pure ETL, and post-commit checkpoints fix both.
