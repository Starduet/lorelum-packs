---
id: backend-engineering.distributed.reconcile-desired-versus-observed-state
title: Drive Control Planes via Level-Triggered Reconciliation of Desired vs. Observed State
stage: design
severity: warn
tech_stack: [backend]
applies_when: building PaaS/BaaS control planes, infrastructure provisioners, operator controllers, webhook/resource sync engines, or deployment orchestrators that keep external resources aligned with persisted user configuration
anti_patterns:
  - id: backend-engineering.distributed.edge-triggered-provisioning-drift
    name: Provision or delete external resources only on one-shot API events without reconciling drift
    description: Relying on edge-triggered create/update/delete handlers drops work on crashes or missed events, leaves external cloud resources drifted or orphaned, and breaks when rapid updates arrive out of order.
    severity: warn
---

**Decision:** Model control-plane and provisioning systems around **level-triggered reconciliation**—persist the desired spec with a monotonic `generation`, observe actual external state, drive idempotent convergence toward desired state on every pass, and gate deletion behind explicit finalizers until external cleanup succeeds.
- **Persist desired spec (`generation`) separately from observed status (`observed_generation`):** API handlers validate, authorize, and atomically update the desired spec (incrementing `generation`), then enqueue a reconciliation key (`resource_id`)—rather than running fragile multi-minute provisioning inline. The reconciler always reads the **latest** persisted spec and actual observed state, so five rapid edits naturally collapse into converging directly to generation 5 instead of replaying stale intermediate edge events.
- **Make every reconcile pass idempotent, resumable & rate-bounded:** Because a reconciler may crash mid-step, wake up on periodic resyncs, or receive duplicate triggers, every step must inspect actual state (or create/update using deterministic external identifiers/tags) and converge cleanly without creating duplicate cloud resources. Record structured status (`observed_generation`, `phase`, `last_error`, `next_retry_at`) with exponential backoff on persistent failures so one broken resource does not hot-loop the controller.
- **Protect external teardown with deletion timestamps, finalizers & in-flight create fencing:** Never hard-delete the control-plane record before external resources (VMs, DNS records, buckets, webhooks) are confirmed gone—if cleanup crashes, the orphan is lost forever. Mark `deleted_at` + retain a finalizer until external teardown succeeds (or operator force-clears it). Because cloud APIs can be eventually consistent and a concurrent reconciler may have an **in-flight create** not yet visible to a read, gate new creates on `deleted_at IS NULL` and ensure any submitted create (via persisted external ID, client token, or single-writer lease) has terminated or been reconciled before treating "not found" as absent and clearing the finalizer.

**Limits:** Simple synchronous CRUD over a single local database with no external infrastructure or drifted target state needs no reconciliation loop or finalizer machinery.

**Example:** A PaaS API provisions a tenant database inline on `POST` and deletes the DB row first on `DELETE`, or drops a finalizer on "not found" while a concurrent create is still materializing at the cloud provider—leaking billable databases. Persisting desired `generation`, driving level-triggered idempotent reconciliation, and fencing in-flight creates before clearing deletion finalizers prevents both leaks and drift.
