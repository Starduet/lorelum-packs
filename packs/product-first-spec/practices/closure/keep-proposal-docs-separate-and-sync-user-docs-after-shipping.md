---
anti_patterns:
  - description: Publishing proposed commands or APIs into live user docs before code lands causes users to run nonexistent workflows, while leaving temporary change briefs scattered in active search paths or forgetting localized user docs creates immediate drift and misleads future Agents.
    id: product-first-spec.closure.premature-or-unsynced-documentation-lifecycle
    name: Premature doc publishing, stale user docs, or uncleaned temporary briefs
    severity: warn
applies_when: deciding whether to edit live user documentation during planning versus after shipping, syncing existing repository docs or specs after real-path verification passes, and cleaning up temporary Behavior Brief files without heavy archive tooling
id: product-first-spec.closure.keep-proposal-docs-separate-and-sync-user-docs-after-shipping
severity: warn
stage: closure
tech_stack:
  - spec-driven-development
title: Keep Proposals Out of Live Docs, Sync Shipped Docs, and Clean Up Temporary Briefs
---

**Decision:** Keep unshipped Behavior Briefs out of live user documentation, update every maintained
user-doc surface (and any existing repo contract doc) only after verified code ships, link doc
layers instead of duplicating them, and delete temporary brief files on closure so stale proposals
never pollute future search.

- **Keep unshipped briefs out of live user docs:** During planning and coding, keep the Behavior
  Brief in the PR description, conversation, or a temporary workspace draft. Never edit live website
  docs, quickstarts, or API references to present unshipped commands, flags, or endpoints as already
  available.
- **Sync maintained docs only after verification lands:** Once verified code ships, update every
  affected user guide across all maintained locales (e.g., English and Chinese) to match the
  actually shipped behavior and verbatim outputs. If the repository already maintains long-lived
  capability/contract docs, update only the affected current statements cleanly—never leave delta
  headers behind, and never force-create a new `specs/` tree where the repo does not maintain one.
- **Link doc layers instead of copying contracts:** Keep user guides (task-oriented workflows), any
  existing contract/reference docs (observable obligations), and maintainer docs (internal
  architecture and verification evidence) separate and cross-linked rather than copy-pasting
  requirement tables that drift.
- **Retire temporary briefs cleanly (plain Git, zero archive ceremony):** Delete any temporary brief
  Markdown file in the closing PR once shipped docs are updated—Git history and the PR body preserve
  provenance without leaving dozens of completed change folders for future Agents to mistake as
  current truth. If a change is abandoned unshipped, delete its temporary draft without touching
  live docs.

**Limits:** When a repo builds a clearly labeled preview site from an unmerged implementation PR
branch, updating user docs in that PR alongside verified code is fine—just never publish
unimplemented proposals ahead of code. Contract-preserving internal refactors need no user-doc edits
beyond confirming existing guides remain accurate.
