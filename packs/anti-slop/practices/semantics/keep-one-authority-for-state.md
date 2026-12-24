---
anti_patterns:
  - description: Persisting or mirroring derived fields, summary counts, or status flags alongside their source data without a measured reason or single write authority, causing silent state drift across later updates.
    id: anti-slop.semantics.duplicated-derived-state-drift
    name: Duplicated derived state drifting out of sync
    severity: warn
applies_when: needing a derived value, summary count, cached status flag, or mirrored field in a data model, service, or store and deciding whether to compute it on demand or store a second copy
id: anti-slop.semantics.keep-one-authority-for-state
severity: warn
stage: semantics
tech_stack:
  - software-engineering
title: Keep One Authoritative Source for State
---

**Decision:** Compute derived values, status flags, and aggregates on demand from one authoritative
source by default; store a materialized copy only for measured performance needs, an explicit
offline/availability/isolation contract, or an immutable historical audit snapshot—with one declared
write authority, acceptable staleness bound, and explicit sync/invalidation rules.

- **Derive instead of mirroring:** Compute `isOverdue`, `itemCount`, `totalCents`, or `hasAccess`
  from the authoritative records rather than storing parallel booleans or counters that future code
  paths can forget to update.
- **Justify every stored copy:** Materialize a copy only when (a) profiling proves recomputation
  violates latency/load budgets, (b) an explicit availability, offline-read, or fault-isolation
  contract requires a bounded local/stale cache, or (c) the business requires a frozen point-in-time
  snapshot (such as the tax rate or unit price captured on an issued invoice).
- **Declare the Maintenance Obligation:** For every justified mutable copy or cache, designate one
  write authority, state its acceptable staleness bound, and wire atomic updates, rebuild triggers,
  or TTL/invalidation boundaries so no caller can mutate both copies independently.

**Limits:** This Practice is language- and layer-agnostic (database schemas, domain models, backend
services, CLIs, and stateful clients); for React-specific render and hook state idioms, use
`react-web-craft`. Historical snapshots (e.g., billed line-item prices) are independent domain facts
rather than caches—never "sync" them backward when catalog prices change. Stop once every mutable
fact has one write authority and every non-authoritative copy carries a justified reason plus an
explicit staleness bound and sync or invalidation rule.
