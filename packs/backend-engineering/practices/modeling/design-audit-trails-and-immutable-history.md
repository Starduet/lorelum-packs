---
id: backend-engineering.modeling.design-audit-trails-and-immutable-history
title: Design Append-Only Audit Trails for Sensitive Mutations and Regulated Reads
stage: design
severity: warn
tech_stack: [backend]
applies_when: implementing security audit logs, compliance trails, admin action history, sensitive data read logging, or versioned record history in a backend service
anti_patterns:
  - id: backend-engineering.modeling.mutable-or-best-effort-audit-log
    name: Drop required audit entries on crash, omit actor/impersonator context, or ignore read-access auditing
    description: Emitting mutation audits outside the transaction drops proof on crash, mutating history destroys forensic integrity, and assuming read endpoints share a write transaction breaks on read-only replicas.
    severity: warn
---

**Decision:** Write **append-only, immutable** audit records for regulated actions—matching durability to **committed mutations** (same transaction, verified transactional event store, or CDC/outbox audit pipeline) vs. **failed attempts and regulated reads** (dedicated durable sink outside a rolled-back or read-only tx)—capturing actor, impersonator, target, and sanitized context.
- **Separate four audit/logging classes & match durability:** **(1) Committed mutations** (permission grants, payouts, admin edits): record atomically with the state change (same DB transaction handle, append-only event store, or transactional outbox/CDC pipeline) so rollbacks leave no phantom success audits and commits never drop one. **(2) Failed security attempts** (denied access, auth failures): must survive a rolled-back business transaction—write to an independent durable sink/log. **(3) Regulated/break-glass reads** (which may hit read-only replicas): write to a dedicated durable audit store before releasing sensitive data (failing closed if compliance mandates it). **(4) Ordinary diagnostic logs:** keep separate from immutable compliance trails.
- **Capture forensic context without raw secrets or gratuitous PII:** Record UTC `occurred_at`, `tenant_id`, `actor_id` (plus `impersonator_id` when support acts on a user's behalf), `action`, `target_type`/`target_id`, `request_id`, and a sanitized diff or reason—stripping passwords, tokens, and keys. Where GDPR/privacy rules apply, reference actors/targets by opaque IDs, pseudonymize/truncate client IPs when full IP isn't legally required, and enforce a documented legal retention window before archival/purge.
- **Protect append-only integrity:** Restrict normal app DB roles to `INSERT`/`SELECT` on audit tables and partition/archive old audit logs separately from hot OLTP tables.

**Limits:** Ordinary internal diagnostic logs and non-regulated draft autosaves do not need transactional compliance audit tables.

**Example:** An admin role-grant logs audit history via fire-and-forget async after commit (dropping entries on blip and omitting impersonator ID), while a medical-record viewer tries to write an audit row on a read-only replica. Transactional mutation audits + dedicated durable read-audit writes with opaque IDs and retention policies fix both.
