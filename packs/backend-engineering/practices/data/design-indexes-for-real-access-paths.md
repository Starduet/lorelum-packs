---
id: backend-engineering.data.design-indexes-for-real-access-paths
title: Design Composite and Partial Indexes for Real Query Access Paths
stage: design
severity: warn
tech_stack: [backend]
applies_when: creating or tuning database indexes for SQL or NoSQL queries, diagnosing slow filtered or sorted endpoints, or balancing read speed against write amplification
anti_patterns:
  - id: backend-engineering.data.single-column-or-unverified-indexes
    name: Guess index order, ignore selectivity/write cost, or validate plans only on tiny dev tables
    description: Applying rigid index rules without checking predicate selectivity, sort/LIMIT early termination, planner eligibility, or write amplification causes slow production queries or degraded writes.
    severity: warn
---

**Decision:** Derive every database index from **actual parameterized production queries, selectivity, and write cost**—comparing filtering selectivity against sort/LIMIT early termination, using selective partial indexes where supported and provable by the planner, and verifying real query plans on realistic data distributions.
- **Balance equality, sort, and range by selectivity (ESR is a heuristic, not a universal law):** Put high-selectivity equality predicates first (e.g., `tenant_id`, `status`), then compare whether **Sort-before-Range** (avoiding a sort and enabling `LIMIT` early termination) or **Range-before-Sort** (filtering down to a tiny row set first before sorting) scans fewer pages on your actual data skew. Remember leftmost-prefix rules: `(a, b)` typically covers `WHERE a = $1`, making a separate `(a)` index redundant.
- **Check partial/covering index eligibility & write costs:** Where the engine supports partial indexes (PostgreSQL, SQLite—not standard MySQL), indexing only an active subset (`WHERE status = 'pending'`) keeps the index tiny—provided query predicates let the planner **prove** the partial index applies. Only add `INCLUDE` covering columns when index-only scans measurably reduce heap fetches: in PostgreSQL, high-churn tables whose visibility map isn't all-visible still hit the heap, and updating any `INCLUDE` column disables **HOT (Heap-Only Tuple)** updates.
- **Avoid index-defeating expressions & inspect plans safely:** Wrapping columns in functions (`LOWER(email)`, `DATE(created_at)`) or leading-wildcard `LIKE '%foo%'` disables ordinary B-trees (use expression/trigram indexes or range bounds `created_at >= $start AND created_at < $end`). Verify plans against realistic row counts and skew—and remember **`EXPLAIN ANALYZE` actually executes the statement** (never run it blindly on production write statements without a rolled-back transaction or staging replica).

**Limits:** Small lookup tables (fitting in tens of buffer-pool pages) are cheap to scan sequentially and rarely benefit from extra secondary indexes beyond primary/unique keys; every extra index increases write amplification.

**Example:** Polling `WHERE status = 'queued' ORDER BY scheduled_at LIMIT 10` on a 20M-row table where 95% of rows are completed forces costly scans under separate `(status)` and `(scheduled_at)` indexes. Replacing them with a partial index `(scheduled_at) WHERE status = 'queued'` (verified via `EXPLAIN ANALYZE` on representative data) eliminates scanning completed rows while shrinking index maintenance cost.
