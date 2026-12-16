---
id: backend-engineering.concurrency.own-task-lifetimes
title: Give Every Background Task a Lifetime Owner and Clean Shutdown
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: spawning or detaching background tasks, goroutines, or async workers, or changing task cancellation, joining, unhandled rejection observation, or graceful service shutdown
anti_patterns:
  - id: backend-engineering.concurrency.unowned-work
    name: Start work without an owner after the caller exits
    description: Background work keeps using closed dependencies, blocks forever on unread channels, leaks silently, or fails unhandled after its caller exits because no owner observes, cancels, or joins it.
    severity: warn
---

**Decision:** Assign every background task a concrete lifetime owner (request, job record, supervisor, or process), defining when it stops, who observes its errors, and who joins it before shared pools/files close on shutdown.
- **Cancellation signals do not prove exit—check blocking sites & shutdown order:** Inspect blocked I/O, retries, and **channel sends** (`ch <- item` without `select` on `ctx.Done()` hangs shutdown forever if the consumer exits early). Shut down in order: stop admitting work -> drain/cancel in-flight tasks under a deadline -> join workers -> close DB pools/handles last (never report clean drain if deadline expired with live workers).
- **Runtime cancellation & error traps:**
  - **Python `asyncio`:** Loop keeps only weak refs—store strong refs and observe exceptions; `TaskGroup` awaits children and cancels siblings on non-`CancelledError` failures (do not swallow `CancelledError`); `asyncio.shield` shields the inner task while caller still gets `CancelledError` and must not close shared resources.
  - **Node / Go:** `void refresh()` drops promise rejections (attach error handling/supervisor). Go `CancelFunc` only closes `ctx.Done()` without waiting—select on `ctx.Done()` in loops/channels and join goroutines (`WaitGroup`/`errgroup`) before closing pools.
  - **Rust `tokio`:** Dropping an unspawned future stops polling at `.await`; `tokio::spawn` detaches work if `JoinHandle` is dropped; `abort()` cancels only at the next runtime yield (running `spawn_blocking` cannot be aborted mid-run). `JoinSet` surfaces cancellation/panics via `JoinError` (still check inner `Result::Err`), while `tokio_util::task::TaskTracker::wait()` completes only after **both** `tracker.close()` and the tracked set empties (and does not return task errors).

**Limits:** In-process ownership does not provide crash durability (`SIGKILL`/OOM) or stale-write protection. In review, check whether the called helper or framework supervisor already observes errors and joins tasks before flagging.

**Example:** A Go producer sends to an unbuffered channel without `select` on `ctx.Done()`; when the consumer exits early and cancels, `wg.Wait()` hangs shutdown. Selecting on `ctx.Done()` and joining before closing the DB pool prevents leaks and use-after-close crashes.
