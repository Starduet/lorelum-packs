---
id: backend-engineering.resilience.design-health-probes-and-startup-readiness
title: Match Health Probes, Startup Ordering, and Graceful Draining to Orchestrators
stage: design
severity: warn
tech_stack: [backend]
applies_when: implementing or modifying service health, readiness, or liveness checks, orchestrator or load-balancer probes (Kubernetes, ECS, systemd, ALB/Envoy), startup ordering, or graceful shutdown draining
anti_patterns:
  - id: backend-engineering.resilience.liveness-checks-external-dependencies
    name: Wire external dependencies into restart-triggering liveness checks or close listeners before LB drain
    description: Failing a restart-triggering health check on a downstream outage causes cascading fleet restart loops, and closing listening sockets before load-balancer unrouting completes drops in-flight traffic.
    severity: warn
---

**Reminder:** Judge every health check by the orchestrator's action on failure (**unroute vs. kill/restart**) and allow concurrent load-balancer unrouting to drain before closing sockets.
- **Local liveness, clean readiness & K8s graceful draining:** Keep restart-triggering checks (`/livez`, ECS health, systemd watchdog) strictly process-local—pinging DBs or external APIs turns downstream blips into fleet restart loops. Exclude optional dependencies from `/readyz` (and check whether shared-DB gating would pull all pods during partial degradation). On Kubernetes shutdown, EndpointSlice/LB removal runs **concurrently** with `preStop` while `terminationGracePeriodSeconds` starts immediately—give `preStop` **or** the app's `SIGTERM` handler (common in distroless containers) a short propagation pause before closing the listener, keeping pause + in-flight drain inside the grace period.
- **Startup behavior:** Fail fast on broken local config, boot unready (`503`) on transient downstream blips, and use `startupProbe` for slow local warmups rather than lengthening `/livez` timeouts.

**Limits:** Single-URL load-balancer checks with no automated restart probe legitimately test serving health; local dev binaries and short-lived batch jobs need no Kubernetes probe or `preStop` choreography.
