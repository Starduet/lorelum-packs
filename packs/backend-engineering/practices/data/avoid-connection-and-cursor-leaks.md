---
id: backend-engineering.data.avoid-connection-and-cursor-leaks
title: Close Database Rows, Cursors, and Checked-Out Pool Connections Deterministically
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: checking out manual DB pool connections, iterating SQL rows or cursors (Go sql.Rows, Node pg pool.connect, Python psycopg/SQLAlchemy cursors), or holding multiple simultaneous pool connections
anti_patterns:
  - id: backend-engineering.data.leaked-rows-or-nested-pool-deadlock
    name: Leak checked-out connections/cursors, return broken tx sockets, or create pool wait cycles
    description: Forgetting rows.Close()/client.release() or misusing psycopg2 context managers exhausts pools, returning aborted tx sockets breaks future queries, and unbudgeted nested pool checkouts deadlock under concurrency.
    severity: warn
---

**Reminder:** Close every SQL `Rows` iterator, cursor, and checked-out pool connection on all exit paths, check iteration errors, and audit simultaneous pool checkouts for capacity starvation or wait cycles.
- **Language-specific release traps:** **Go:** `defer rows.Close()` right after checking query errors (note fully iterated `Rows` auto-close, but early returns/errors leak the connection; avoid `defer` inside long loops by extracting a helper) **and** check `rows.Err()` after `rows.Next()` so mid-stream errors are not mistaken for empty results. **Python:** `psycopg2`'s `with conn:` only commits/rolls back—it does **not** close or return the connection to the pool (explicitly close/putconn, or use `psycopg` v3 / SQLAlchemy pool context managers). **Node `pg`:** on an un-rolled-back transaction error, pass the error (`client.release(err)` / `release(true)`) so an `ABORTED` socket is destroyed rather than returned dirty.
- **Check nested pool checkouts against pool size:** Acquiring Connection B from the **same** pool while still holding Connection A (open tx or streaming cursor) creates a self-deadlock wait cycle once `N` concurrent requests fill a pool of size `N`. Thread the active tx/connection handle or finish reading first; if an independent side transaction genuinely needs a second connection, isolate it on a separate pool or verify concurrency bounds cannot exhaust the shared pool.

**Limits:** High-level single-statement pool helpers (`pool.query(...)`, single ORM calls) acquire and release automatically—flag only manual checkouts, long-lived cursors, and unclosed row iterators.
