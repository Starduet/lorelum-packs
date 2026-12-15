---
id: backend-engineering.modeling.design-soft-delete-archival-and-retention
title: Design Soft Delete, Archival, and Data-Retention Lifecycles Deliberately
stage: design
severity: warn
tech_stack: [backend]
applies_when: choosing between hard delete, soft delete (deleted_at), and archive tables, handling unique constraints or foreign keys on deleted rows, or implementing retention purging on growing tables
anti_patterns:
  - id: backend-engineering.modeling.leaky-soft-delete-or-locking-purge
    name: Add deleted_at without fixing unique constraints, queries, and erasure, or purge huge tables in one DELETE
    description: Naive soft deletes break re-creation under unique constraints, leak deleted rows into secondary queries, violate privacy erasure rules, and unbounded DELETE statements lock tables and bloat WAL.
    severity: warn
---

**Decision:** Default to hard delete (or moving rows to an archive/audit table) unless in-place undo or referential preservation is genuinely required; when using soft delete (`deleted_at`), fix partial unique constraints, centralize query scoping, plan real privacy erasure, and purge large expired tables in bounded batches or dropped partitions.
- **Fix the four classic `deleted_at` traps:** (1) **Unique constraints:** `UNIQUE(tenant_id, email)` blocks re-creating a soft-deleted user—use a **partial unique index** (`WHERE deleted_at IS NULL`) where supported (or generated sentinel column on engines without partial indexes); (2) **Leaked reads:** secondary queries, exports, counts, search indexes, and raw SQL routinely forget `AND deleted_at IS NULL`—enforce scoping centrally or via archive tables; (3) **Cascades:** define explicitly what happens to child rows and foreign keys on parent soft-delete; (4) **Privacy erasure:** legal deletion/GDPR requires actual hard deletion or anonymization of PII, not just setting `deleted_at`.
- **Use archive tables or time partitions to avoid bloating hot tables:** Keeping years of expired rows inside a hot OLTP table inflates indexes and slows scans. Partition high-volume event/log tables by time so retention expiry avoids row-by-row deletes and heavy vacuum (checking each engine's actual DDL and lock behavior—e.g., PostgreSQL `DETACH PARTITION CONCURRENTLY` + `DROP TABLE`, noting partition maintenance can still wait on metadata/parent locks).
- **Purge large tables in small bounded chunks:** Never delete millions of rows in one transaction (locks rows, spikes replica lag, bloats WAL). Delete in bounded indexed batches (~1,000–5,000 rows per commit with pacing) using engine-appropriate syntax: PK subqueries (`DELETE FROM t WHERE id IN (SELECT id FROM t WHERE created_at < $1 LIMIT 2000)`) on PostgreSQL/SQLite (PG lacks outer `DELETE ... LIMIT`, and SQLite only enables outer `DELETE ... LIMIT` under `SQLITE_ENABLE_UPDATE_DELETE_LIMIT`), vs. `DELETE FROM t WHERE created_at < ? ORDER BY id LIMIT 2000` (or two-step `SELECT id` + `DELETE ... AND created_at < ?` re-checking expiry) on MySQL, which rejects `LIMIT` inside an `IN` subquery on the target table.

**Limits:** Small low-churn tables where accidental user deletion needs simple restore (<10k rows) work cleanly with `deleted_at` plus partial unique indexes and centralized scoping.

**Example:** Adding `deleted_at` to `users` without a partial unique index blocks re-inviting a removed employee, while a nightly unbounded `DELETE` across 5M log rows stalls checkout. Partial unique indexes (`WHERE deleted_at IS NULL`) and time-partitioned retention or batched PK-subquery deletes prevent both.
