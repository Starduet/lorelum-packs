---
id: backend-engineering.data.budget-database-and-downstream-capacity
title: Budget Connection Pools, Fleet Surge Capacity, and Workload Isolation End-to-End
stage: design
severity: warn
tech_stack: [backend]
applies_when: sizing database, Redis, or downstream connection pools across replicas and worker fleets, handling rolling deploys or autoscaling surges, configuring pool acquisition timeouts, or isolating heavy batch/analytics queries from live OLTP traffic
anti_patterns:
  - id: backend-engineering.data.oversized-fleet-pool-or-unisolated-bulk-load
    name: Size connection pools for one instance in isolation or let background jobs exhaust live OLTP capacity
    description: Multiplying per-pod pool settings across autoscaled replicas, rolling-deploy surge pods, and background workers exhausts database connection limits and starves user-facing traffic.
    severity: warn
---

**Decision:** Budget shared database and downstream connection/concurrency limits across the **entire worst-case fleet**—including autoscaling maximums, rolling-deploy surge, multiple pools per process, background workers, and admin/migration headroom—bound pool-wait queues, and isolate heavy workloads from live OLTP traffic.
- **Do the full fleet connection math (not steady-state pod count):** Compute `max_replicas (with autoscaling + rolling maxSurge rounding up + terminating pods still draining) × worker_processes × pools_per_process × max_open_connections` **plus** cron/async workers, read/write splits, migrations, and reserved superuser/admin slots—and keep that total safely below the database or pooler's limits (distinguishing PgBouncer's client-facing `max_client_conn` from its backend `default_pool_size` against DB `max_connections`).
- **Bound pool acquisition waits & queue depths:** Give pool checkouts a short explicit acquisition timeout (`acquireTimeout`, `pool_timeout`, Go `ctx` deadline) so callers fail fast with `503` instead of piling up thousands of goroutines/promises waiting 30 seconds for a saturated DB—which turns brief DB latency spikes into cascading memory exhaustion and retry storms.
- **Isolate bulk, analytics, and noisy-tenant workloads from live OLTP:** Heavy exports, backfill workers, and reporting queries share CPU, I/O, buffer cache, and connections with checkout/login unless separated. Give background workers their own smaller pool/concurrency caps, route heavy reads to dedicated read replicas when staleness is acceptable, and enforce per-tenant concurrency budgets so one tenant's bulk job cannot starve the shared database.

**Limits:** Single-instance local tools, embedded SQLite apps, and low-concurrency internal services whose default pool size fits comfortably under DB limits need no dedicated pooler tier or replica split.

**Example:** An API sets `pool.max = 25` per pod for a Postgres instance with `max_connections = 200`. At 6 pods (150 connections) it looks fine until autoscaling hits 10 pods during a rolling deploy (+25% `maxSurge` rounds up to 13 pods, plus terminating pods and 2 background workers: `>= 15 × 25 = 375`), triggering `too many clients` and locking out ops migrations. Sizing per-process pools against worst-case surge + workers, adding PgBouncer, and capping background worker pools prevents fleet-wide collapse.
