---
id: backend-engineering.distributed.align-effects-and-acknowledgements
title: Align Durable Effects, Retries, and Message Acknowledgements
stage: design
severity: warn
tech_stack: [backend]
applies_when: designing or modifying message queues, event consumers, background job workers, outbox/inbox tables, webhook delivery retries, broker acknowledgements or offset commits, or effect deduplication
anti_patterns:
  - id: backend-engineering.distributed.partial-success-window
    name: Leave a crash window between delivery and the effect
    description: A crash or retry loses required work, repeats a non-idempotent external effect, advances an offset past unfinished records, or loops forever on a poison message.
    severity: warn
---

**Decision:** Define whether loss or duplicate execution is acceptable, place a crash/lost response between every pair of steps (DB commit, external call, publish, ack/offset, outbox/inbox mark), and enforce business-scoped deduplication atomically at the write boundary.
- **Ack order & transactional outbox/inbox:** Acking before local commit loses work on crash; committing before acking can replay. An inbox dedupe row in the same tx makes local DB replays safe; an outbox row in the same tx **durably records the intent to emit** (actual delivery still requires reliable relay scheduling, retries, retention, and consumer capacity—and relays can double-publish if crashing before marking sent, so consumers must deduplicate on a business key).
- **External effects need downstream idempotency AND recovery:** Marking a local inbox *before* an external API call drops work on crash; marking *after* repeats completed calls on timeout. Pass a stable business idempotency key downstream (check its retention window) **and** maintain retry/reconciliation for ambiguous timeouts.
- **Broker progress & poison messages:** **Kafka:** commit the **next offset to read** only after all delivered records **prior to that committed offset** in the partition have finished (committing offset 6 when 5 finished and 6 is still in-flight is valid; do not assume offsets have zero integer gaps on transactional/compacted topics), and remember rebalance eviction does not undo external effects an old worker already performed. **SQS:** un-deleted messages past visibility timeout **can become visible and be received again** (Standard queues can duplicate even within visibility). Never `nack` permanently malformed poison messages forever—cap attempts and route to DLQ, failed-state record, or documented discard.

**Limits:** Loss-tolerant signals, naturally idempotent overwrites, and paths already covered by transactional inbox/outbox, verified external idempotency, or reconciliation need no extra outbox table or dedicated DLQ broker.

**Example:** An order commits with an outbox row, crashes before publish, and the relay later publishes; the consumer's payment API call times out after charging the card. Atomic outbox + relay recovery + stable order-scoped downstream idempotency/reconciliation covers the full crash timeline.
