---
id: backend-engineering.modeling.define-aggregate-ownership-and-invariants
title: Define Single Write Ownership for Cross-Table and Multi-Entity Invariants
stage: design
severity: warn
tech_stack: [backend]
applies_when: modeling multi-table domain invariants, deciding which module or service owns writes to shared tables, or choosing between atomic single-boundary enforcement and asynchronous convergence across aggregates
anti_patterns:
  - id: backend-engineering.modeling.split-write-ownership-invariant
    name: Enforce one business invariant across uncoordinated writers or read-only checks
    description: Allowing multiple modules, workers, or services to mutate related tables independently breaks cross-entity invariants like seat limits, quota totals, or parent-child state rules under concurrency.
    severity: warn
---

**Decision:** Assign every business invariant a **single authoritative write boundary**—keep fields that must always agree inside one transactional aggregate or owning module, and make cross-aggregate rules explicitly **eventually consistent with compensation or reconciliation**.
- **Separate strict atomic invariants from eventual cross-boundary rules:** Ask whether an invariant truly cannot be violated even briefly (e.g., workspace seat cap, single active primary domain, non-negative credit balance) vs. whether temporary skew is acceptable and repairable (e.g., updating a search count, syncing an org display name to billing). Keep strict invariants under **one write authority** backed by DB constraints, conditional writes, or a shared serialized guard—never scatter updates to the same tables across unrelated services.
- **Stop secondary modules from bypassing the owning boundary:** When Module B directly executes `UPDATE workspaces SET ...` or mutates Module A's child tables, Module A's transition checks, audit entries, and side-effect outbox rows get skipped. Route mutations through the owning module's command boundary (or API/event contract) while allowing read-only projections or reporting queries where decoupled.
- **Keep aggregates small enough to avoid hot-row contention:** Do not cram unbounded child collections (millions of events or messages) under one root lock. Store only the minimal summary/counter or version guard on the owning root when enforcing bounded invariants, and move high-churn non-invariant children out.

**Limits:** Read-only reporting views, analytics replicas, and simple single-table CRUD models with no cross-entity invariants do not need formal DDD aggregate layers.

**Example:** Invitations, SSO auto-provisioning, and billing seat-downgrades each query `COUNT(*)` on `memberships` and write independently; concurrent signups exceed the workspace seat limit and skip audit hooks. Giving `WorkspaceMembership` one owning command boundary—locking/fencing the workspace seat guard under the right DB isolation—enforces the cap across every caller.
