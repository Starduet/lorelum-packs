---
id: backend-engineering.distributed.handle-clocks-timezones-and-scheduling
title: Handle Clocks, IANA Timezone Windows, and Scheduled Jobs Safely
stage: design
severity: warn
tech_stack: [backend]
applies_when: measuring backend timeouts, TTLs, or leases, evaluating IANA timezone, DST, or midnight local-time windows (such as quiet hours or business hours) and recurring schedules with injected clocks, or coordinating periodic tickers, cron jobs, and multi-replica catch-up
anti_patterns:
  - id: backend-engineering.distributed.wall-clock-or-uncoordinated-schedule
    name: Measure durations with wall clocks, mishandle IANA DST/midnight windows, or run uncoordinated crons
    description: Computing timeouts with Date.now breaks on NTP steps, flattening IANA zones or ignoring DST gaps/repeats and midnight wrap-around corrupts local-time windows, and uncoordinated per-replica crons duplicate side effects.
    severity: warn
---

**Decision:** Use **monotonic clocks** for in-process durations and **UTC instants** across processes; inject clocks for testability; evaluate **IANA local-time windows and recurring schedules** dynamically across DST and midnight boundaries; and make periodic job re-entry, cluster slot ownership, and catch-up explicit.
- **Monotonic clocks locally; UTC instants & injected clocks across boundaries:** Measure timeouts, backoff, and local TTLs with monotonic clocks (`performance.now()`, `time.monotonic()`, Go `time.Now()`/`time.Since(t)`, Rust `Instant`), not wall clocks (`Date.now()`, `time.time()`), which jump on NTP steps. Watch clock caveats: Go `time.Since(t)` loses its monotonic reading after serialization, `t.UTC()`, or `t.Round(0)`; whether monotonic clocks pause during host/VM suspend depends on OS and clock source (pick the clock matching your suspend-expiry contract). Across machines (JWT `exp`, DB/Redis leases), persist UTC instants with skew tolerance or authoritative storage time (note Postgres `NOW()` returns **transaction start time**, whereas `clock_timestamp()` advances mid-transaction), and inject clocks into domain evaluators for testability.
- **IANA local-time windows, DST transitions & midnight wrap-around:** Store venue/user-anchored rules as wall-clock time + **IANA timezone ID** (`America/New_York`), never a fixed UTC offset (`-05:00`) that drifts at DST. When evaluating local-time windows (quiet hours, business hours, daily cutoffs), convert the UTC instant into the target IANA zone at evaluation time, explicitly handle **midnight-spanning windows** (`22:00–07:00` where `start > end`, including day-of-week shifts across midnight), **DST spring-forward gaps** (nonexistent local times like `02:30`), and **DST fall-back repeats** (ambiguous `01:30` occurring twice) per contract—and distinguish fixed UTC intervals, IANA-anchored rules, and floating device-local reminders.
- **Serial tickers vs. overlapping async timers, cluster slots & crash recovery:** Serial Go `for range ticker.C { run() }` drops/delays slow ticks rather than overlapping; unawaited async callbacks (`setInterval(async () => ...)`) or per-tick goroutines/tasks do overlap—guard re-entry where needed. For cluster-wide jobs, claim `(job_name, scheduled_slot)` atomically in shared storage (or use a single external scheduler) with idempotent execution, add a **lease/reclaim policy** so a worker crashing after claiming a slot does not permanently abandon that slot, and define whether downtime skips, coalesces, or replays missed slots with bounded concurrency.

**Limits:** Per-replica local housekeeping (refreshing local caches/JWKS, flushing metrics) and single-process CLIs need no distributed slot claims; pure UI/domain calendar dates (birthdays, month-end anchors) belong to calendar-value semantics.

**Example:** Evaluating `22:00–07:00 America/New_York` quiet hours via a stored `-05:00` offset or naive `start <= now < end` breaks on DST and midnight wrap-around, while `setInterval(async () => sendDigests(), 60_000)` on 3 pods overlaps and triplicates sends. Using an injected UTC clock projected into IANA local time (handling `start > end` and DST gaps/repeats), guarded re-entry, and atomic `(job, slot)` DB claims fixes both.
