---
id: backend-engineering.ingress.design-stable-pagination
title: Keep Paginated List Traversal Deterministic Across Concurrent Changes
stage: design
severity: warn
tech_stack: [backend]
applies_when: designing server-side paginated API list endpoints, choosing cursor/keyset versus offset pagination, defining ORDER BY tie-breakers, or handling live insertions and mutations across pages
anti_patterns:
  - id: backend-engineering.ingress.drifting-or-nondeterministic-pagination
    name: Paginate without a unique tie-breaker or mismatched cursor predicate
    description: Sorting on a non-unique column duplicates or skips rows across pages, and cursors that ignore sort direction, NULL ordering, or filter scope break traversal continuity.
    severity: warn
---

**Decision:** Define each paginated API's ordering stability explicitly—append a unique `ORDER BY` tie-breaker, align cursor predicates with sort/NULL/filter/scope rules, and choose keyset vs. `OFFSET` by churn and query plan.
- **Unique tie-breaker:** Never sort solely on a non-unique column (`created_at DESC`, `status`); append a unique key (`ORDER BY created_at DESC, id DESC`) and encode both in cursors so tied rows cannot duplicate or vanish between pages.
- **Cursor compatibility:** Bind cursor tuples (`(created_at, id) < ($1, $2)`) to the exact sort direction, `NULLS FIRST`/`LAST` order, active filters, and tenant/permission scope—validate or reject mismatched cursors.
- **Keyset vs. traversal progress vs. snapshot consistency:** Keyset/cursor pagination avoids `OFFSET` skipped-row scans and mid-traversal shift from inserts/deletes **ahead of the cursor**, but it is **not** a point-in-time snapshot: deletions, backfills, new records inserted behind the cursor, filter-attribute edits, or mutations to the **sort key itself** (e.g., `updated_at`) still alter what later pages see—use an explicit snapshot/watermark if point-in-time consistency is required. Prefer `limit + 1` for `hasMore` over running exact `COUNT(*)` per page.

**Limits:** Small or low-churn lists (such as numbered admin tables) may legitimately use `OFFSET` as long as `ORDER BY` has a unique tie-breaker.

**Example:** `/transactions` uses `ORDER BY created_at DESC LIMIT 50 OFFSET $1` under live inserts; page 2 duplicates/skips rows as new inserts shift offsets. Keyset pagination on `(created_at DESC, id DESC)` with a composite index and `limit + 1` stabilizes forward traversal (while documenting whether backfills or deletes outside the cursor boundary require a snapshot watermark).
