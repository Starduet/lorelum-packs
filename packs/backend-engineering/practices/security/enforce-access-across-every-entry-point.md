---
id: backend-engineering.security.enforce-access-across-every-entry-point
title: Enforce Target-Resource Authorization Across Every Backend Entry Point
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: implementing backend access control, resource ownership or tenant isolation checks across secondary entry points (batch endpoints, exports, search, shared caches, or async job handlers)
anti_patterns:
  - id: backend-engineering.security.secondary-entry-bypasses-policy
    name: Enforce access rules on the primary route but drop them on secondary paths
    description: A batch endpoint, export route, shared cache, or background job skips the non-bypassable target-resource authorization or tenant isolation enforced on the primary handler.
    severity: warn
---

**Decision:** Route **every** reachable backend entry point touching protected data—primary routes, batch APIs, exports, search, caches, and async jobs—through a **non-bypassable target-resource authorization boundary** covering the actual target and verified current permissions.
- **Close secondary-entry bypasses without mandating one SQL shape:** Batch routes, exports, GraphQL resolvers, and jobs often check only auth/role and skip per-target tenant/owner checks. Enforcement may live in entry handlers, shared principal-scoped services, storage predicates (`WHERE id = $1 AND tenant_id = $2`), per-tenant DB/schema isolation, or DB Row-Level Security (for Postgres RLS, verify the DB role lacks `BYPASSRLS` and table-owner bypass unless `FORCE ROW LEVEL SECURITY` is set)—just ensure no reachable path bypasses it.
- **Keep cached & indexed views authorized:** Scope shared cache keys and search filters by tenant/visibility, or store caller-neutral records that **always** pass through a non-bypassable policy/projection layer before returning data.
- **Server-derived authority & deferred jobs:** Never trust actor ID, tenant, role, or privilege flags from client payloads/headers. On user-initiated async jobs, persist verified principal/tenant at enqueue and re-verify live permissions if access can be revoked before execution (distinct from explicit service-identity maintenance jobs).

**Limits:** Do not demand duplicate checks inside private helpers behind one non-bypassable boundary, or mandate one SQL predicate where RLS/per-tenant DB/post-cache policy already enforces isolation; explicitly public routes, single-user CLIs, and accepted optional/local-dev auth modes need no added auth layers.

**Example:** `PATCH /items/:id` checks `owner_id = actor.id`, while `POST /items/batch` checks only `is_authenticated` and updates by `id`, letting any user edit another tenant's rows. Routing both through one non-bypassable target-auth helper or verified RLS closes the bypass.
