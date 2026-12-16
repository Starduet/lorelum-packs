---
id: backend-engineering.distributed.design-event-schemas-and-consumer-evolution
title: Design Self-Describing Domain Events for Safe Consumer Evolution
stage: design
severity: warn
tech_stack: [backend]
applies_when: designing event-driven message payloads, Kafka/SNS/EventBridge/NATS event contracts, choosing thin notification vs. fat state-carried events, or evolving published event schemas with multiple consumers
anti_patterns:
  - id: backend-engineering.distributed.breaking-event-or-callback-storm
    name: Publish unversioned events, break consumers in place, or trigger callback storms with thin events
    description: Renaming event fields or changing meanings silently breaks downstream consumers, omitting event IDs/ordering keys prevents deduplication, and thin events on high-fanout topics cause N+1 callback floods against the producer.
    severity: warn
---

**Decision:** Give every published domain event a stable envelope (`event_id`, `event_type`, `schema_version`, `occurred_at`, `subject_id`/`ordering_key`), match consumer deduplication and out-of-order rules to the **event's semantic type** (snapshot vs. delta vs. notification vs. immutable fact), and evolve schemas additively.
- **Match out-of-order & dedupe logic to event semantics (never discard old-version deltas):**
  - **Full state snapshots:** Safe to reject older versions (`event.version <= applied_version`) if versions are strictly monotonic per entity.
  - **Incremental deltas (e.g., `-10`, `-20`):** Deduplicate by `event_id` and preserve ordering/gap detection/replay—**dropping delta V2 just because V3 arrived first corrupts balances/state**.
  - **Thin notifications (`{ orderId, version }`):** Fetch current authoritative state (watch N+1 callback storms on high-fanout topics).
  - **Financial/audit facts:** Retain every distinct fact by `event_id`—never drop by entity version.
- **Include standard envelope metadata & evolve additively:** Carry globally unique `event_id`, explicit `event_type`, `schema_version`, UTC `occurred_at`, `tenant_id` (when multi-tenant), and partition by `subject_id`/`ordering_key` when per-entity ordering matters; keep raw secrets and unnecessary PII out of shared buses. Never rename, remove, or change field types/units in place while active consumers or replay/DLQ topics carry older events—add optional fields or emit a new event type (`order.created.v2`) until consumers migrate and historical topics drain.

**Limits:** Private in-process event emitters compiled and deployed in one binary need no multi-version wire envelopes.

**Example:** A balance projector drops delta event `v2 (-10)` because `v3 (-20)` arrived first, leaving balance at 80 instead of 70—while renaming `amount` to `totalCents` crashes downstream consumers. Deduplicating deltas by `event_id` (reserving version-discard for full snapshots) and evolving schemas additively fixes both.
