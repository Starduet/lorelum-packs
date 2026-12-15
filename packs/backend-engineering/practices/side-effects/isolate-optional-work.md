---
id: backend-engineering.side-effects.isolate-optional-work
title: Isolate Optional Side Effects from the Primary Result
stage: design
severity: warn
tech_stack: [backend]
applies_when: a primary backend operation or committed transaction triggers optional or best-effort side effects (notifications, webhooks, emails, enrichment, analytics, telemetry, cache warming) whose failure, timeout, or concurrency combinator could fail or stall the primary result
anti_patterns:
  - id: backend-engineering.side-effects.failure-controls-primary-result
    name: Make committed work look failed after an optional operation
    description: An exception, timeout, or full queue in best-effort side-effect work turns a completed primary operation into a failure or hang and induces duplicate retries.
    severity: warn
---

**Decision:** Confirm ancillary work is truly **best effort** (never demoting required audit, auth, billing, or consistency writes), then isolate it after primary commit so its exceptions, latency, or full queues cannot fail or stall the primary response.
- **Isolate both exceptions and latency:** Catching throws does not stop a hanging webhook or notification client from timing out a committed order and triggering duplicate caller retries—give inline best-effort work a strict bounded share of the request deadline with cancellation on expiry.
- **Watch all-or-nothing concurrency combinators:** Joining primary and optional work leaks failures across them—JS `Promise.all` rejects without cancelling sibling promises (primary commit may still finish after returning an error); Python `asyncio.TaskGroup` cancels siblings on non-`CancelledError` failures; Go `errgroup.WithContext` cancels its derived context on first error (and on `Wait()` return). Run optional work with isolated error capture and its own budget.
- **Check queue overflow & crash durability:** On bounded queues/exporters/network sinks, inspect full-buffer behavior (block/drop/throw) and pick bounded non-blocking behavior for best-effort paths. In-process detached tasks are not durable across crashes—if a side effect must happen eventually, use durable delivery rather than fire-and-forget.

**Limits:** Optional work with an already-verified tight deadline, non-blocking bounded queue, and isolated error capture needs no extra broker; standard non-blocking local log calls or in-memory counters need no ad-hoc `try/catch` wrappers.

**Example:** An order endpoint commits DB state, then awaits a best-effort webhook with no timeout; a webhook stall returns `500` and the client retries, placing a duplicate order. Returning the committed order through a bounded, non-throwing best-effort path prevents the duplicate.
