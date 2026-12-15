---
id: backend-engineering.architecture.design-graceful-degradation-and-fallbacks
title: Classify Critical vs. Degradable Dependencies and Keep Fallbacks Truthful
stage: design
severity: warn
tech_stack: [backend]
applies_when: deciding how a backend endpoint or service responds when a downstream dependency, cache, search service, recommendation engine, or secondary datastore fails or degrades
anti_patterns:
  - id: backend-engineering.architecture.deceptive-empty-fallback-or-hard-fail-on-optional
    name: Return fake empty data as truth on failure or fail core flows when an optional enrichment breaks
    description: Swallowing a dependency outage into an empty list misleads callers and caches bad state, while treating optional recommendations or analytics as hard dependencies takes down core checkout or login.
    severity: warn
---

**Decision:** Classify every dependency on a request path as **critical** (must fail loudly and closed) or **degradable** (can serve bounded stale data, omit a non-essential section, or defer work), and never disguise a degraded fallback as authoritative fresh truth.
- **Judge criticality by user-visible outcome & durability contract:** Authentication, authorization, primary data writes, and immediate reservations that the caller relies on are critical—fail closed rather than silently bypassing checks or returning partial writes. By contrast, optional enrichments (recommendations, badges) can be omitted/degraded, and some durable obligations (such as deferred billing settlement or usage metering backed by an outbox/reconciler) can be **reliably deferred** without blocking the synchronous user flow when the contract permits.
- **Never mask an outage as "empty" or "not found" without signaling degradation:** Returning `[]` or `null` when a search service or downstream API times out tricks callers (and caches!) into treating an outage as "zero results" or "account has no items"—and can trigger destructive client sync logic. Return an explicit `degraded`/`partial` signal, serve clearly bounded stale cache (stale-if-error), or fail explicitly if accuracy is required.
- **Keep degraded fallbacks simple and exercised:** A fallback path that relies on the same overloaded DB or has never been tested often fails worse than failing fast. Prefer static defaults, cached snapshots, or clean section omission over complex secondary query paths.

**Limits:** Single-datastore CRUD endpoints with no secondary dependencies should fail directly with structured errors rather than inventing synthetic fallback data; post-commit write-path async side effects (webhooks, notifications) belong to optional-work isolation rather than read-path degradation.

**Example:** A billing page loads invoices (critical) plus usage insights from an analytics service (degradable). When analytics times out, failing the whole page blocks invoice downloads—yet returning `insights: []` with `200 OK` tricks users into thinking usage dropped to zero. Failing loudly on invoice errors while returning `insights: null, insightsStatus: "unavailable"` keeps billing usable and truthful.
