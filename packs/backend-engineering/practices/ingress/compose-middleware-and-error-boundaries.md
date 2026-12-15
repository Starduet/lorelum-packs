---
id: backend-engineering.ingress.compose-middleware-and-error-boundaries
title: Preserve Error Provenance and Committed-Response Boundaries in Server Pipelines
stage: design
severity: warn
tech_stack: [backend]
applies_when: translating internal or upstream dependency errors at a backend API or RPC boundary, handling errors after a streaming response has committed, or composing server-side middleware, interceptors, or handler pipelines
anti_patterns:
  - id: backend-engineering.ingress.broken-chain-or-misclassified-error
    name: Misclassify dependency failures or mutate an already-committed server response
    description: Collapsing upstream dependency faults into caller input errors via fragile string matching, writing fallback payloads after headers or streaming started, or corrupting middleware/interceptor chains hides real failures.
    severity: warn
---

**Decision:** Translate errors with structured types (never message substrings), respect irreversible committed-response/streaming boundaries, strip stacks/SQL/credentials from responses and credentials from diagnostics, and keep observable error contracts consistent across all server dispatch paths and interceptors.
- **Preserve error provenance and retryability:** Never collapse upstream dependency faults (DB timeouts, network resets, third-party outages, internal bugs) into caller `4xx`/invalid-argument errors—and never branch on `err.message.includes(...)`. Use typed error classes, `errors.Is`/`errors.As`, or explicit boundary wrapping so dependency faults stay diagnosable and retryable across HTTP, RPC, or messaging boundaries.
- **Guard committed & streaming responses and redact secrets:** Once response headers flush or a stream begins sending chunks, an error interceptor cannot rewrite status codes or emit a normal JSON error envelope over partial output—check committed/`headersSent` state and abort or emit a stream-appropriate error frame/trailer. Strip raw stack traces, SQL, and credentials from external responses (and never log raw credentials in internal diagnostics).
- **Keep continuation chains & multi-path error contracts consistent:** Follow the framework's actual continuation and error-propagation model (e.g., Express callback `next()`/`next(err)`, Koa/Hono `await next()` onion unwinding, or ASGI/gRPC wrapper interceptors)—never invoke continuation twice, drop awaited errors, or fall through after writing a response. When a server has multiple dispatch paths (e.g., fast static path + general middleware stack), verify every path delivers the same observable error contract.

**Limits:** Short-circuiting middleware (auth rejection, `429`, cache hit) intentionally omits `next()`; internal helpers should propagate typed errors upward rather than translating redundantly at every layer.

**Example:** Catching an upstream fault with `err.message.includes("invalid")` maps an upstream schema bug to non-retryable `400`, while a mid-stream CSV throw triggers `res.status(500).json(...)` after headers flushed (`ERR_HTTP_HEADERS_SENT`). Typed dependency errors and committed-stream guards fix both.
