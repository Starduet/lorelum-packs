---
id: backend-engineering.distributed.coordinate-workflows-and-compensating-actions
title: Persist Step State and Idempotent Compensations for Multi-Step External Workflows
stage: design
severity: warn
tech_stack: [backend]
applies_when: orchestrating multi-step backend workflows across multiple external APIs or independent datastores (such as workspace provisioning, payment plus fulfillment, cloud resource creation, or multi-stage pipelines) where no single ACID transaction spans all steps
anti_patterns:
  - id: backend-engineering.distributed.in-memory-try-catch-saga-rollback
    name: Orchestrate multi-service side effects with only in-memory try/catch rollback
    description: Calling external API A, then API B, then updating DB with only an in-memory catch block leaves orphaned billable resources or split state on crash, restart, or failed rollback.
    severity: warn
---

**Decision:** When a workflow spans multiple external services or databases with no shared ACID transaction, persist durable step progress before and after each external step, make both forward steps and compensating actions **idempotent and resumable**, and back them with reconciliation for stuck or orphaned resources.
- **Do not rely on in-memory `try/catch` for cross-service rollback:** Running `createStripeCustomer()` -> `provisionBucket()` -> `insertWorkspace()` and trying to undo earlier calls inside a `catch` block fails immediately if the process crashes, restarts, times out, or the compensating delete call itself returns `503`—leaving permanently orphaned billable cloud or payment resources.
- **Persist a durable step state machine & external IDs:** Record the workflow record and each external resource ID durably as each step completes (`pending -> payment_created -> resource_provisioned -> completed | compensating -> failed`). On retry or restart, resume from the last recorded step instead of blindly re-creating Step 1's external resource; pass deterministic workflow-scoped idempotency keys where the upstream API supports them, and otherwise query/reconcile by natural external reference before re-creating.
- **Design compensations & roll-forward recovery carefully:** Treat rollback/compensation (or **roll-forward** when an external step cannot be undone) as a first-class durable state that retries on transient failure. Treat `404 Not Found` as "compensation complete" **only** when the provider contract proves `(identity, resource_id)` `404` means the target is truly absent (not auth-hiding, wrong tenant, or eventual consistency—otherwise verify or escalate). Pair workflows with a periodic reconciler/sweeper for records stuck past their lease.

**Limits:** Single-database local transactions, pure read aggregations, and simple two-step local-commit + outbox event emissions (covered by transactional outbox delivery) do not need a full saga/workflow table.

**Example:** Tenant onboarding creates a cloud storage bucket, creates a billing subscription, and fails saving the local DB row; the pod restarts before `catch` finishes, leaving an active subscription and orphaned bucket forever. Persisting workflow state + external IDs per step, using deterministic idempotency keys, and running a durable compensation/sweeper worker prevents orphaned state.
