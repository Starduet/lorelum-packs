---
id: backend-engineering.ops.design-health-probes-and-startup-readiness
title: Match Health Probes, Graceful Shutdown, and Pool Budgets to Orchestrator Behavior
stage: design
severity: warn
tech_stack: [backend]
applies_when: implementing or modifying /healthz, /readyz, /livez endpoints, Kubernetes or load-balancer health probes, service startup ordering, or sizing shared connection pools across replicas
anti_patterns:
  - id: backend-engineering.ops.liveness-checks-external-dependencies
    name: Wire external dependencies into process-killing liveness probes or oversize per-replica pools
    description: Failing liveness on a downstream outage triggers cascading pod restarts once failure thresholds trip, and per-replica pools sized without replica count exhaust database connections.
    severity: warn
---

**Decision:** Judge every health probe by what the orchestrator does on failure (**unroute vs. kill/restart**) and whether that helps; keep liveness local, drain cleanly on shutdown, and size connection pools across the whole replica fleet.
- **Keep liveness process-local; scope readiness carefully:** A failing `/livez` kills/restarts the container once `failureThreshold × periodSeconds` trips—checking Postgres, Redis, or external APIs inside liveness cannot fix downstream outages and triggers restart loops. Keep liveness strictly process-local (event loop/core alive). Exclude optional dependencies from `/readyz`, and evaluate whether gating readiness on a shared DB would pull all replicas out during partial degradation.
- **Coordinate Kubernetes `preStop`, readiness flip, and drain:** On pod termination, `preStop` runs **before** `SIGTERM` and `terminationGracePeriodSeconds` starts ticking immediately. Flip `/readyz` unhealthy and allow a short EndpointSlice/LB propagation delay (`preStop` or brief sleep before closing the listener) to avoid `502`/`ECONNREFUSED`.
- **Startup checks & fleet-wide pool budgets:** Fail fast on invalid local config/secrets before listening, but boot unready (`/readyz` = `503`) rather than crash-looping on transient DB outages (use `startupProbe` for slow local warmups). Reuse shared DB/Redis/HTTP pools per process and verify `replicas × workers_per_replica × maxOpen_per_worker <= DB connection budget` (leaving migration/admin headroom).

**Limits:** Single-endpoint load-balancer health checks with no automated restart liveness probe legitimately reflect serving health; frameworks/drivers whose default pool limits already fit the fleet budget need no redundant explicit knobs.

**Example:** Wiring `/healthz` (pinging Postgres + webhook API) to both `livenessProbe` and `readinessProbe` with `maxOpen = 100` across 12 pods (300-connection Postgres) causes restart loops and pool exhaustion. Local `/livez`, clean `/readyz`, and fleet-budgeted `maxOpen` fix both.
