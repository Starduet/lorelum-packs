---
id: backend-engineering.distributed.design-outbound-webhooks-and-event-subscriptions
title: Design Signed, Self-Protecting Outbound Customer Webhooks
stage: design
severity: warn
tech_stack: [backend]
applies_when: building an outbound webhook delivery system that sends signed event notifications to customer-configured URLs with secret rotation, replay protection, delivery retries, and dead-endpoint pausing
anti_patterns:
  - id: backend-engineering.distributed.naive-outbound-webhook-fire
    name: Send unsigned, unrotatable, or endlessly retried outbound webhooks synchronously
    description: Firing customer webhooks inline on request paths, omitting timestamped signatures or dual-secret rotation windows, or hammering dead subscriber URLs forever breaks security and worker pools.
    severity: warn
---

**Decision:** Deliver customer-facing outbound webhooks **asynchronously** from durable storage with **timestamped HMAC signatures supporting dual-secret rotation**, **SSRF-safe bounded delivery**, **capped exponential backoff**, and **automatic circuit-breaking** for chronically dead endpoints.
- **Sign payloads with timestamps and dual-secret rotation:** Sign `timestamp + "." + rawPayload` with a per-endpoint secret (plus unique `event_id` and `schema_version` for receiver deduplication and replay window checks), and support **overlapping active secrets** (emitting signatures for both old and new secrets during rotation) so customers rotate keys with zero downtime.
- **Deliver asynchronously with strict budgets & SSRF defense:** Never fire customer webhooks inline inside a DB transaction or hot API route—persist a durable delivery record, dial through an SSRF-safe egress check (blocking internal/metadata IPs on every hop and disabling unsafe redirects), enforce short timeouts (5–10s), and cap response-body reads so slow/malicious receivers cannot hang workers.
- **Retry with jittered backoff and auto-pause dead endpoints:** Retry `5xx`, `429`, and network timeouts with capped exponential backoff + jitter over a bounded window (e.g., 24–72h); treat most `4xx` (except `408`/`429`) as permanent failures. Track consecutive failures per endpoint and automatically pause/disable chronically dead URLs (notifying the owner and offering manual replay) so one broken subscriber cannot clog shared queues.

**Limits:** Internal service-to-service callbacks inside a trusted VPC need not build customer-facing dual-secret rotation UIs, though timeouts, retries, and deduplication IDs still apply.

**Example:** Sending customer webhooks inline on checkout with no timeout and retrying dead URLs every minute forever lets one customer's down server stall checkout for all tenants. Outbox-backed async workers with dual-secret timestamped signatures, SSRF dial checks, jittered backoff, and auto-pause after sustained failures isolate every tenant cleanly.
