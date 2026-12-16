---
id: backend-engineering.data.design-safe-caches-and-invalidation
title: Scope Cache Keys, Bounds, Value Isolation, and Invalidation to Consistency Contracts
stage: design
severity: warn
tech_stack: [backend]
applies_when: designing an application-level in-memory or Redis cache (cache-aside keys, TTLs, memory eviction, mutable cached objects, post-commit invalidation, or concurrent stale-refill races)
anti_patterns:
  - id: backend-engineering.data.unbounded-or-stale-refill-cache
    name: Cache without complete keys, bounds, value isolation, or an actual consistency protocol
    description: Omitting tenant/scope keys, leaving long-lived maps unbounded, sharing mutable references, or assuming post-commit delete or post-delete key CAS prevents stale refills causes leaks, OOMs, or persistent stale reads.
    severity: warn
---

**Decision:** Match every application cache to its real freshness contract (**eventual**, **read-your-own-writes**, or **strict**), with complete scoped keys, hard memory bounds, value isolation, and write-path invalidation across all writers—never claiming strict consistency without proving the synchronization protocol.
- **Complete keys, memory bounds & rolling-deploy tolerance:** Include every input changing the output (`tenant_id`/`org_id`, caller/role visibility scope, locale/currency, query params). Bound every process-lived `Map`/`dict`/`sync.Map` with an entry or byte cap + eviction (LRU/LFU/FIFO); add TTL/invalidation separately when entries can go stale (content-addressed immutable entries only need memory bounds). Ensure shared caches (Redis) tolerate rolling-deploy format changes via versioned key prefixes, compatible deserialization, or flushing only after old-format writers drain.
- **Post-commit delete—and why bare key CAS still fails after deletion or eviction:** Never delete before DB commit. Delete **after commit** across every writer—**and recognize the 4-step stale-refill race**: (1) Reader reads `V1`; (2) Writer commits `V2`; (3) Writer runs `redis.del(key)`; (4) Reader writes stale `V1` back. **Comparing `cachedVersion < rowVersion` against the cached payload alone does NOT close this race once `redis.del`, eviction, or restart removes the key** (there is no `V2` left in Redis to compare against!). Match the real contract:
  - **Eventual consistency:** Short bounded TTL + post-commit delete (accepting a bounded stale window). Lease tokens or non-evicted version fences close the 4-step stale-refill race, bounding staleness to the commit-to-invalidation window (not full linearizability, since reads between DB commit and cache delete still see `V1`).
  - **Read-your-own-writes:** Caller/session carries the minimum required version; if cache is absent or `< minVersion`, read authoritative storage.
  - **Strict consistency:** Read the authoritative version first (version-keyed immutable cache entries), or **bypass the cache** and read authoritative storage directly (synchronously awaiting `DEL` on commit alone still fails if an older in-flight reader refills `V1` afterward—only an end-to-end proven protocol coordinating read, commit, invalidation, and refill suffices). Single-process caches are also not invalidated by writes on other replicas.
- **Isolate mutable values & transient errors:** JS/Python in-memory caches share object refs and Go caches share pointers/slices/maps—deep-freeze, copy, or store immutable/serialized values. Never long-TTL negative-cache `5xx`, timeouts, or permission errors as "not found".

**Limits:** Match each exception to its dimension—request-scoped memoization (such as React `cache()`) and fixed startup tables need no LRU; bounded content-addressed immutable LRU caches need no TTL; primitives, deep-frozen objects, and pure Go value structs (no nested pointers/slices/maps) need no defensive copies (mutable/expiring values still need freshness rules); explicitly eventual short-TTL caches need no distributed invalidation bus.

**Example:** After `redis.del(key)` on `V2` commit, a version check against the missing key lets a delayed `V1` reader recreate the cache with stale `V1` for an hour. Validating a caller-carried `minVersion` on read, using a lease/generation fence against stale refills, or bypassing cache for strict linearizable reads closes the gap.
