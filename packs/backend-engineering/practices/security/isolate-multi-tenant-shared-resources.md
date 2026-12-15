---
id: backend-engineering.security.isolate-multi-tenant-shared-resources
title: Prevent Pooled Database Session Context From Crossing Tenant Boundaries
stage: design
severity: warn
tech_stack: [backend]
applies_when: setting Postgres RLS session variables, SET ROLE, search_path, or tenant-scoped database session state on shared connection pools such as PgBouncer or RDS Proxy
anti_patterns:
  - id: backend-engineering.security.pooled-session-or-namespace-tenant-bleed
    name: Set session-scoped tenant variables on a shared pooled database connection
    description: Setting session-wide tenant variables (SET app.tenant_id, SET ROLE, SET search_path) on pooled DB connections leaks Tenant A's RLS or schema context onto Tenant B's next checkout after an error or reuse.
    severity: warn
---

**Reminder:** Pooled database connections are reused across tenants—never rely on unreset session-scoped variables to isolate Tenant A from Tenant B.
- **Transaction-scoped tenant context (`SET LOCAL`) & fail-closed RLS:** On shared connection pools, never use session-wide `SET app.tenant_id`, `SET ROLE`, or `SET search_path` unless using direct/session pooling with a verified full session reset on every return/error—note that in PostgreSQL `RESET ALL` does **not** reset `SET ROLE` (`GUC_NO_RESET_ALL`), so full reset requires explicit `RESET ROLE` + `RESET ALL`, `DISCARD ALL` (outside a tx), or destroying the physical connection. Under **PgBouncer transaction pooling**, backend connections switch between transactions and `server_reset_query` does not run by default (unless `server_reset_query_always = 1`). Prefer transaction-scoped **`SET LOCAL`** inside an explicit transaction paired with fail-closed RLS policies when unset or empty.
- **Keep authorization distinct from key naming & fairness:** Object keys or temp paths using unpredictable global IDs paired with non-bypassable metadata authorization do not require tenant prefixes; shared-queue noisy-neighbor fairness is a capacity/rate-limit concern, not a data-isolation bug on its own.

**Limits:** Single-tenant deployments, physically isolated per-tenant DB instances, connections permanently bound to one security principal, and direct/session pools running verified `DISCARD ALL` (outside tx), `RESET ROLE` + `RESET ALL`, or connection teardown need no `SET LOCAL` wrapper.
