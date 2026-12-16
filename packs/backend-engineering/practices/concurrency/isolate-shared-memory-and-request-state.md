---
id: backend-engineering.concurrency.isolate-shared-memory-and-request-state
title: Prevent Shared Mutable Memory Races and Cross-Request State Bleed
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: storing request-scoped state, sharing maps, slices, or mutable objects across goroutines or threads, mutating shared HTTP/DB client config, or using module-level globals in concurrent backend handlers
anti_patterns:
  - id: backend-engineering.concurrency.shared-mutable-request-bleed
    name: Mutate module globals, shared clients, or unsynchronized collections across concurrent requests
    description: Module-level mutable state or mutated shared clients bleed User A's headers or context into User B, while unsynchronized Go map writes trigger unrecoverable fatal crashes and slice aliasing corrupts concurrent reads.
    severity: warn
---

**Reminder:** Never store per-request state in module globals or mutate shared client config across concurrent requests, and synchronize or clone shared in-memory collections.
- **Stop cross-request bleed:** Reusing thread-safe pooled transports/clients is good—**mutating** per-request auth, cookies, or default headers on a shared `axios`/`requests.Session`/`httpx.Client`/`http.Client`, Python mutable default args (`headers={}`), or module globals leaks User A into User B. Keep shared clients immutable after init and pass per-request options explicitly (or isolate via `AsyncLocalStorage` / `contextvars` / Go `context.Context`).
- **Guard Go maps/slices & shared snapshots:** Concurrent Go `map` read+write **can trigger a fatal runtime crash `recover()` cannot catch** (never treat passing tests without `-race` as safe; use `sync.RWMutex`/`sync.Map`). Clone shared Go slices before mutating/returning (copied headers share backing arrays), never reuse `sync.Pool` buffers after `Put`, and swap immutable config snapshots (`ArcSwap`/`atomic.Pointer`) instead of mutating in place.

**Limits:** Startup-only read-only constants, thread-safe clients passed per-call options, and single-request CLIs need no extra synchronization wrappers.
