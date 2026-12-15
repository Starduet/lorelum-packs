---
id: backend-engineering.state.guard-current-generation-writes
title: Guard State Transitions and Concurrent Writes with Atomic Predicates
stage: design
severity: warn
tech_stack: [backend]
applies_when: updating mutable database records, job or export statuses, or state-machine transitions where conditional writes, retries, or delayed async callbacks could overwrite newer state or cause lost updates
anti_patterns:
  - id: backend-engineering.state.stale-result-overwrite
    name: Let a stale or unconditional write overwrite current state
    description: Reading state before an await or external call and writing back unconditionally by ID—or assuming Repeatable Read prevents all concurrent conflicts—lets obsolete or concurrent writers corrupt state.
    severity: warn
---

**Decision:** Enforce state transitions and concurrency guards **in the final atomic write** (conditional `UPDATE ... WHERE`, CAS, DB constraints, invariant-covering locks, or verified `SERIALIZABLE` with full-tx retry)—never via a pre-`await` read or unverified snapshot-isolation assumptions.
- **Do not treat `REPEATABLE READ` as universal serialization:** PostgreSQL `REPEATABLE READ` is snapshot isolation—two transactions reading the same condition and updating different rows both commit with **no conflict error** (write skew), breaking cross-row invariants even with retry loops. MySQL InnoDB `REPEATABLE READ` mixes snapshot reads with current locking writes, so read-then-unconditional-write still loses updates. Put expected version, run ID, and allowed states in `UPDATE ... WHERE`, lock the owning row, or use `SERIALIZABLE` retrying the **entire** transaction.
- **Interpret zero affected rows per engine and driver:** `0` affected rows is not a SQL error and varies by engine: Postgres counts matched rows even if unchanged (`BEFORE UPDATE` triggers can suppress rows); MySQL defaults to changed rows unless `CLIENT_FOUND_ROWS` is set; ORMs may throw instead. Check actual driver semantics before mapping `0` to stale/idempotent/`409`/`404`—never assume success just because SQL did not throw.
- **Prevent resurrection & torn state:** Delayed ORM `save()` can recreate deleted rows or match reset `version = 1`; use update-only writes and non-reused run/incarnation IDs where needed, and update coupled invariant fields (`status` + `result`, balance + version) in one transaction.

**Limits:** Intentional last-write-wins fields (heartbeats), explicit reopen transitions, or paths already serialized by one verified writer covering the whole invariant need no extra version columns.

**Example:** Two on-call engineers both see `COUNT(*) = 2` under Postgres `REPEATABLE READ` and each sets their own row `active = false`—both commit, leaving zero on-call. Locking the owning `shift` row (`FOR UPDATE`) or `SERIALIZABLE` with full-tx retry prevents write skew; `WHERE id = $1 AND run_id = $2 AND status = 'running'` stops stale job callbacks overwriting cancellation.
