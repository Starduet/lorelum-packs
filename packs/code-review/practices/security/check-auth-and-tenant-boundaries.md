---
id: code-review.security.check-auth-and-tenant-boundaries
title: Check Authentication, Authorization, and Tenant Scope on Every Changed Path
stage: review
severity: warn
tech_stack: [code-review]
applies_when: reviewing a diff that adds or exposes protected endpoints or actions, alters authentication or permission checks, forwards caller parameters to paid or privileged upstreams, or modifies queries, caches, or jobs enforcing resource or multi-tenant access
anti_patterns:
  - id: code-review.security.assumed-upstream-access-check
    name: Assume upstream middleware, provider validation, or UI enforces target access and entitlements
    description: A handler, adapter, query, cache, or job skips caller identity, resource authorization, tenant scoping, or entitlement/tier policy checks because UI, sibling middleware, or an upstream provider validates syntax.
    severity: warn
  - id: code-review.security.block-on-existing-optional-auth
    name: Block a downstream PR on untouched optional-auth or dev-mode defaults
    description: Treating a repository's pre-existing optional verification or local-dev configuration posture on an untouched entry point as a merge blocker for a downstream change that does not weaken auth or introduce unauthorized exposure.
    severity: warn
---

**Decision:** Trace every changed protected path from its real entry point (HTTP route, RPC, webhook, server action, adapter, job, shared helper) to the read/write/effect—never assume a hidden UI button, sibling middleware, or upstream provider validation enforces your authorization or entitlement boundary.
- **Target authorization & tenant scoping:** Separate caller authentication from target-resource authorization (reject direct calls with another user's/org's ID). Verify tenant/org/owner scoping on queries, bulk writes, exports, search indexes, cache keys, and jobs.
- **Server-derived trust, entitlements & in-band overrides:** Derive actor ID, tenant ID, role, plan tier, and billable/privileged upstream options (model/version tier, compute/quota multipliers, callback URLs) from verified server state—never trust client payloads, headers, or free-text **in-band control syntax** (such as inline flags inside prompts or arguments that an upstream parser also honors) to upgrade tiers or bypass quotas. Ensure missing-claim, empty-role, and error branches fail closed.
- **Blocking vs. pre-existing posture:** **Fix in this PR (blocking)** when this PR exposes an unprotected path, weakens/bypasses auth or entitlement checks (including blind passthrough of policy-bearing upstream parameters), adds a fail-open branch, or leaks cross-tenant data/secrets. **Non-blocking / Separate follow-up (do not block)** when optional auth or dev-mode posture lives in an **untouched upstream entry point** already accepted by the repo and this PR stays within that trust model.

**Limits:** Do not demand duplicate checks inside private helpers behind one verified non-bypassable boundary, or rigid allowlists blocking benign non-policy upstream options; do not flag hypothetical threats on explicitly public or single-user local surfaces. Run `lore query` for server actions or disputed boundary placement.
