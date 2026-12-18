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

## When to apply

Apply this Practice at two lifecycle points: first during proposal and active design (so unshipped
plans stay strictly inside the change workspace and never leak into published user documentation),
and again immediately after verified implementation lands (so all published user guides catch up
cleanly without duplicating the canonical spec or maintainer internals).

## Guidance

1. **Keep unshipped proposals inside the active change workspace:** During proposal and
   implementation, keep product plans (`product.md`), proposals, and change-scoped delta specs
   strictly inside the active change directory. Do not edit live user-facing documentation (website
   docs, user guides, API references, or quickstarts) to describe proposed commands, endpoints, or
   flags as if they already exist.
2. **Synchronize all maintained user-doc surfaces after implementation ships:** Once the feature is
   implemented and verified, update every affected published user guide—including all maintained
   user-doc locales (such as bilingual English and Chinese pages)—to match the actually shipped
   workflow and outputs.
3. **Separate the three long-lived documentation layers by cross-linking, not copying:**
   - **Canonical specs:** Single authoritative source of externally observable behavioral
     obligations.
   - **Published user docs:** Task-oriented guides for real supported user workflows.
   - **Maintainer docs:** Internal APIs, architecture rationale, and verification evidence. Link
     across layers when readers need deeper detail instead of copy-pasting the same requirement
     table into multiple documents that will drift apart on the next edit.

Stop when unshipped proposals stay inside the active change directory, and every shipped
user-visible change leaves all maintained user-doc locales accurate and linked—not
duplicated—against canonical specs and maintainer docs.

## Anti-pattern

While opening a proposal for a new `cache prune` command, an engineer adds a complete `cache prune`
guide to the live documentation site so everything looks done in one branch. Design review delays
the command for two releases and renames one flag, so users reading the live docs hit "unknown
command" errors and file false bug reports. When the command finally ships, the closing PR updates
only the English guide and copy-pastes the full requirement table into an internal architecture
page, leaving the Chinese user guide stale and two spec copies drifting apart.

## Why

Published user documentation is read as a promise of what works today: pre-publishing unshipped
proposals causes users to run failing commands and file false defects, while duplicating contract
tables across user guides, maintainer docs, and canonical specs ensures the next change updates one
copy and leaves the others wrong.

## Exceptions and boundaries

If a repository explicitly builds a clearly labeled preview site from an unmerged implementation PR
branch, updating user docs in that implementation PR alongside the verified code is appropriate—just
never publish unimplemented proposal text to the live site ahead of code. Contract-preserving
internal refactors need no user-doc edits beyond confirming existing guides remain accurate. Keeping
active sibling planning layers (product plan, spec delta, and optional design notes) aligned with
one another before shipping is a separate planning concern.

## Example

During the proposal phase of a version-update policy change, all walkthroughs, output snippets, and
failure tables stay inside `changes/define-update-policy/product.md`. Once implementation passes
real-path verification, the closing PR updates both the English and Chinese user guide pages for the
shipped `update --check` and `update --apply` workflows, records the release-verification evidence
in maintainer docs, and links to the canonical capability spec rather than copying every
`WHEN`/`THEN` clause into the user guide.
