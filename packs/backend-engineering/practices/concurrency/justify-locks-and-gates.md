---
id: backend-engineering.concurrency.justify-locks-and-gates
title: Justify Locks, Gates, and Row Locks Against Real Invariants and Release Paths
stage: design
severity: warn
tech_stack: [backend]
applies_when: adding, changing, or removing a mutex, lock, busy flag, semaphore, queue admission gate, distributed lease, or database row lock (such as SELECT FOR UPDATE) around shared backend state or operations
anti_patterns:
  - id: backend-engineering.concurrency.guard-imagined-conflicts
    name: Guard normal work against an unestablished race
    description: A global lock or busy gate serializes or rejects independent requests without establishing a reachable conflict or capacity contract.
    severity: warn
  - id: backend-engineering.concurrency.guard-without-release
    name: Acquire a gate without a complete release path
    description: An error, cancellation, early return, missing callback, or wait cycle leaves a lock or gate held and prevents subsequent work from progressing.
    severity: warn
---

**Decision:** Prove the concrete shared invariant (two concurrent calls from the same or different paths, the shared resource, and the breaking interleaving) or an explicit capacity contract before adding a lock/gate; prefer DB constraints or conditional writes, scope narrowly, and guarantee release on every exit path.
- **Verify SQL lock semantics on the target engine:** Process-local mutexes do not protect other replicas. In PostgreSQL, `SELECT ... FOR UPDATE` locks matched existing rows only (no gap locks)—finding no row will not block concurrent `INSERT`s under `READ COMMITTED` or `REPEATABLE READ` (use `UNIQUE`, an explicit parent-row lock under `READ COMMITTED` / mutated guard row under `REPEATABLE READ` covering all writers, or `SERIALIZABLE` with full-tx retry). MySQL InnoDB lock ranges depend on index path and isolation level (`REPEATABLE READ` gap/next-key locks can deadlock inserts). Locks end at commit/rollback.
- **Keep unjustified guards off slow I/O & check admission vs. execution:** Avoid holding locks or busy flags across slow network calls or `.await` unless the serialized protocol explicitly requires it (e.g., an exclusive single-flight token refresh, serial device/stream connection, or deliberate rate/capacity gate) and the wait graph + timeout are bounded. Reserve capacity at queue admission only when bounding queued work too, ensuring admitted work cannot block in-flight work.
- **Guarantee release & separate lease release from fencing:** Trace success, early return, error, timeout, cancellation, shutdown, and missing callbacks. Release distributed leases atomically—Redis Lua compare-and-delete or Redis 8.4+ `DELEX key IFEQ token` (plain `DELEX` or `GET`+`DEL` can delete a newer lease). Atomic release stops deleting a new lease; resource-side fencing tokens or conditional writes are still needed to stop a paused expired holder writing.
- **Deadlock cycles vs. intentional serialization:** Report deadlock only with a reachable wait cycle (including non-reentrant re-acquisition). Blocking unrelated traffic without a cycle is a defect when it violates throughput/concurrency contracts—not when a global capacity cap or maintenance lock intentionally serializes work.

**Limits:** Keep serialization for truly single-writer resources (hardware devices, non-concurrent local manifests). In review, an undocumented lock warrants a question unless a reachable failure sequence exists.

**Example:** A global `busy` flag rejects unrelated jobs during a remote call and resets only on success; one error locks the service permanently. Releasing on every exit path—and removing the global flag when no shared invariant or capacity cap exists—restores progress.
