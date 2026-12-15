---
id: backend-engineering.migrations.sequence-rolling-format-and-schema-changes
title: Sequence Schema and Persisted-Format Changes for Safe Upgrades
stage: design
severity: warn
tech_stack: [backend]
applies_when: evolving a database schema, session or token codec, queue message envelope, or persisted local state, SQLite, or config file format across versions
anti_patterns:
  - id: backend-engineering.migrations.cutover-before-readers-upgrade
    name: Emit a new format or run breaking migrations without an upgrade path
    description: Writing a new serialized format before old readers drain, overwriting concurrent new writes during backfill, leaving invalid online indexes unhandled, or breaking local state files on upgrade causes outages or data loss.
    severity: warn
---

**Decision:** Whenever new code reads older persisted data—or old and new binaries coexist during rolling deploys, canaries, or rollbacks—deploy dual-format readers before switching writers, make online backfills conditional, avoid blocking DDL, and version local persisted state explicitly.
- **Rolling fleets (expand-and-contract across DB and queues):** For breaking changes to shared DBs, sessions, cookies, non-disposable caches, and **in-flight queued messages**, ship dual-format readers while still writing legacy format. Cut over writers only after old-only readers/workers drain, keep rollback targets decoding new writes across the rollback window, and drop legacy decoders/columns only after old data and queues drain.
- **Conditional online backfills:** Update only unmigrated rows (`WHERE new_col IS NULL` or version predicate) in bounded batches so slow backfills never overwrite newer concurrent writes from upgraded pods.
- **Local SQLite & CLI/desktop state:** Embed a schema version, migrate idempotently inside transactions/atomic steps, and fail clearly when an older binary opens a newer incompatible version instead of silently wiping or misparsing it.
- **Non-blocking DDL & failed online indexes:** Avoid volatile defaults, type rewrites, or full-scan constraints (use `NOT VALID` + `VALIDATE CONSTRAINT` where supported, noting brief metadata locks) and use PostgreSQL `CREATE INDEX CONCURRENTLY` outside transactions—verifying retry logic cleans up any `INVALID` index left by a failed run.

**Limits:** Strictly additive tolerated changes (nullable column, optional JSON key), hand-edited user configs adding optional keys, disposable version-prefixed caches, and stop-the-world single-instance deploys need no multi-deploy ceremony.

**Example:** Switching a session codec writer in one deploy logs out users hitting older pods, while unconditional `UPDATE users SET role_v2 = map(role_v1)` overwrites concurrent new writes. Dual-read before cutover plus batched `WHERE role_v2 IS NULL` backfills prevent both.
