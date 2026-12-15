---
id: backend-engineering.pipeline.compose-middleware-and-error-boundaries
title: Preserve Error Provenance and Committed-Response Boundaries in Server Pipelines
stage: design
severity: warn
tech_stack: [backend]
applies_when: translating internal or upstream dependency errors at a backend API boundary, handling server errors after a streaming HTTP response has committed, or composing server-side Express/Koa/Hono/RPC middleware chains
anti_patterns:
  - id: backend-engineering.pipeline.broken-chain-or-misclassified-error
    name: Misclassify dependency failures or mutate an already-committed server response
    description: Collapsing upstream dependency faults into caller input errors via fragile string matching, writing fallback JSON after headers/streaming started, or corrupting single-continuation middleware chains hides real failures.
    severity: warn
---

**Decision:** Translate errors with structured types (never message substrings), respect irreversible committed-response/streaming boundaries, strip stacks/SQL/credentials from responses and credentials from diagnostics, and keep error contracts consistent across server dispatch paths.
- **Preserve error provenance and retryability:** Never collapse upstream dependency faults (DB timeouts, resets, third-party outages, internal bugs) into caller `4xx` errors—and never branch on `err.message.includes(...)`. Use typed error classes, `errors.Is`/`errors.As`, or explicit wrapping so dependency faults remain diagnosable and retryable.
- **Guard committed & streaming responses and redact secrets:** Once headers flush or streaming begins, error middleware cannot rewrite status codes or emit a JSON error envelope—check committed/`headersSent` state and abort or emit a stream-appropriate error event. Keep raw stack traces, SQL, and credentials out of responses (and never log raw credentials in internal diagnostics).
- **Single-continuation middleware & multi-path consistency:** In Express/Koa/Hono-style middleware, invoke `next()` at most once (consistently returning/awaiting it) and do not fall through after writing a response. Ensure all router dispatch paths (e.g., fast static + middleware stack) uphold the same observable error contract.

**Limits:** Short-circuiting middleware (auth rejection, `429`, cache hit) intentionally omits `next()`; internal helpers should propagate typed errors rather than translating redundantly at every layer.

**Example:** Catching an upstream fault with `err.message.includes("invalid")` maps an upstream schema bug to non-retryable `400`, while a mid-stream CSV throw triggers `res.status(500).json(...)` after headers sent (`ERR_HTTP_HEADERS_SENT`). Typed dependency errors and committed-stream guards fix both.
