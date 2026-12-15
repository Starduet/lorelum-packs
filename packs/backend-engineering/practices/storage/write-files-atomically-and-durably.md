---
id: backend-engineering.storage.write-files-atomically-and-durably
title: Write Persistent Local Files Atomically Without Assuming Durability or Locking
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: writing or updating persistent local state, metadata, credentials, or application-managed config files where a crash, concurrent reader, or partial write could corrupt the file
anti_patterns:
  - id: backend-engineering.storage.truncate-state-file-in-place
    name: Overwrite persistent state files in place or overclaim what atomic rename guarantees
    description: Truncating persistent files in place exposes half-written data on crash, while assuming rename alone prevents multi-writer lost updates or guarantees power-loss durability leaves real failure modes open.
    severity: warn
---

**Reminder:** Write persistent local files via a unique **same-directory** temp file + atomic replace (`os.replace`/`fs.rename`) with checked I/O errors, without overclaiming durability or concurrency guarantees.
- **Permissions, errors & platform durability boundaries:** Set restrictive permissions on secret files **at temp-file creation** (`0600` POSIX / Windows ACLs, preserving required metadata/ACLs when updating existing files) and check `write`/`close`/`fsync`/disk-full (`ENOSPC`) errors before replacing (removing orphaned temps on failure). Atomic rename ensures reader visibility (complete old or new file), **not** universal power-loss durability: temp-file + parent-dir `fsync` is a common Unix/Linux local-FS crash protocol (not a universal POSIX or network-FS guarantee, and not directly portable to Windows), and Windows replace can fail on open target handles (handle sharing/retry).
- **Multi-writer lost updates:** Two concurrent temp-file + rename writers still lose one update—protect the **entire read-modify-commit interval** with a file lock, single writer, or SQLite when multiple writers exist.

**Limits:** Append-only logs and regenerable scratch/cache outputs do not need temp-file + rename ceremony.
