---
id: backend-engineering.storage.design-sqlite-and-local-database-concurrency
title: Configure SQLite and Embedded Local Databases for Concurrent Access and Safe Backups
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: using SQLite or embedded local databases in desktop apps, CLIs, background daemons, edge workers, or single-node services where multiple threads, connections, or processes read and write the same database file
anti_patterns:
  - id: backend-engineering.storage.sqlite-busy-or-corrupt-copy
    name: Use default rollback journal or deferred write transactions without busy_timeout, or copy live WAL files raw
    description: Relying on SQLite defaults under concurrent readers/writers triggers immediate SQLITE_BUSY errors on lock upgrades, long readers stall WAL checkpoints indefinitely, and raw file copies of live WAL databases produce corrupted backups.
    severity: warn
---

**Decision:** Treat SQLite as a **single-writer** embedded engine—configure WAL mode, `busy_timeout`, and per-connection pragmas intentionally; start write transactions with `BEGIN IMMEDIATE`; keep read transactions short so WAL checkpoints complete; and use SQLite's online backup API or `VACUUM INTO` rather than raw file copies.
- **Avoid `SQLITE_BUSY` surprises (WAL, `busy_timeout`, `BEGIN IMMEDIATE`):** Enable `PRAGMA journal_mode = WAL` (readers do not block writers and writers do not block readers) and set `PRAGMA busy_timeout = <ms>` plus `PRAGMA foreign_keys = ON` on **every opened connection** (per-connection settings, not persisted in the DB file except `journal_mode`). Start **read-then-write** transactions with **`BEGIN IMMEDIATE`**—under default `BEGIN` (`DEFERRED`), a transaction acquires no lock at `BEGIN`, starts a read snapshot on the first `SELECT`, and then fails immediately with `SQLITE_BUSY` / `SQLITE_BUSY_SNAPSHOT` **without waiting for `busy_timeout`** if another writer commits before the upgrade to write (requiring a full transaction restart).
- **Serialize writers & prevent unbounded WAL growth:** Even in WAL mode, SQLite permits only **one writer at a time**—in multi-threaded apps, funnel writes through a dedicated single-writer connection/pool (`max_connections = 1` for writers, separate pool for readers) and handle transient `SQLITE_BUSY` retries across multi-process access (e.g., desktop GUI + background CLI). Never hold open read transactions or unclosed cursors across slow network calls or user idle time—a pinned reader impedes WAL checkpoint completion and WAL reset, letting the WAL grow unboundedly.
- **Back up safely & respect filesystem boundaries:** Never copy `.db` with `cp`/tar while connections are open without coordinating `-wal` (a raw copy misses **committed-but-uncheckpointed** WAL frames or captures a torn snapshot)—use SQLite's Online Backup API or `VACUUM INTO 'backup.db'`. Do not share live multi-host SQLite databases over network filesystems (NFS/SMB/EFS): beyond network file-locking hazards, **WAL mode fundamentally requires same-host shared memory (`-shm`)** and corrupts across hosts even on reliable NFSv4.

**Limits:** Purely single-process, single-connection batch scripts reading an immutable SQLite archive need no WAL or separate writer pool; short-lived ephemeral caches may trade `PRAGMA synchronous = NORMAL` (standard with WAL) for speed while knowing OS power-loss durability differs from `FULL`.

**Example:** A desktop app and its CLI companion share one SQLite DB using default `BEGIN` read-then-write transactions and a 10-connection pool; concurrent writes hit instant `SQLITE_BUSY` despite `busy_timeout=5000`, and a raw `cp app.db` misses committed-but-uncheckpointed `-wal` frames. Switching to WAL + `BEGIN IMMEDIATE` + a single-writer pool (with multi-process retry) and `VACUUM INTO` fixes both.
