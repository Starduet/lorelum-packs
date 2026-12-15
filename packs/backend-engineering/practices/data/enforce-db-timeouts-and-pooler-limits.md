---
id: backend-engineering.data.enforce-db-timeouts-and-pooler-limits
title: Enforce DB Statement/Lock Timeouts and Respect Transaction-Pooler Protocol Limits
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: configuring database lock, statement, or idle-transaction timeouts, running live DDL migrations, or deploying behind transaction-mode connection poolers such as PgBouncer or RDS Proxy
anti_patterns:
  - id: backend-engineering.data.unbounded-ddl-lock-queue-or-pooler-break
    name: Run live DDL without lock timeouts, leave unbounded queries/idle tx, or assume session state on transaction poolers
    description: Waiting indefinitely for conflicting DDL locks queues blocked queries and exhausts app pools, idle transactions stall vacuum/cleanup, and transaction poolers break session-scoped DB features.
    severity: warn
---

**Reminder:** Bound database lock waits, query runtimes, and idle transactions per engine—and never rely on session-scoped DB state behind transaction-mode connection poolers.
- **Engine-specific lock, statement & idle-tx timeouts:** In PostgreSQL, DDL lock levels vary by subcommand (e.g., `ALTER TABLE ... ADD COLUMN` or `ADD CHECK ... NOT VALID` takes `ACCESS EXCLUSIVE`, whereas `ADD FOREIGN KEY ... NOT VALID` takes `SHARE ROW EXCLUSIVE`)—when a DDL waits behind a long-running query, conflicting requests on that table queue behind it and can cascade into app pool exhaustion. Wrap live DDL in a short `lock_timeout` (e.g., 2–5s) with backoff retries, and set OLTP `statement_timeout` + `idle_in_transaction_session_timeout` (preventing runaway queries and leaked transactions blocking autovacuum/MVCC cleanup). In MySQL, account for metadata locks (`lock_wait_timeout`), `innodb_lock_wait_timeout`, and `max_execution_time` (note MySQL `max_execution_time` caps read-only `SELECT`s only, not DML/DDL—bound writes via batching or external query cancellation).
- **Transaction-mode pooler limits (PgBouncer / RDS Proxy):** Transaction pooling does **not** guarantee consecutive transactions use the same backend session (and proxies like RDS Proxy pin sessions when session-level state is used, degrading pooling). Avoid relying on session-scoped `SET` (use `SET LOCAL`), session advisory locks (use `pg_advisory_xact_lock`), session temp tables, `LISTEN` subscriptions (note `NOTIFY` inside a tx is a send, whereas `LISTEN` requires a persistent session), or unconfigured named prepared statements.

**Limits:** Dedicated direct-connection migration runners or offline analytics replicas legitimately raise `statement_timeout` higher than OLTP app pools (while keeping `lock_timeout` on live-table DDL).
