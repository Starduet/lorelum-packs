---
id: backend-engineering.data.guard-search-index-and-read-replica-lag
title: Handle Lag and Sync Drift Across Read Replicas and Derived Read Projections
stage: design
severity: warn
tech_stack: [backend]
applies_when: routing reads to asynchronous database read replicas, syncing primary writes to derived read stores (search indexes, materialized views, denormalized read tables, vector stores, or CQRS projections), or reading immediately after a mutation
anti_patterns:
  - id: backend-engineering.data.read-lagging-replica-or-unordered-index-sync
    name: Assume read replicas or derived read projections reflect primary writes immediately and in order
    description: Reading from a lagging replica right after a write returns 404 or stale permissions, and non-transactional or unversioned projection updates leave phantom deleted items or let older snapshots overwrite newer state.
    severity: warn
---

**Decision:** Never assume asynchronous read replicas or derived read projections (search indexes, materialized views, denormalized/CQRS tables, vector stores) are immediately consistent with primary writes—route read-your-own-writes and security-critical reads to the primary (or an LSN-verified replica), publish projection updates durably, and match ordering/tombstone guards to snapshot vs. incremental updates.
- **Protect read-after-write & security-critical reads from replica lag:** After mutating a record (or revoking permissions, updating auth/billing state, or immediately redirecting to `GET /items/:id`), querying a lagging replica returns `404` or stale authorization. Route auth/permission checks, write-validation reads, and strict read-your-own-writes flows to the **primary**—or if waiting for a target commit's replication LSN/watermark on a replica, verify the LSN on the **same replica** and acquire a **new snapshot after replay completes** (checking LSN inside an already-open `REPEATABLE READ` transaction still reads the old snapshot!). Short time-based primary stickiness is a bounded heuristic (lag can exceed the window), not a hard guarantee.
- **Keep derived projections durable across crashes:** Updating the primary DB and then calling a search index, vector store, or read-model update inline in the handler loses updates and deletes on crashes or blips—leaving deleted/revoked records visible indefinitely. Drive derived projections from a transactional outbox or CDC stream paired with periodic reconciliation/backfill.
- **Guard out-of-order projection writes & retain delete tombstones long enough:** For **full state-replacement snapshots**, gate writes on a monotonic `version`/`updated_seq` (e.g., Elasticsearch `version_type=external` or `WHERE projected_version < $new_version`) so delayed older snapshots are ignored (do **not** drop older **incremental delta** events—apply/deduplicate them in order or rebuild from authoritative state). Retain delete tombstones longer than the maximum possible out-of-order replay/rebuild window (or re-verify against the primary authoritative store) so delayed events cannot resurrect deleted records.

**Limits:** Eventually-consistent analytics dashboards, public browse feeds, and single-primary apps with no read replicas or derived read stores do not need LSN stickiness or CDC projection pipelines.

**Example:** A user deletes a confidential record on primary Postgres; the inline search-index delete times out and a delayed earlier indexing job re-inserts revision 3, keeping the deleted doc searchable. Transactional outbox/CDC projection + retained delete tombstones + monotonic snapshot version guards prevent phantom results.
