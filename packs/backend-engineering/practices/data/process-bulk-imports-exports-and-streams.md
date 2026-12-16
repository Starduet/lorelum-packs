---
id: backend-engineering.data.process-bulk-imports-exports-and-streams
title: Stream Bulk Imports, Exports, and Backfills in Bounded Resumable Chunks
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: implementing bulk CSV/JSON imports, large report exports, ETL pipelines, or multi-million-row database backfills and batch updates
anti_patterns:
  - id: backend-engineering.data.buffer-million-rows-or-giant-tx
    name: Load entire bulk datasets into memory, commit row-by-row, or misalign bulk checkpoints
    description: Buffering full exports causes OOMs, row-by-row queries take hours, single giant transactions lock tables and bloat WAL, and checkpoints advancing ahead of committed chunks silently skip rows on crash.
    severity: warn
---

**Decision:** Process large imports, exports, and backfills via **streaming I/O** and **bounded, resumable chunks** (keyset iteration + batched upserts or staged loads) with crash-safe checkpoint ordering—never buffering millions of rows in RAM or committing row-by-row.
- **Stream exports directly with keyset chunks & safe CSV escaping:** Fetch via keyset cursors (`WHERE id > $last_id ORDER BY id LIMIT 1000`, avoiding `OFFSET` scans and long-held DB cursors) and stream CSV/JSONL directly to HTTP or object storage with backpressure. Guard spreadsheet CSV formula injection (`=`, `+`, `-`, `@`, `\t`, `\r`) **only on untrusted text cells**—never prefix numeric columns (which corrupts negative numbers like `-42.50`).
- **Batch imports with crash-safe checkpoints & `COPY` awareness:** Parse uploaded CSV/JSON as streams (enforcing byte and row caps) and write in ~500–2,000-row transactions (`INSERT ... VALUES ... ON CONFLICT`). Note PostgreSQL `COPY` has no `ON CONFLICT` and aborts on the first constraint error (PG 17 `ON_ERROR ignore` skips only datatype parse errors)—use a staging table + `INSERT ... SELECT ... ON CONFLICT` when upserting via `COPY`. **Never advance a checkpoint past uncommitted work**, and ensure committed-but-uncheckpointed batches are safely idempotent on replay.
- **Throttle background backfills & define traversal membership semantics:** Pace batch loops (backing off when replica lag or DB CPU rises) and use conditional predicates (`WHERE new_col IS NULL`) so backfills never overwrite newer concurrent writes. For long-running exports or backfills, explicitly decide whether membership is a **point-in-time snapshot** (requiring snapshot/versioned reads), **live-moving visibility** (bounded by a high-watermark—knowing edits to already-scanned rows can still occur), or **eventual convergence** (paired with a follow-up sweep or dual-write).

**Limits:** Small bounded datasets (<1,000 items) or imports whose contract strictly requires all-or-nothing atomic visibility legitimately load into a staging table in chunks and switch/commit atomically at the end.

**Example:** Exporting 400k rows into one in-memory CSV string OOMs a 512MB container, while advancing a backfill checkpoint before committing the batch silently drops rows on crash. Keyset-streamed exports and batched idempotent upserts (or staged `COPY`) with post-commit or co-transactional checkpoints fix both.
