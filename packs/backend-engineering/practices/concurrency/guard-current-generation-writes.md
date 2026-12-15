---
id: backend-engineering.concurrency.guard-current-generation-writes
title: Guard State Transitions and Concurrent Writes with Atomic Predicates
stage: design
severity: warn
tech_stack: [backend]
applies_when: updating mutable database records, job or export statuses, or state-machine transitions where conditional writes, retries, or delayed async callbacks could overwrite newer state or cause lost updates
anti_patterns:
  - id: backend-engineering.concurrency.stale-result-overwrite
    name: Let a stale or unconditional write overwrite current state
    description: Reading state before an await or external call and writing back unconditionally by ID—or assuming Repeatable Read or locking an unchanged parent row under snapshot isolation prevents write skew—corrupts invariants.
    severity: warn
---

**Decision:** Enforce state transitions and concurrency invariants **in the final atomic write** (conditional `UPDATE ... WHERE`, CAS, DB constraints, verified lock-and-reread protocols, or `SERIALIZABLE` isolation with full-transaction retry)—never via a pre-`await` read or unverified snapshot-isolation assumptions.
- **Do not confuse mutex locking with snapshot refresh (PG `REPEATABLE READ` write skew):** PostgreSQL `REPEATABLE READ` uses a fixed transaction snapshot—two transactions reading the same condition and updating different rows both commit with **no conflict error** (write skew). **Critically, locking an unchanged parent row (`SELECT ... FOR UPDATE`) under PostgreSQL `REPEATABLE READ` does NOT refresh the waiting transaction's snapshot**: T2 waits, acquires the lock, still sees the old count in its frozen snapshot, and breaks the invariant. To prevent cross-row write skew safely: (1) under `READ COMMITTED`, lock the shared parent/guard row **first** and re-read + verify the invariant in a subsequent statement (all writers following the same lock protocol); (2) under `REPEATABLE READ`, **mutate** the shared guard/version row so PostgreSQL raises a real write conflict and retry the **entire** transaction; or (3) use DB constraints or `SERIALIZABLE` with full-transaction retry. In MySQL InnoDB `REPEATABLE READ`, non-locking reads also differ from locking writes, so read-then-unconditional-write still loses updates.
- **Interpret zero affected rows per engine and driver:** `0` affected rows is not a SQL error and varies by engine: PostgreSQL counts matched rows even when values did not change (`BEFORE UPDATE` triggers can suppress rows); MySQL defaults to changed rows unless `CLIENT_FOUND_ROWS` is set; ORMs may raise exceptions instead. Inspect actual engine/driver semantics before mapping `0` to stale/idempotent/`409`/`404`.
- **Prevent resurrection & torn state:** Delayed ORM `save()` can recreate deleted rows or match a reset `version = 1`; use update-only writes and non-reused run/incarnation IDs where needed, and update coupled invariant fields (`status` + `result`) in one transaction.

**Limits:** Intentional last-write-wins fields (heartbeats), explicit reopen transitions, or paths already serialized by one verified writer covering the whole invariant need no extra version columns.

**Example:** Two on-call engineers under Postgres `REPEATABLE READ` both see `COUNT(*) = 2`, lock the unchanged `shifts` row sequentially, and still each set their own row `active = false` because T2's frozen snapshot never refreshed—leaving zero on-call. Locking `shifts` under `READ COMMITTED` before counting, updating `shifts.version` under `REPEATABLE READ` with full-tx retry, or running `SERIALIZABLE` with full-tx retry closes the skew.
