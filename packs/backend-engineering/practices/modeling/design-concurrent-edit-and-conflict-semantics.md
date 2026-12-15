---
id: backend-engineering.modeling.design-concurrent-edit-and-conflict-semantics
title: Design Optimistic Concurrency and Conflict Semantics for User and Config Edits
stage: design
severity: warn
tech_stack: [backend]
applies_when: designing collaborative documents, admin settings, form saves, config editors, or REST/GraphQL update endpoints where multiple users, tabs, or clients can edit the same resource concurrently
anti_patterns:
  - id: backend-engineering.modeling.silent-last-write-wins-clobber
    name: Overwrite whole resources blindly without checking the caller's base version
    description: Accepting full-object PUT/PATCH updates without a baseline version, ETag, or merge policy lets a stale browser tab or parallel editor silently erase another user's intervening changes.
    severity: warn
---

**Decision:** For resources editable by multiple users, tabs, or automations, make the **conflict resolution contract explicit**—require a caller baseline version (`If-Match`/ETag or `expectedVersion`) for atomic check-and-save, or choose deliberate field-level merge, LWW, or CRDT/OT semantics rather than accidental full-object clobbering.
- **Guard user edits with explicit base versions & actionable `409`/`412` conflicts:** Accept the caller's observed revision via HTTP `If-Match` (RFC 9110) or a `version`/`revision` field and enforce `WHERE id = $1 AND version = $2` atomically on update. Return `412 Precondition Failed` (for failed `If-Match`) or `409 Conflict` with enough current state or version metadata for clients to reload, diff, or rebase cleanly—never silently overwrite newer changes from a stale form.
- **Choose the right conflict strategy per domain:**
  - **Optimistic lock + reject:** Best for admin policies, permissions, workflows, and financial/config records where merging two conflicting intents blindly is dangerous.
  - **Field-level sparse PATCH:** Reduces accidental collisions on independent fields (one user edits `title`, another edits `tags`), provided fields have no cross-field invariant and omitted fields are preserved.
  - **CRDT / OT / server-ordered ops:** Needed for real-time multi-cursor collaborative text/canvas editing where rejecting concurrent keystrokes breaks UX.
  - **Explicit Last-Write-Wins (LWW):** Acceptable only when overwriting is truly harmless (presence heartbeat, cursor position, draft preview preference) and documented.
- **Guard against ABA and clock drift:** Use **monotonic server-assigned version numbers** (or unique per-write nonces) to prevent ABA (`A -> B -> A` matching a stale check); opaque content hashes/ETags avoid clock drift and detect representation changes (but are **not** ABA-safe). Never compare client-supplied timestamps (`updatedAt`) whose clocks drift across devices.

**Limits:** Single-writer ephemeral state, idempotent overwrite-by-design blobs (e.g., uploading a new avatar), and append-only records do not need interactive merge or conflict-resolution protocols.

**Example:** Admin A opens tenant SSO settings (v3), Admin B enables MFA enforcement (v4), and Admin A saves a changed logo URL via full-object `PUT`, silently turning MFA back off. Requiring `If-Match: "v3"` (returning `412` with current v4 state) or enforcing versioned field-level patches stops stale tabs from reverting unrelated security edits.
