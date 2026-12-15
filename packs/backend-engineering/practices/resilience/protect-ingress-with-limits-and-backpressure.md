---
id: backend-engineering.resilience.protect-ingress-with-limits-and-backpressure
title: Protect Service Ingress with Size Limits, Rate Limits, and Backpressure
stage: design
severity: warn
tech_stack: [backend]
applies_when: bounding inbound HTTP/RPC payload or decompression sizes, designing rate limits or tenant quotas, or protecting inbound work queues and worker pools under load
anti_patterns:
  - id: backend-engineering.resilience.unbounded-ingress-buffer-or-broken-rate-limit
    name: Buffer unbounded inbound payloads or enforce limits after allocation
    description: Enforcing size caps only after reading full bodies or archives into RAM, mistaking per-instance limiters for global quotas, or processing already-disconnected queued work causes OOMs and overload collapse.
    severity: warn
---

**Decision:** Enforce inbound byte caps **before** memory allocation or decompression, match rate-limiter scope to instance protection vs. shared tenant quotas (never trusting raw `X-Forwarded-For`), bound internal queues, and shed disconnected or excess work early.
- **Cap bytes before buffering and after decompression:** Verify limits run *before* `Buffer.concat`/`io.ReadAll`/`req.arrayBuffer()` and cover wire bytes, **decompressed bytes** (gzip/br/zip/tar bombs), per-part limits, and total request size. Stream large uploads to disk/object storage with a running byte counter.
- **Trusted IP extraction & limiter scope:** Extract client IP only from trusted proxy hops. Distinguish **instance protection** (a local per-replica limiter protects local CPU/RAM) from a **shared tenant/billing quota** (requiring gateway, partition-owner, or shared-store coordination such as Redis with an explicit fail-open vs. fail-closed policy).
- **Bound queues, shed disconnected callers & isolate heavy routes:** Cap in-memory queues (Python default `asyncio.Queue(maxsize=0)` is unbounded), skip/cancel queued work once the HTTP client disconnects, reject excess load early (`429`/`503`, adding `Retry-After` when a real backoff applies), and put tighter concurrency caps on CPU/RAM-heavy routes (hashing, PDF/image rendering, bulk exports, AI/search).

**Limits:** Check whether the server, framework, or edge proxy already enforces default body caps or gateway rate limits before flagging; single-user local tools and low-traffic internal routes without exhaustion risk need no extra limiters.

**Example:** An upload route checks `content.length <= MAX_BYTES` only after `await req.arrayBuffer()`, unzips without a decompressed cap, and renders PDFs queued for clients disconnected 60s earlier. Streaming byte caps, abort-on-disconnect, and heavy-worker concurrency bounds fix both.
