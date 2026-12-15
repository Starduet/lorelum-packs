---
id: code-review.logging.check-log-changes
title: Check the Effects of Changed Logs, Redaction, and Audit Events
stage: review
severity: warn
tech_stack: [code-review]
applies_when: reviewing a diff that changes logging, audit events, redaction, log levels or filters, or the order of middleware that produces or consumes logs
anti_patterns:
  - id: code-review.logging.log-leaks-or-hides-the-failure
    name: A log exposes data or hides a required failure
    description: A reachable log exposes protected data, crashes while formatting diagnostic arguments, or removes or misroutes a required diagnostic or audit event.
    severity: warn
---

**Decision:** Trace logged values to the configured sink and redaction pipeline, and trace error/audit events through middleware order, early returns, levels, filters, and sampling.
- **Sensitive data exposure:** Secrets, tokens, credentials, cookies, signed URLs, or protected user/tenant payloads reach an unredacted sink, error response, or structured log field.
- **Lost or misrouted diagnostics & audits:** Reordered middleware, early returns, downgraded levels, or filters silently drop a required audit event or remove error context operators rely on.
- **Log-path side effects:** Evaluating, formatting, or serializing log arguments throws, mutates state, or does unexpected work (even on filtered-out levels) that breaks the request or masks the original error.
- **Severity:** Proven secret/PII exposure, log-path crashes masking errors, and dropped required audit/diagnostic events are **Fix in this PR**; unverified log-volume/level concerns are **Non-blocking suggestions** or open questions unless call frequency and sink impact are established in repo code.

**Limits:** Do not demand duplicate logs, flag opaque IDs as sensitive without checking policy, or assume ordinary diagnostic logs require audit-grade durability.
