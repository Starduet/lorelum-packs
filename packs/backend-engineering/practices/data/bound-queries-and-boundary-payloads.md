---
id: backend-engineering.data.bound-queries-and-boundary-payloads
title: Bound Query Transfer and Payload Sizes Where Data Crosses a Boundary
stage: design
severity: warn
tech_stack: [backend]
applies_when: adding history, nested relations, or growing collections to a backend endpoint, avoiding N+1 or full-collection memory loads, or assembling payloads across a bounded database, IPC, RPC, or HTTP interface
anti_patterns:
  - id: backend-engineering.data.load-all-then-slice-in-memory
    name: Transfer unbounded history or full records before selecting a small subset
    description: Fetching full collections or historical revisions into application memory to filter, deduplicate, sort, or slice—or serializing unbounded context into a fixed-limit IPC or API payload—works on small fixtures and fails as data grows.
    severity: warn
---

**Decision:** Push filtering, deduplication, sorting, pagination, and projection into storage for growing collections, and enforce hard size/count bounds wherever data crosses a DB, IPC, RPC, or HTTP boundary.
- **Select before transferring:** Never load all historical revisions or full document bodies into app memory just to pick the latest version and return one page; separate narrow index/metadata queries from full-body fetches.
- **Fix N+1 without JOIN pagination bugs:** Avoid per-item DB queries in loops and unbounded `IN (...)` lists—but do not blindly replace every N+1 with a one-to-many `JOIN`: joining children duplicates parent columns and applying `LIMIT`/`OFFSET` *after* the join silently truncates parents or splits children across pages. **Paginate parent IDs first**, then batch-hydrate children in bounded chunks.
- **Bound IPC/RPC/HTTP payloads & signal truncation:** Trace every producer feeding a fixed-cap IPC/broker/API/context payload so unused history cannot push active data over the limit. Enforce a server-side max `limit` (never trusting client limits) and signal truncation explicitly (`truncated`, cursor, or count) rather than dropping records silently.

**Limits:** Small inherently bounded collections (fixed config sets, tiny lookup tables) and intentional streaming exports do not need multi-query projection machinery.

**Example:** Adding version history turns a paginated list into "load all revisions, pick latest in memory, slice 10," transferring 500+ full docs per page. Selecting the 10 current-revision IDs via an indexed query then batch-fetching those 10 bodies keeps transfer proportional to page size.
