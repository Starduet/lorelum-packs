---
anti_patterns:
  - description: Publishing proposed commands or APIs into live user documentation before implementation lands causes users to run nonexistent workflows, while shipping without updating every user-doc locale—or copy-pasting the full spec into maintainer docs—creates immediate documentation drift.
    id: product-first-spec.closure.premature-or-unsynced-documentation-lifecycle
    name: Proposals published prematurely or user docs left stale after shipping
    severity: warn
applies_when: deciding whether to edit published user documentation (website guides, API docs, localized user pages) during a proposal or after implementation ships, and how published user docs, maintainer docs, and canonical specs should avoid duplicating the same contract
id: product-first-spec.closure.keep-proposal-docs-separate-and-sync-user-docs-after-shipping
severity: warn
stage: closure
tech_stack:
  - spec-driven-development
title: Keep Proposals Out of Published Docs Until Shipped, Then Sync Cleanly
---

**Decision:** Keep unshipped proposals strictly inside the active change workspace, synchronize
every maintained published user-doc surface (including all locales) only after verified
implementation ships, and separate canonical specs, user guides, and maintainer docs by
cross-linking rather than copying.

- **Keep proposals out of live user docs:** During proposal and coding, keep product plans,
  proposals, and delta specs inside the active change workspace. Never edit live website docs, user
  guides, API references, or quickstarts to present unshipped commands, flags, or endpoints as
  already available.
- **Sync all maintained user-doc surfaces after shipping:** Once implementation is verified and
  lands, update every affected published user guide—across all maintained locales (e.g., English and
  Chinese)—to match the actually shipped behavior and outputs.
- **Link across the three doc layers instead of duplicating contracts:**
  - _Canonical living specs:_ single authority for externally observable obligations.
  - _Published user docs:_ task-oriented guides for real supported workflows.
  - _Maintainer docs:_ internal APIs, architecture rationale, and verification evidence. Link across
    layers rather than copy-pasting requirement tables that drift on the next change.

**Limits:** When a repo builds a clearly labeled preview site from an unmerged implementation PR
branch, updating user docs in that implementation PR alongside verified code is fine—just never
publish unimplemented proposal prose ahead of code. Contract-preserving internal refactors need no
user-doc edits beyond confirming existing guides remain accurate.
