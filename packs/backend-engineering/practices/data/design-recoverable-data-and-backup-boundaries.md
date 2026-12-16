---
id: backend-engineering.data.design-recoverable-data-and-backup-boundaries
title: Design Backup, Restore, and Cross-Store Recovery Boundaries Before Incidents
stage: design
severity: warn
tech_stack: [backend]
applies_when: designing stateful backend storage architectures, backup/PITR retention, destructive migration rollback plans, or multi-store systems combining a database with object storage, queues, search indexes, or external payment/billing providers
anti_patterns:
  - id: backend-engineering.data.untested-backup-or-cross-store-restore-skew
    name: Assume automated backups guarantee clean recovery or ignore post-restore drift across external stores
    description: Treating database snapshots as sufficient without testing restores, ignoring object/external-provider drift after a point-in-time DB rollback, or deleting objects immediately leaves systems broken after recovery.
    severity: warn
---

**Decision:** Define explicit **RPO/RTO** targets and verify real restore paths—accounting for the **cross-store skew** created when one primary database rolls back to an earlier point in time while object storage, message queues, and external billing/third-party providers remain in the present.
- **Plan for cross-store time-travel skew on DB restore:** Restoring Postgres via PITR to `14:00` after an accidental `14:15` drop leaves S3/GCS objects uploaded between `14:00–14:15` orphaned, search indexes ahead of the DB, and Stripe charges/webhooks already executed at the provider. Build **idempotent post-restore reconciliation** (re-syncing provider state, rebuilding derived search/cache projections from primary DB truth, and sweeping orphaned blobs) rather than assuming a DB snapshot restores the whole system.
- **Protect objects and secrets from irreversible accidental deletion:** Bucket versioning protects against accidental overwrites and normal deletes (delete markers), **not** permanent version-level deletion (`s3:DeleteObjectVersion`) by a buggy worker or compromised role. Where historical versions referenced by DB backups must remain undeletable, separate version-delete IAM permissions from app/cleanup roles, use protected retention/Object Lock, or keep independent backup copies—and verify that **encryption keys (KMS)** and schema migration history needed to read backups are also retained and protected.
- **Backups are unverified until restored & destructive changes need a recovery window:** Separate backup credentials/permissions from the production app role (limiting blast radius of compromise or buggy drops), periodically test automated restores into an isolated environment to measure actual RTO, and keep a short staged recovery window (expand-and-contract / delayed purge) before irreversible column or table drops.

**Limits:** Ephemeral caches, regenerable derived indexes, and local scratch state need rebuild procedures rather than PITR backups; managed cloud databases handle snapshot mechanics, though **cross-store reconciliation and restore drills** remain the application's responsibility.

**Example:** A bad migration wipes production orders at `14:20`; ops restores Postgres PITR to `14:15`, but 40 customer payments succeeded at Stripe between `14:15–14:20`, S3 already hard-deleted replaced invoices, and Elastic still serves deleted rows. Enabling S3 versioning, keeping provider-reconciliation jobs runnable for any time window, and rebuilding derived indexes from restored DB truth makes recovery complete.
