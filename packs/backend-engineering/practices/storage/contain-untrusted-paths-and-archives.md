---
id: backend-engineering.storage.contain-untrusted-paths-and-archives
title: Contain Untrusted Filesystem Paths and Archives Against Traversal and TOCTOU
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: resolving user- or archive-supplied filesystem paths, extracting zip or tar archives, or serving and writing files under a root directory from untrusted input
anti_patterns:
  - id: backend-engineering.storage.prefix-check-or-toctou-path-escape
    name: Rely on string prefix checks, unnormalized lexical checks, or final-component-only open flags
    description: Checking path.startsWith(baseDir) fails on sibling directories, lexical checks fail on unnormalized .. segments, and check-then-open or multi-segment openat + O_NOFOLLOW still allows symlink traversal on mutable trees.
    severity: warn
---

**Decision:** Match directory containment to the actual OS and directory-tree threat model: normalize before checking containment on trusted static trees, enforce step-by-step or kernel root-confined opens on concurrently mutable trees (TOCTOU), and validate every archive entry type, link target, overwrite policy, and extraction budget.
- **Static, trusted directory trees (normalize first, never raw string prefixes):** `target.startsWith("/app/data")` is bypassed by `/app/data-evil/secret`. Furthermore, lexical checks like Python `Path.is_relative_to()` do **not** collapse `..` segments or symlinks by themselves—always canonicalize/resolve both root and target (`realpath` / `Path.resolve()`) *before* checking separator-aware containment, and reject null bytes, unexpected absolute paths, and OS-specific prefixes/device names (Windows `C:\`, `C:foo`, `\\server\share`, `\\?\`, reserved names like `CON`/`NUL`).
- **Concurrently mutable directory trees (close symlink & rename TOCTOU):** Resolving `realpath` and then calling `open()` in a second syscall proves containment only at check time. Passing a multi-segment relative path (`sub/dir/file`) to `openat(dirfd, path, O_NOFOLLOW)` blocks a symlink only on the **final** component, not intermediate directories. On mutable trees, prefer kernel/platform root-confined APIs—such as Go 1.24+ `os.Root` or Linux-specific `openat2(..., RESOLVE_BENEATH)` (Linux-only, not portable POSIX)—or isolate work into a private directory untrusted actors cannot mutate. Explicit **component-by-component** `openat` traversal from a pinned root FD (rejecting absolute paths and `.`/`..`/empty segments, using `O_DIRECTORY | O_NOFOLLOW` on intermediate dirs and `O_NOFOLLOW` on the final file) closes symlink TOCTOU **provided** concurrent actors cannot `rename` an already-opened intermediate directory outside the root.
- **Untrusted archive extraction (Zip Slip, symlinks, special files & bombs):** For `.zip`/`.tar`/`.tgz`, normalize and check every member path under the extraction root, reject or disable symlink/hardlink entries and special files (FIFOs/device nodes), prevent extracting through a symlink created by an earlier archive entry, define overwrite rules explicitly, and cap file count plus **actual streamed decompressed bytes** (never trusting forged archive header sizes).

**Limits:** Fixed internal paths built strictly from compile-time constants or validated alphanumeric/UUID IDs in a private non-shared directory do not need root-confined FD traversal.

**Example:** An extractor calls `Path(candidate).is_relative_to(root)` without resolving `..` (lexical bypass) or runs `openat(rootfd, "a/b/c", O_NOFOLLOW)` on a shared workspace where another job swaps `a` for a symlink to `/etc`. Canonicalizing before containment on static trees—and using Go `os.Root`, Linux `openat2(RESOLVE_BENEATH)`, private roots, or component-by-component `openat` (when dirs cannot be moved out of root) on mutable trees—closes these bypasses.
