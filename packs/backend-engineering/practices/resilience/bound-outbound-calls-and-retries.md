---
id: backend-engineering.resilience.bound-outbound-calls-and-retries
title: Bound Deadlines, Safe Retries, and Resource Cleanup on Outbound Calls
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: configuring deadlines, timeouts, retry loops, connection/body cleanup, or fan-out concurrency on outbound server-side HTTP, RPC, or third-party service calls
anti_patterns:
  - id: backend-engineering.resilience.unbounded-client-or-unsafe-retry
    name: Leave outbound calls without overall deadlines, safe retry preconditions, or body cleanup
    description: Relying on missing or stage-only client timeouts, retrying non-idempotent or non-replayable requests without budget, or leaking response bodies exhausts pools and amplifies outages.
    severity: warn
---

**Decision:** Give every outbound call an explicit **overall deadline** bounded by the caller's remaining budget, retry only when all four safety preconditions hold, cap variable fan-out concurrency, and clean up response bodies per attempt.
- **Set overall deadlines (stage timeouts are not total deadlines):** Go `http.DefaultClient` has no overall `Client.Timeout` (despite `DefaultTransport` dial/TLS/idle timeouts); Python `requests` has no default timeout and `(connect, read)` bounds only per-read gaps (not slow-trickling downloads); `httpx` defaults to 5s per-stage activity timeout (not a total call deadline); Node `fetch`/`undici` uses multi-minute stage timeouts unless passed `AbortSignal.timeout(...)`. Derive deadlines from incoming request context (`context.WithTimeout` / `AbortSignal.any`) so caller disconnects cancel outbound work.
- **Require all four preconditions before retrying:** **(1) retryable fault** (reset, timeout, `429`, `502`/`503`/`504`—avoid blind retries on `400`/`403`/`404`/`422`; targeted single retry after `401` token refresh or contracted eventual-consistency visibility wait is valid), **(2) idempotent or deduplicated operation**, **(3) replayable request body** (rebuild/re-open the body per attempt—note Go's `req.GetBody` is used by redirects, not auto-reset in manual retry loops; streaming uploads and consumed Fetch bodies cannot be re-sent as-is), and **(4) retry count + remaining deadline budget allow it**. Use capped jittered backoff; if `Retry-After` exceeds remaining deadline, fail rather than oversleeping or hammering early.
- **Clean up bodies per attempt & cap fan-out:** Close bodies on non-2xx/error paths too—in Go, close per attempt (never `defer resp.Body.Close()` inside a retry loop) and drain only bounded small HTTP/1.1 unread bodies (`io.Copy(io.Discard, io.LimitReader(...))`) before closing so keep-alive reuse does not waste bandwidth/budget; in Node `fetch`/`undici` consume/cancel unread bodies; in Python use context managers + shared pooled clients. Cap variable fan-out concurrency with a semaphore/worker pool.

**Limits:** Do not stack duplicate retry loops or deadline wrappers around an SDK, shared client, or mesh that already enforces them; tiny fixed fan-outs (2–3 calls) need no semaphore; long-lived streams (SSE, large uploads) use connect/header/idle timeouts instead of a short total cap.

**Example:** A Go retry loop uses `http.DefaultClient.Do(req)` with a streaming `io.Reader` body and `defer resp.Body.Close()` inside the loop—retries send empty bodies, slow peers hang, and failed attempts leak sockets. Passing a deadline context, rebuilding the request body per attempt, bounding drain+close per attempt, and capping jittered retries fixes all three.
