---
id: backend-engineering.ingress.design-idempotent-mutations
title: Design Replay-Safe Mutating Endpoints and Server Idempotency Contracts
stage: design
severity: warn
tech_stack: [backend]
applies_when: implementing server-side Idempotency-Key replay contracts on retried POST mutations, preventing duplicate charges or database writes, or designing asynchronous 202 job-creation endpoints
anti_patterns:
  - id: backend-engineering.ingress.unsafe-idempotency-key-handling
    name: Record idempotency keys only after execution or wedge keys on crash
    description: Storing an Idempotency-Key after an external call lets concurrent retries execute twice, while claiming a key without failure/crash recovery or payload verification leaves keys stuck or replays wrong responses.
    severity: warn
---

**Decision:** For mutating endpoints contracting client replay safety (`Idempotency-Key` or a natural client key), scope the key unambiguously, claim it atomically **before** side effects, verify payload equivalence, and match crash recovery to local vs. external work.
- **Full key scope, payload fingerprint & replay authorization:** Scope keys to `(caller/tenant, operation/endpoint, key)` so reuse across endpoints cannot collide. Store a canonical parameter hash and reject mismatched replays per contract (commonly `409`/`422`; the IETF `Idempotency-Key` spec is a draft). Before replaying a stored response, re-verify the caller's current authorization (so revoked principals cannot read cached responses), set an explicit retention window covering real client retry windows, and define replay behavior if the underlying resource was later deleted.
- **Block concurrent in-flight duplicates:** Claim the key atomically (unique DB insert) before work starts; reject or wait cleanly on concurrent duplicates rather than executing both in parallel.
- **Local vs. external crash recovery & replay form:** For local-only DB writes, commit claim + business state + replay metadata in one transaction. For mutations calling external APIs (payments/fulfillment), attach a lease/recovery policy to in-flight claims, forward a stable business idempotency key downstream (or reconcile ambiguous timeouts), and specify whether `5xx` releases the key while `4xx` replays. Returning stored bodies, reconstructing from committed resources/jobs, or deduplicating on natural keys are all valid; `202 Accepted` with a durable job record is an option for slow routes, not mandatory.

**Limits:** Naturally idempotent `PUT`/`DELETE` routes with state guards and ordinary `POST` routes that do not contract `Idempotency-Key` do not need an idempotency table added unasked.

**Example:** `POST /charges` inserts `(tenant_id, idempotency_key)` after charging (allowing double-charges) or inserts a permanent `in_progress` row with no lease/downstream key (wedging on crash). Claiming `(tenant_id, endpoint, key)` atomically with payload hash + lease and forwarding the stable key downstream closes both windows.
