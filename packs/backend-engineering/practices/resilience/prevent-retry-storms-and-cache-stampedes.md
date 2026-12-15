---
id: backend-engineering.resilience.prevent-retry-storms-and-cache-stampedes
title: Prevent Cascading Retry Storms and Hot-Key Cache Stampedes Under Load
stage: design
severity: warn
tech_stack: [backend]
applies_when: designing multi-hop service retries, circuit breakers, or high-concurrency cache misses and cold starts where synchronized retries or concurrent misses can amplify load and collapse downstream storage or dependencies
anti_patterns:
  - id: backend-engineering.resilience.cascading-retry-or-thundering-herd
    name: Multiply retries across service hops or let concurrent misses hammer a cold cache key
    description: Nested retries across callers turn a 3x retry into 9x–27x outage amplification, and simultaneous cache misses on an expired hot key slam the database with duplicate expensive queries.
    severity: warn
---

**Decision:** Bound aggregate retry amplification across service hops (never blindly stacking retries at every layer) and coalesce concurrent misses on expensive hot keys so a dependency slowdown or cache expiry does not snowball into total outage.
- **Stop multi-hop retry storms with budgets, single-layer ownership & circuit breaking:** Distinguish **total attempts** from **retries**: two layers each making 3 total attempts (1 initial + 2 retries) produce **9×** load, while three such layers produce **27×** (and 3 retries = 4 attempts yields **16×** across two layers). Propagate remaining request deadlines across hops, own retries at one deliberate boundary (disabling inner retries when callers already retry, or capping aggregate retries via a **retry budget**, e.g., <=10–20% of active requests), and fail fast via a circuit breaker / load shedding when a dependency is continuously failing.
- **Separate three distinct cache-stampede tools:** Do not conflate mechanisms: **(1) same-key coalescing** (`singleflight.Group` or keyed in-flight promise map) collapses concurrent misses on one hot key within **one process** (across 10 replicas, each pod still sends 1 refresh unless cross-node coordination or per-pod budgets apply); **(2) TTL jitter** (±10–20%) spreads expiry across **many distinct keys** (does not coalesce misses on a single key); **(3) stale-while-revalidate** serves stale values while refreshing (only guarantees one refresh when paired with coalescing/lease).
- **Decouple shared single-flight execution from the first caller's cancellation:** Never pass Caller 1's request `ctx` / `AbortSignal` directly to the shared backend fetch—if Caller 1 disconnects after 50ms, the shared fetch aborts and fails all waiting callers. Run the shared fill under its own bounded timeout while letting individual callers stop waiting on their own cancellation.

**Limits:** Low-traffic internal keys, cheap primary-key lookups where occasional duplicate hits are negligible, and single-hop CLI tools do not need single-flight registries or circuit-breaker machinery.

**Example:** Three service layers each make 3 attempts (27× load) while a hot config key expires across 10 pods without per-pod coalescing, and Caller 1's abort cancels the shared fill. Single-boundary retry budgets, process-local single-flight with a caller-independent fetch timeout, and TTL jitter across key groups stop the meltdown.
