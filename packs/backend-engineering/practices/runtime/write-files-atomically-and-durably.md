---
id: backend-engineering.runtime.write-files-atomically-and-durably
title: Write Persistent Local Files Atomically Without Assuming Durability or Locking
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: writing or updating persistent local state, metadata, credentials, or application-managed config files where a crash, concurrent reader, or partial write could corrupt the file
anti_patterns:
  - id: backend-engineering.runtime.truncate-state-file-in-place
    name: Overwrite persistent state files in place or overclaim what atomic rename guarantees
    description: Truncating persistent files in place exposes half-written data on crash, while assuming rename alone prevents multi-writer lost updates or guarantees power-loss durability leaves real failure modes open.
    severity: warn
---

**Decision:** Write persistent local files via a unique temp file in the **same directory** plus atomic replace for reader visibility, while handling power-loss durability, Windows replace quirks, and multi-writer locking separately.
- **Same-directory temp file + replace:** Never truncate persistent JSON/TOML/metadata files in place (`fs.writeFile`, `open("w")`) where crashes or readers see half-written/empty files. Write to a unique temp file on the same mount, close it, and replace (`os.replace`/`fs.rename`). For secret/credential files, set restrictive permissions at temp-file creation (`0600` on POSIX / ACLs on Windows), never `chmod` after writing world-readable.
- **Visibility ≠ power-loss durability or Windows sharing:** Atomic rename guarantees readers see old or new complete content—not power-loss survival. On POSIX, power-loss durability requires `fsync` on the temp file before rename **and** `fsync` on the parent directory afterward (does not generalize to Windows). On Windows, replacing an open file can fail with sharing errors—handle retry or sharing flags when concurrent readers exist.
- **Rename does not stop multi-writer lost updates:** Two concurrent read-modify-write processes still lose one writer's update (last rename wins)—use a file lock, single writer owner, or SQLite/transactional store when concurrent writers exist.

**Limits:** Append-only logs and regenerable scratch/cache outputs do not need temp-file + rename ceremony; match durability and locking to reachable failure modes.

**Example:** A CLI daemon updates `state.json` via `open("state.json", "w")`; a crash leaves a zero-byte file breaking future runs. Same-directory temp file + `fsync` (as required) + `os.replace` preserves complete files, plus a lock or SQLite if multiple writers exist.
