---
id: backend-engineering.data.align-transactions-and-write-semantics
title: Propagate Transaction Executors and Scope Atomic Commits Cleanly
stage: design
severity: warn
tech_stack: [backend]
applies_when: defining database transaction boundaries, propagating transaction handles or sessions across repositories, keeping remote I/O out of transactions, or enforcing batch all-or-nothing rollback
anti_patterns:
  - id: backend-engineering.data.leaked-executor-or-long-tx
    name: Run queries outside the active transaction or hold transactions across external I/O
    description: Calling the root pool or default repository inside a transaction silently executes writes outside rollback scope, while holding a transaction open across remote calls exhausts connection pools.
    severity: warn
---

**Decision:** Scope DB transactions tightly to local writes that must commit/roll back together, thread the **same transaction handle** through every participating repository/helper, and keep slow remote I/O outside open transactions.
- **Verify transaction executor propagation end to end:** Opening a transaction (`BEGIN`, `db.BeginTx`, `prisma.$transaction(tx => ...)`, SQLAlchemy session) while an inner repository or hook calls root `pool.query()`, `*sql.DB`, or the default global session silently auto-commits those writes outside rollback—and can deadlock on locks held by the open tx or exhaust small pools. Pass the tx executor explicitly everywhere.
- **Keep remote I/O outside open transactions—and watch stale pre-checks:** Never call external HTTP APIs, email, or remote queues while holding an open DB transaction or row lock. Run remote pre-checks before `BEGIN` (re-verifying or guarding atomically on write since pre-checks can go stale), and commit local state + outbox before post-commit external calls.
- **Batch atomicity & guaranteed rollback:** For all-or-nothing batches, run all checks and writes on one shared tx handle (not a loop over an auto-committing helper) and still guard concurrent writes with locks/conditional predicates. Ensure exceptions, early returns, panics, and cancelled contexts always run `ROLLBACK` and release the connection.

**Limits:** Bulk imports or best-effort jobs contracting partial progress may commit in bounded chunks to avoid lock contention/WAL bloat; sparse `PATCH` parsing belongs to ingress parsing.

**Example:** Go code updates `orders` on `tx` then calls `inventoryRepo.Reserve(ctx, item)` which still uses `r.db` (`*sql.DB`); when `tx.Rollback()` runs, inventory stays reserved or deadlocks on `tx`'s lock. Passing `tx` (or a `tx`-scoped repo) keeps both writes atomic.
