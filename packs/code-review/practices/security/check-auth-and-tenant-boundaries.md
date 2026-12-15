---
id: code-review.security.check-auth-and-tenant-boundaries
title: Check Authentication, Authorization, and Tenant Scope on Every Changed Path
stage: review
severity: warn
tech_stack: [code-review]
applies_when: reviewing a diff that adds or exposes protected endpoints or actions, alters authentication or permission checks, or modifies queries, caches, or jobs enforcing resource or multi-tenant access
anti_patterns:
  - id: code-review.security.assumed-upstream-access-check
    name: Assume upstream middleware or UI enforces target access
    description: A new or refactored handler, query, cache, or job skips caller identity, resource authorization, or tenant scoping because another layer appears to guard it.
    severity: warn
  - id: code-review.security.block-on-existing-optional-auth
    name: Block a downstream PR on untouched optional-auth or dev-mode defaults
    description: Treating a repository's pre-existing optional verification or local-dev configuration posture on an untouched entry point as a merge blocker for a downstream change that does not weaken auth or introduce unauthorized exposure.
    severity: warn
---

**Decision:** Trace every changed protected path from its real entry point (HTTP route, RPC, webhook, server action, job, shared helper) to the read/write/effect—never assume a hidden UI button or sibling middleware covers it without verifying the wiring.
- **Target authorization & tenant scoping:** Separate caller authentication from target-resource authorization (reject direct calls with another user's/org's ID). Verify tenant/org/owner scoping on queries, bulk writes, exports, search indexes, cache keys, and jobs.
- **Server-derived trust & fail-closed defaults:** Derive actor ID, tenant ID, role, and plan tier from verified session/token state (never request bodies/headers/client storage). Ensure missing-claim, empty-role, unknown-config, and error branches deny access unless contracted as public.
- **Blocking vs. pre-existing posture:** **Fix in this PR (blocking)** when this PR exposes a new unprotected path, weakens/bypasses an existing check, adds a fail-open branch, or leaks cross-tenant data/secrets (static code proof is sufficient). **Non-blocking / Separate follow-up (do not block)** when optional auth or dev-mode posture lives in an **untouched upstream entry point** already accepted by the repo and this PR stays within that trust model (e.g., bounded read-only enrichment).

**Limits:** Do not demand duplicate checks inside private helpers behind one verified non-bypassable boundary, and do not flag hypothetical threats on explicitly public or single-user local surfaces. For framework server actions or disputed check placement, run `lore query` naming the direct-invocation risk or validation boundary.
