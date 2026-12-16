---
id: backend-engineering.security.handle-pii-retention-and-encryption-boundaries
title: Minimize, Isolate, Encrypt, and Erase Sensitive PII Across All Sinks
stage: design
severity: warn
tech_stack: [backend]
applies_when: storing, encrypting, logging, exporting, or deleting personal or regulated user data (PII, emails, phone numbers, tax/ID numbers, health/payment metadata) across databases, caches, logs, and analytics
anti_patterns:
  - id: backend-engineering.security.pii-sprawl-and-broken-erasure
    name: Scatter raw PII into logs, URLs, and secondary stores without an erasure or encryption boundary
    description: Passing PII in URL query strings, dumping user objects into logs or analytics, or deleting only the primary user row while leaving PII in caches, search indexes, and queues breaks privacy compliance.
    severity: warn
---

**Decision:** Minimize collected PII, keep raw PII out of URLs, logs, error trackers, and third-party analytics, apply authenticated application-level encryption where DB disk encryption is insufficient, and design erasure/anonymization across all active secondary stores plus a realistic backup-retention strategy.
- **Stop PII sprawl at the edge:** Never put emails, phone numbers, or national IDs in URL paths/query strings (they leak into access logs, history, and `Referer`). Serialize explicit allowlisted DTO fields—never `logger.info({ user })` or shipping raw DB rows to error trackers or analytics.
- **Application-level encryption & blind-index caveats:** Disk encryption-at-rest does not protect against SQLi, DBA compromise, or leaked SQL dumps. For high-sensitivity fields (government IDs, payout details), use AEAD envelope encryption (KMS-managed key ID/version stored alongside ciphertext) with **Associated Data (AAD)** binding `(tenant_id, table, row_id, column)` so ciphertext cannot be swapped across rows. Use keyed-HMAC blind indexes only when exact-match lookup is truly needed—knowing low-entropy PII (SSNs/phones) leaks equality/frequency and is offline brute-forceable if the HMAC pepper leaks.
- **Propagate erasure across active sinks & handle immutable backups realistically:** Deleting a user must clear or anonymize Redis caches, search indexes, object uploads, and queued events, while keeping immutable accounting/audit records linked by opaque `user_id` (pseudonymizing/expiring audit PII per legal retention rules). Do not promise in-place row deletion inside immutable WAL/PITR backups—bound backup retention TTLs and apply **post-restore deletion tombstones** or **per-subject/per-tenant crypto-shredding**.

**Limits:** Public profile fields intentionally published by users (public handles), non-regulated internal developer tools, and standard immutable DB backups within bounded retention windows do not require per-row backup rewriting or blind indexes.

**Example:** Account deletion deletes `users.id = 42`, leaving email/phone inside `invoices`, Elasticsearch, Sentry breadcrumbs, and Redis. Referencing users via opaque IDs in immutable tables, redacting telemetry via allowlists, propagating erasure across active secondary stores, and bounding backup TTLs with post-restore tombstones closes the gaps.
