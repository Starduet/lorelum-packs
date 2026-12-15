---
id: backend-engineering.security.enforce-access-across-every-entry-point
title: Enforce Target-Resource Authorization and Entitlements Across Every Backend Entry Point
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: implementing backend access control, resource ownership, plan entitlements, or tenant isolation across primary routes, secondary entry points (batch, export, search, cache, jobs), or paid upstream adapters
anti_patterns:
  - id: backend-engineering.security.secondary-entry-bypasses-policy
    name: Enforce access or entitlement rules on the primary route but drop them on secondary or passthrough paths
    description: A batch route, export, cache, background job, or upstream adapter skips non-bypassable target authorization, tenant scoping, or plan-tier entitlement checks.
    severity: warn
---

**Decision:** Route **every** reachable backend entry point touching protected data or paid capabilities—primary routes, batch APIs, exports, search, caches, async jobs, and upstream adapters—through a **non-bypassable authorization and entitlement boundary** covering the actual target and verified current permissions.
- **Close secondary-entry bypasses without mandating one SQL shape:** Batch routes, exports, GraphQL resolvers, and jobs often check only auth/role and skip per-target tenant/owner checks. Enforcement may live in entry handlers, shared principal-scoped services, storage predicates (`WHERE id = $1 AND tenant_id = $2`), per-tenant DB/schema isolation, or DB Row-Level Security (for Postgres RLS, verify the app role is neither a superuser nor `BYPASSRLS`—note `FORCE ROW LEVEL SECURITY` removes table-owner bypass only and **never** overrides `BYPASSRLS` or superusers)—ensure no reachable path bypasses it.
- **Enforce server-derived authority, entitlements & upstream policy params:** Never trust actor ID, tenant, role, plan tier, or paid/privileged upstream parameters (model/compute tier, multiplier, private endpoint) from client payloads, headers, query parameters, or in-band control flags—upstream syntax validation never enforces your business policy. On user-initiated async jobs, persist verified principal/tenant at enqueue and re-verify live permissions when revocation can occur before execution (distinct from explicit service-identity maintenance jobs).
- **Keep cached & indexed views authorized:** Scope shared cache keys and search filters by tenant/visibility, or store caller-neutral records that **always** pass through a non-bypassable policy/projection layer before returning data.

**Limits:** Do not demand duplicate checks inside private helpers behind one non-bypassable boundary, or rigid allowlists blocking benign non-policy upstream fields; explicitly public routes, single-user CLIs, and accepted optional/local-dev auth modes need no added auth layers.

**Example:** `PATCH /items/:id` checks `owner_id = actor.id`, while `POST /items/export` checks only `is_authenticated` and a compute-proxy route trusts a caller-supplied `tier` override in the JSON body so free tenants run enterprise workloads. Routing all paths through non-bypassable target-auth and server-enforced entitlement checks closes both gaps.
