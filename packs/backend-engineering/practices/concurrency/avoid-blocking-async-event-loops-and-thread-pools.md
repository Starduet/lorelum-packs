---
id: backend-engineering.concurrency.avoid-blocking-async-event-loops-and-thread-pools
title: Keep Blocking I/O, Heavy CPU Work, and Sync Locks Off Async Runtime Threads
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: writing async backend handlers or workers in Node.js, Python asyncio, or Rust Tokio that call synchronous I/O, run heavy CPU work (hashing, compression, parsing, rendering), or acquire locks across await points
anti_patterns:
  - id: backend-engineering.concurrency.block-cooperative-event-loop
    name: Starve an async event loop or executor pool with synchronous I/O, CPU loops, or locks held across await
    description: Running blocking file/network calls or heavy CPU tasks directly on Node, asyncio, or Tokio worker threads freezes heartbeats, health probes, and unrelated requests, while holding sync locks across await deadlocks the runtime.
    severity: warn
---

**Reminder:** Keep blocking I/O, sustained CPU loops, and sync locks held across `.await` off cooperative async threads (Node event loop, Python `asyncio`, Rust Tokio).
- **Use async drivers & bounded offload pools:** Avoid running blocking I/O or sustained CPU inline on cooperative async workers—`fs.*Sync`/`zlib.*Sync`/`pbkdf2Sync` (Node), `requests`/`time.sleep`/sync DB drivers (Python `asyncio`), or `std::fs`/`thread::sleep`/heavy crypto (Tokio)—which freeze timers, `/livez`, and unrelated requests. Offload to **bounded** queues/pools (`worker_threads`/worker process; `asyncio.to_thread` keeps the loop responsive for blocking I/O, while GIL-bound Python CPU needs `ProcessPoolExecutor`—note thread count alone does not cap queued work; Tokio `spawn_blocking` / `rayon` with explicit concurrency limits).
- **Drop sync locks before `.await`:** Holding `std::sync::Mutex` **across** `.await` can deadlock the executor thread pool (and breaks `Send`), whereas short non-blocking critical sections dropped **before** `.await` are normal and preferred; use `tokio::sync::Mutex` only when the lock must be held across `.await` (such as async I/O or channel waits).

**Limits:** One-time boot initialization before serving traffic, microsecond in-memory critical sections dropped before `.await`, sync thread-per-request servers (sync Gunicorn), and Go goroutines (whose netpoller suspends goroutines on pollable sockets without occupying OS threads, while only truly blocking syscalls/cgo tie up threads) need no async offload wrappers.
