---
id: backend-engineering.security.propagate-trusted-identity-and-delegated-authority
title: Separate Actor, Subject, and Service Identity Across Delegation and Impersonation
stage: design
severity: warn
tech_stack: [backend]
applies_when: propagating user identity across internal microservices, implementing admin impersonation or support "act-as" sessions, exchanging OAuth tokens (on-behalf-of / RFC 8693), or authorizing service-to-service and agent/bot delegated actions
anti_patterns:
  - id: backend-engineering.security.confused-deputy-or-unbounded-delegation
    name: Trust unauthenticated identity headers, collapse impersonator into subject, or run user requests with service-wide privileges
    description: Forwarding raw X-User-Id headers without authenticated hops, executing user-triggered actions under broad service credentials, or losing the acting principal during impersonation creates confused-deputy privilege escalation and breaks audit trails.
    severity: warn
---

**Decision:** Keep **actor** (who initiated the action), **subject** (whose data/account is affected), and **service identity** (which workload is calling) distinct across every hop—derive identity only from cryptographically verified boundaries, narrow delegated authority instead of amplifying it, and preserve delegation chains for audit while authorizing strictly on current applicable authority.
- **Strip untrusted headers at the edge AND authorize peer identity downstream:** Trusting `X-User-Id` or `X-Tenant-Id` requires **both** halves: the edge gateway must strip/overwrite any client-supplied identity headers and re-derive them from the verified principal (RFC 9700 §4.13), **and** downstream services must accept those headers only from peer-authorized gateway/proxy identities (e.g., mTLS + mesh AuthZ SPIFFE policy) or rely on cryptographically signed end-user assertions (e.g., signed JWT / OAuth Token Exchange RFC 8693). Under RFC 8693 §4.1, nested historical `act` claims are **audit/informational only**—authorize strictly on top-level claims and the current actor, never elevating permissions because an earlier actor in the chain was an admin.
- **Prevent confused-deputy privilege amplification:** When a service acts **on behalf of a user** (or an AI agent/plugin acts on behalf of a user), authorize against the **intersection** of the user's current permissions and the delegated token's narrow scopes/audience—never let a broad service credential bypass or amplify the caller's permissions (shared multi-tenant DB pools are valid when every query passes through a non-bypassable application-layer authorization and tenant-scoping boundary).
- **Keep admin impersonation & service-account maintenance explicit:** Impersonation ("support act-as") must carry **both** `actor` (support agent) and `subject` (target user), require an explicit short-lived reason/grant, restrict high-risk actions (password/MFA/billing changes) per policy, and record both identities in audit trails. Distinguish genuine system maintenance jobs (running under least-privilege service identity) from user-initiated background work.

**Limits:** Single-process monoliths passing a verified in-memory request principal need no inter-service token exchange; backend services using a shared DB credential behind non-bypassable application-layer authorization are valid; once ingress verifies peer-authorized gateway headers or signed assertions, private in-process helpers need not re-verify signatures.

**Example:** An internal export worker accepts `{ userId, orgId }` from a shared queue and queries Postgres with its own admin service role without re-checking that the requester belongs to `orgId`, while support impersonation overwrites `actor_id` with the customer's ID. Carrying signed/verified `(actor, subject, scope)` and authorizing against the caller's scoped permissions closes the confused-deputy gap and preserves attribution.
