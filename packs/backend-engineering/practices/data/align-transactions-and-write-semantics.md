---
id: backend-engineering.data.align-transactions-and-write-semantics
title: Verify Transaction Ownership and Scope Atomic Commits Cleanly
stage: design
severity: warn
tech_stack: [backend]
applies_when: scoping SQL/ORM database transactions, verifying every helper participates in the active transaction handle or ambient session, keeping remote I/O out of transactions, or enforcing batch atomicity
anti_patterns:
  - id: backend-engineering.data.leaked-executor-or-long-tx
    name: Run queries outside the active transaction or hold transactions across external I/O
    description: Calling an unrelated pool or separate session inside a transaction leaves writes outside rollback scope or deadlocks on held row locks, while holding transactions open across remote I/O exhausts pools.
    severity: warn
---

**Decision:** Scope DB transactions tightly to local writes that must commit/roll back together, verify that **every** helper or repository in that atomic unit executes on the **same underlying transaction** (whether threaded explicitly or via a verified ambient session), and keep slow remote I/O outside open transactions.
- **Verify actual connection, transaction, and commit ownership end to end:** Opening a transaction (`BEGIN`, `db.BeginTx`, `prisma.$transaction(tx => ...)`) while an inner helper runs on a separate root `pool.query()`, `*sql.DB`, or independent session silently escapes the transaction's rollback boundary—and can deadlock on row locks held by the open transaction or exhaust a small pool waiting for a second socket. (Note: frameworks like Django or scoped SQLAlchemy sessions may legitimately bind an ambient transaction—prove which connection and transaction each helper actually executes on, rather than assuming implicit sessions are wrong or assuming explicit `tx` handles are always used.)
- **Keep remote I/O outside open transactions—and watch stale pre-checks:** Never call external HTTP APIs, email, or remote queues while holding an open DB transaction or row lock. Run remote pre-checks before `BEGIN` (re-verifying or guarding atomically on write since pre-checks can go stale), and commit local state (plus a durable outbox record when a post-commit external effect requires reliable delivery not otherwise guaranteed) before external calls.
- **Batch atomicity, guaranteed rollback, post-commit caches & ambiguous `COMMIT` retries:** For all-or-nothing batches, run all checks and writes inside one shared transaction and still guard concurrent writes with locks/conditional predicates. Ensure exceptions, early returns, panics, and cancelled contexts always run `ROLLBACK` and release the connection. Never publish IDs or entities created inside an uncommitted transaction into shared caches (in-memory or distributed) until `COMMIT` succeeds (discard staged entries on rollback so later items never reuse dangling IDs). Distinguish **definite rollback/conflict** (e.g., serialization failure—safe to retry full tx) from **ambiguous `COMMIT` outcome** (connection drops after `COMMIT` is sent, e.g. PostgreSQL `08007`/`40003`—calling `Rollback()` does not undo an already-committed tx, so retrying non-idempotent writes requires a stable business idempotency key or status lookup first).

**Limits:** Bulk imports or best-effort jobs contracting partial progress must match commit granularity to their fault-isolation unit—batched SQL chunks for bulk ETL, or per-item/per-aggregate transactions when one bad record must not roll back valid siblings; sparse `PATCH` parsing belongs to ingress parsing.

**Example:** Go code updates `orders` on `tx` then calls `inventoryRepo.Reserve(ctx, item)` which still uses `r.db` (`*sql.DB`); when `tx.Rollback()` runs, inventory stays reserved or deadlocks on `tx`'s lock. Passing `tx` (or a verified ambient tx-bound repo) keeps both writes atomic.
