---
anti_patterns:
  - description: Mixing user-visible behavior promises with internal implementation details—or updating only technical design notes after a field, flag, or status code changes mid-work—creates contradictory truth; stretching an existing brief after its core intent pivots hides scope drift.
    id: product-first-spec.planning.blurred-or-drifted-change-layers
    name: Blurred behavior vs. design concerns, one-way drift, or mutated intent
    severity: warn
applies_when: an active change includes both external behavior commitments and optional technical design notes (as sections of one Behavior Brief or separate files) and the author must divide ownership, synchronize edits bidirectionally after a mid-work decision changes, or decide whether to revise versus start fresh
id: product-first-spec.planning.sync-behavior-and-design-notes-or-restart-on-pivot
severity: warn
stage: planning
tech_stack:
  - spec-driven-development
title: Keep External Behavior and Technical Notes Distinct and Bidirectionally Synced
---

**Decision:** Keep external behavior commitments strictly separate from optional internal technical
notes (inside one brief or sibling files), reconcile every mid-work external change bidirectionally
in the same pass, and start fresh when core user intent pivots.

- **One owning section per concern (no forced multi-file split):**
  - _External behavior (Behavior Brief):_ `Observed` baseline, `Required`/`Proposed` user paths,
    verbatim Before→After outputs, realistic failures/recovery, defaults, explicit consent, frozen
    legacy boundaries, `Deferred` items, and verification path.
  - _Internal technical notes (optional):_ module responsibilities, internal data structures, legacy
    seam isolation, schema/migration mechanics, and engineering trade-offs.
- **Reconcile bidirectionally, not one-way:** Build order is a reading order, not a waterfall.
  Whenever review, design, or coding changes a CLI flag, JSON field, HTTP status, error message, or
  workflow step, update the external behavior section **backward** as well as technical notes
  forward in the same edit pass before writing more code.
- **Revise vs. start fresh:** Fold detail refinements and contradiction fixes into the active brief.
  If a revision changes the **core user intent** (e.g., pivoting from a read-only diagnostic command
  to an automatic background migrator), stop mutating the old brief and open a fresh one.

**Limits:** Most changes fit cleanly in one Markdown document or PR body with distinct
headings—separation of judgment matters, not file count. Keeping unshipped briefs out of published
user documentation is a separate closure boundary.
