---
id: backend-engineering.runtime.contain-untrusted-paths-and-archives
title: Contain Untrusted Filesystem Paths and Archives Against Traversal and TOCTOU
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: resolving user- or archive-supplied filesystem paths, extracting zip or tar archives, or serving and writing files under a root directory from untrusted input
anti_patterns:
  - id: backend-engineering.runtime.prefix-check-or-toctou-path-escape
    name: Rely on string prefix checks or check-then-open canonicalization on mutable trees
    description: Checking path.startsWith(baseDir) is bypassed by sibling directories, and resolving realpath before a separate open still fails when symlinks or directories can change between check and use.
    severity: warn
---

**Decision:** Never validate directory containment with string prefix checks; use separator-aware canonical checks only on trusted static trees, and root-confined open APIs whenever directories or symlinks can change concurrently (TOCTOU).
- **Reject string prefixes & platform escapes:** `target.startsWith("/app/data")` is bypassed by `/app/data-evil/secret`. Use separator-aware relative checks (`Path.is_relative_to`, `path.relative` verifying no `..` prefix/absolute escape) and reject null bytes, Windows drive/UNC prefixes (`C:\`, `\\server\share`), and unexpected absolute paths.
- **Close TOCTOU on mutable directory trees:** `realpath`/`filepath.EvalSymlinks` followed by a separate `open()` proves containment only at check time—another process or concurrent upload can swap a symlink in between. On concurrently mutable trees, enforce containment **at open/write time** using root-confined APIs (Go 1.24+ `os.Root`, POSIX `openat2(..., RESOLVE_BENEATH)` or step-by-step `openat` + `O_NOFOLLOW`).
- **Guard archive extraction (Zip Slip & symlinks):** Validate every `.zip`/`.tar`/`.tgz` member's normalized path against the target root, reject symlink/hardlink entries escaping the root (and extracting through previously extracted symlinks), and cap total extracted bytes and file count.

**Limits:** Fixed internal paths built strictly from compile-time constants or validated alphanumeric/UUID IDs in a non-shared directory do not need `openat2` machinery.

**Example:** `os.path.realpath(p).startswith(export_dir)` is bypassed by `/exports-bak/secret`, and even `Path.is_relative_to` before `open()` races against concurrent symlink swaps in multi-tenant workspaces. Separator-aware checks on static trees—and `os.Root`/`openat` + `O_NOFOLLOW` on mutable trees—close both.
