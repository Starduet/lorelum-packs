---
id: backend-engineering.caching.design-safe-caches-and-invalidation
title: Scope Cache Keys, Bounds, Value Isolation, and Invalidation to Consistency Contracts
stage: design
severity: warn
tech_stack: [backend]
applies_when: adding or modifying an application-level in-memory, Redis, or distributed backend cache (rather than HTTP response caching headers), including cache keys, TTLs, eviction, or invalidation around database or API state
anti_patterns:
  - id: backend-engineering.caching.unbounded-or-stale-refill-cache
    name: Cache without complete keys, bounds, value isolation, or stale-refill awareness
    description: Omitting tenant or scope keys, leaving long-lived maps unbounded, sharing mutable references, or assuming post-commit delete prevents concurrent stale refills causes leaks, OOMs, or persistent stale reads.
    severity: warn
---

**Decision:** Match every application cache to its freshness contract (**eventual**, **read-your-own-writes**, or **strict**), with complete scoped keys, hard memory bounds, value isolation, and post-commit invalidation across all writers.
- **Complete keys & rolling-deploy format tolerance:** Include every input changing the output (`tenant_id`/`org_id`, caller/role visibility scope, locale/currency, query params). Ensure shared caches (Redis) survive rolling deploys via versioned key prefixes, backward-compatible deserialization, or explicit flush.
- **Bound long-lived in-memory caches:** Never leave a process-lived `Map`, `dict`, or `sync.Map` keyed by user/request/URL unbounded—set an entry or byte cap with eviction (LRU/LFU/FIFO) plus a TTL whenever backing data changes.
- **Post-commit delete still has a concurrent stale-refill race:** Never delete before DB commit (readers immediately re-cache pre-commit rows). Delete **after commit** across every writer—**and** know the remaining 4-step race: Reader reads `V1` -> Writer commits `V2` and deletes cache -> Reader writes stale `V1` back. Short TTL only bounds eventual staleness; strict/read-your-own-writes consistency requires version-gated/CAS fills (`cachedVersion < rowVersion`), reading primary storage directly, or skipping caching. Single-process caches are not invalidated by writes on other replicas.
- **Isolate mutable values & transient errors:** JS/Python caches share object refs and Go caches share pointers/slices/maps—freeze, copy, or store immutable/serialized values. Never long-TTL negative-cache `5xx`, timeouts, or permission errors as "not found".

**Limits:** Match each exception to its own dimension—request-scoped memoization and fixed startup tables need no LRU; primitives/frozen objects/plain Go value structs need no defensive copies (immutable values can still go stale and still need TTL/invalidation); explicitly eventual short-TTL caches need no distributed invalidation bus.

**Example:** Cache-aside runs `redis.del(key)` after commit, yet a concurrent reader that loaded `V1` before commit writes `V1` back with a 1-hour TTL. Shortening TTL bounds eventual staleness; version-gated fills or direct primary reads close strict consistency.
