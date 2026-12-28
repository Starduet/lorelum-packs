# Backend Engineering

`backend-engineering@0.2.1` (unreleased candidate; latest Registry release `0.2.0`) covers design, implementation, and review decisions across **68** cross-language backend Practices organized into **11 domains** using a **two-tier structure**:

- **55 Universal Core Decisions**: broad, high-reuse engineering and architectural choices spanning topology, domain invariants and concurrent edits, API/HTTP/proxy contracts, storage/capacity/recovery, authorization/delegation/sandboxing, billing, concurrency, distributed workflows and control-plane reconciliation, resilience, SQLite/object/path safety, and backend verification (prose opens with `**Decision:**`).
- **13 Compact Pitfall Micro-Reminders** *(labeled `[Micro]` in this README catalog index; prose opens with `**Reminder:**`—no extra frontmatter tag is added on `alpha.8`)*: ultra-short, high-signal guardrails for narrow, high-impact code traps—designed for zero truncation and graded for future deterministic trigger compatibility (see [Trigger Readiness](references/TRIGGER-READINESS.md)).

## Use

To install `backend-engineering@0.2.0` from the official Registry:

```sh
lore pack install backend-engineering@0.2.0
```

To upgrade an existing installation from `0.1.0`:

```sh
lore pack update backend-engineering
```

Query using the actual operation, mechanism, shared resource, and uncertainty, then read an applicable result in full with `lore get <practice-id>`.

## Practices

### 1. Architecture and Boundaries (`architecture/`, 5)

| Decision | Practice |
| --- | --- |
| Choose service and datastore boundaries by ownership, isolation, and coupling cost | [Choose simplest sufficient topology](practices/architecture/choose-simplest-sufficient-topology.md) |
| Confine third-party SDKs behind adapters when vendor sprawl or portability justifies it | [Isolate external dependencies behind adapters](practices/architecture/isolate-external-dependencies-behind-adapters.md) |
| Separate static startup config, cached UX flags, and authoritative policy checks | [Manage configuration and feature flags](practices/architecture/manage-configuration-and-feature-flags.md) |
| Classify critical vs. degradable dependencies and keep fallbacks truthful | [Design graceful degradation and fallbacks](practices/architecture/design-graceful-degradation-and-fallbacks.md) |
| Choose synchronous vs. asynchronous execution by latency, durability, and caller need | [Choose sync vs. async execution boundaries](practices/architecture/choose-sync-vs-async-execution-boundaries.md) |

### 2. Domain Modeling and Data Lifecycles (`modeling/`, 6)

| Decision | Practice |
| --- | --- |
| Assign a single authoritative write boundary to cross-table and multi-entity invariants | [Define aggregate ownership and invariants](practices/modeling/define-aggregate-ownership-and-invariants.md) |
| Model mutually exclusive lifecycles with explicit state machines instead of tangled flags | [Model explicit state machines and invariants](practices/modeling/model-explicit-state-machines-and-invariants.md) |
| Make concurrent user/config edit conflict semantics (`If-Match`, merge, CRDT, LWW) explicit | [Design concurrent edit and conflict semantics](practices/modeling/design-concurrent-edit-and-conflict-semantics.md) |
| Design soft delete, archival, unique constraints, and engine-safe batched retention purging | [Design soft delete, archival, and retention](practices/modeling/design-soft-delete-archival-and-retention.md) |
| Choose normalized relational columns vs. JSONB/document fields deliberately | [Choose relational vs. semi-structured storage](practices/modeling/choose-relational-vs-semi-structured-storage.md) |
| Write append-only audit trails matching durability to mutations, failed attempts, and regulated reads | [Design audit trails and immutable history](practices/modeling/design-audit-trails-and-immutable-history.md) |

### 3. Ingress, HTTP, and API Contracts (`ingress/`, 7)

| Decision | Practice |
| --- | --- |
| Separate policy-bearing inputs from benign options, verify signed webhooks, and preserve PATCH/null intent | [Parse untrusted inputs and configs](practices/ingress/parse-untrusted-inputs-and-configs.md) |
| Design extensible, additive-first API contracts verified against real consumer decoders | [Design API contracts and versioning](practices/ingress/design-api-contracts-and-versioning.md) |
| Keep paginated list traversal deterministic and distinguish keyset progress from snapshots | [Design stable pagination](practices/ingress/design-stable-pagination.md) |
| Design replay-safe mutating endpoints, scoped idempotency keys, and replay auth/retention | [Design idempotent mutations](practices/ingress/design-idempotent-mutations.md) |
| Preserve error provenance, continuation models, and committed-response boundaries | [Compose middleware and error boundaries](practices/ingress/compose-middleware-and-error-boundaries.md) |
| Translate HTTP/1.1 ↔ HTTP/2 hop-by-hop fields, framing, and post-transform validators safely | [Preserve HTTP protocol and proxy contracts](practices/ingress/preserve-protocol-and-proxy-contracts.md) |
| `[Micro]` Control server-emitted HTTP `Cache-Control`, `Vary`, and `ETag` headers safely | [Control HTTP shared caching and validators](practices/ingress/control-shared-caching-and-validators.md) |

### 4. Data, Capacity, Recovery, Indexing, Caching, and Migrations (`data/`, 12)

| Decision | Practice |
| --- | --- |
| Prove actual connection, transaction, and commit ownership across writes | [Align transactions and write semantics](practices/data/align-transactions-and-write-semantics.md) |
| Bound query transfer and payload sizes where data crosses a boundary | [Bound queries and boundary payloads](practices/data/bound-queries-and-boundary-payloads.md) |
| Budget connection pools, rolling/autoscale surges, and workload isolation end-to-end | [Budget database and downstream capacity](practices/data/budget-database-and-downstream-capacity.md) |
| Design backup/restore boundaries and post-restore reconciliation across external stores | [Design recoverable data and backup boundaries](practices/data/design-recoverable-data-and-backup-boundaries.md) |
| Design composite and partial indexes against selectivity, sort limits, and real plans | [Design indexes for real access paths](practices/data/design-indexes-for-real-access-paths.md) |
| Stream bulk imports, exports, and backfills in bounded, crash-safe resumable chunks | [Process bulk imports, exports, and streams](practices/data/process-bulk-imports-exports-and-streams.md) |
| Align cache invalidation, caller-version reads, and strict fencing to consistency contracts | [Design safe caches and invalidation](practices/data/design-safe-caches-and-invalidation.md) |
| Handle lag, full-snapshot versions, and delete tombstones across replicas and search indexes | [Guard search index and read-replica lag](practices/data/guard-search-index-and-read-replica-lag.md) |
| Sequence schema and persisted-format changes across rolling and local upgrades | [Sequence rolling format and schema changes](practices/data/sequence-rolling-format-and-schema-changes.md) |
| `[Micro]` Keep dynamic SQL/NoSQL filters, sorting, `LIKE`, and regexes safe | [Build safe dynamic queries and filters](practices/data/build-safe-dynamic-queries-and-filters.md) |
| `[Micro]` Close database rows, cursors, and checked-out pool connections deterministically | [Avoid connection and cursor leaks](practices/data/avoid-connection-and-cursor-leaks.md) |
| `[Micro]` Enforce engine-specific DB timeouts/locks and respect transaction-pooler limits | [Enforce DB timeouts and pooler limits](practices/data/enforce-db-timeouts-and-pooler-limits.md) |

### 5. Security, Identity, Isolation, and Sandboxing (`security/`, 10)

| Decision | Practice |
| --- | --- |
| Enforce target-resource authorization and entitlements across every backend entry point | [Enforce access across every entry point](practices/security/enforce-access-across-every-entry-point.md) |
| Separate actor, subject, and service identity across delegation and impersonation hops | [Propagate trusted identity and delegated authority](practices/security/propagate-trusted-identity-and-delegated-authority.md) |
| Handle verifier hashes vs. recoverable upstream secrets, key lifetimes, JWTs, and revocation | [Handle secrets, tokens, and cryptography](practices/security/handle-secrets-tokens-and-cryptography.md) |
| Match session rotation, cookie scope, CSRF boundaries, and refresh-token replay to threat models | [Design session and auth lifecycles](practices/security/design-session-and-auth-lifecycles.md) |
| Enforce outbound SSRF destination and redirect policy at the real egress/dial boundary | [Guard outbound requests and redirects](practices/security/guard-outbound-requests-and-redirects.md) |
| Isolate untrusted code, plugins, and native media/document converters outside host privileges | [Isolate untrusted workloads and execution authority](practices/security/isolate-untrusted-workloads-and-execution-authority.md) |
| Minimize, isolate, encrypt, and erase sensitive PII across all sinks | [Handle PII retention and encryption boundaries](practices/security/handle-pii-retention-and-encryption-boundaries.md) |
| `[Micro]` Prevent pooled DB session variables (`SET`/`SET ROLE`) from crossing tenant boundaries | [Isolate multi-tenant shared resources](practices/security/isolate-multi-tenant-shared-resources.md) |
| `[Micro]` Configure CORS origin allowlists, credentials, `Vary`, and preflights safely | [Configure CORS and cross-origin credentials](practices/security/configure-cors-and-cross-origin-credentials.md) |
| `[Micro]` Avoid unsafe deserializers, prototype pollution, and server-side template injection | [Prevent unsafe deserialization and template injection](practices/security/prevent-unsafe-deserialization-and-template-injection.md) |

### 6. Billing, Precision, Metering, and Auditable Balances (`billing/`, 3)

| Decision | Practice |
| --- | --- |
| Preserve precision, rounding context, units, and bounds for money, quotas, and 64-bit IDs | [Preserve numeric and monetary precision](practices/billing/preserve-numeric-and-monetary-precision.md) |
| Account for every metered provider attempt, effective price version, and idempotent settlement | [Account for metered attempts and usage](practices/billing/account-for-metered-attempts-and-usage.md) |
| Separate auditable balance/ledger integrity from overdraft enforcement, locks, and holds | [Design auditable balances and ledgers](practices/billing/design-auditable-balances-and-ledgers.md) |

### 7. Concurrency, Async Runtimes, Threads, Processes, and State (`concurrency/`, 6)

| Decision | Practice |
| --- | --- |
| Give every background task a lifetime owner, cancellation path, and clean shutdown | [Own task lifetimes](practices/concurrency/own-task-lifetimes.md) |
| Justify locks, gates, leases, and SQL row locks against real invariants and release paths | [Justify locks and gates](practices/concurrency/justify-locks-and-gates.md) |
| Guard state transitions and concurrent writes with engine-accurate isolation and predicates | [Guard current-generation writes](practices/concurrency/guard-current-generation-writes.md) |
| `[Micro]` Keep blocking I/O, heavy CPU work, and sync locks held across `.await` off async threads | [Avoid blocking async event loops and thread pools](practices/concurrency/avoid-blocking-async-event-loops-and-thread-pools.md) |
| `[Micro]` Prevent shared mutable memory races and cross-request state bleed | [Isolate shared memory and request state](practices/concurrency/isolate-shared-memory-and-request-state.md) |
| `[Micro]` Invoke subprocesses safely with bounded stdio, timeouts, and process-tree cleanup | [Bound subprocess execution and IO](practices/concurrency/bound-subprocess-execution-and-io.md) |

### 8. Distributed Delivery, Sync, Control Planes, Events, Realtime, and Scheduling (`distributed/`, 9)

| Decision | Practice |
| --- | --- |
| Keep retries, crashes, outbox intent, broker offsets, and poison messages aligned with effects | [Align effects and acknowledgements](practices/distributed/align-effects-and-acknowledgements.md) |
| Isolate optional side-effect failures and latency from the primary committed result | [Isolate optional work](practices/distributed/isolate-optional-work.md) |
| Sync provider-owned subscriptions, licenses, and external states safely against stale fetches | [Sync external provider state and entitlements](practices/distributed/sync-external-provider-state-and-entitlements.md) |
| Drive control planes via level-triggered desired-vs-observed reconciliation and finalizers | [Reconcile desired versus observed state](practices/distributed/reconcile-desired-versus-observed-state.md) |
| Handle clocks, IANA timezone/DST windows, and crash-recoverable scheduled jobs safely | [Handle clocks, timezones, and scheduling](practices/distributed/handle-clocks-timezones-and-scheduling.md) |
| Bound slow consumers, lifecycle cleanup, and watermark-aligned resync on long-lived streams | [Manage WebSockets, SSE, and subscriptions](practices/distributed/manage-websockets-sse-and-subscriptions.md) |
| Persist step state and contract-verified compensations or roll-forward for multi-step workflows | [Coordinate workflows and compensating actions](practices/distributed/coordinate-workflows-and-compensating-actions.md) |
| Match event ordering/dedupe to snapshot vs. delta vs. fact semantics and evolve schemas additively | [Design event schemas and consumer evolution](practices/distributed/design-event-schemas-and-consumer-evolution.md) |
| Design signed, self-protecting outbound customer webhooks | [Design outbound webhooks and event subscriptions](practices/distributed/design-outbound-webhooks-and-event-subscriptions.md) |

### 9. Resilience, Overload, Telemetry, and Operations (`resilience/`, 5)

| Decision | Practice |
| --- | --- |
| Bound outbound deadlines, safe replayable retries, fan-out, and body cleanup | [Bound outbound calls and retries](practices/resilience/bound-outbound-calls-and-retries.md) |
| Protect service ingress with pre-allocation size caps, rate limits, and request-owned shedding | [Protect ingress with limits and backpressure](practices/resilience/protect-ingress-with-limits-and-backpressure.md) |
| Separate retry budgets, process-local single-flight, TTL jitter, and stale-while-revalidate | [Prevent retry storms and cache stampedes](practices/resilience/prevent-retry-storms-and-cache-stampedes.md) |
| `[Micro]` Prevent high-cardinality metric explosion and broken async trace/deadline context | [Instrument logs, metrics, and traces](practices/resilience/instrument-logs-metrics-and-traces.md) |
| `[Micro]` Match health probes, startup ordering, and concurrent K8s draining to orchestrators | [Design health probes and startup readiness](practices/resilience/design-health-probes-and-startup-readiness.md) |

### 10. Object Storage, Local Filesystems, and Embedded Databases (`storage/`, 4)

| Decision | Practice |
| --- | --- |
| Use direct object-storage flows with immutable verified object identity before publishing | [Design object storage and large file flows](practices/storage/design-object-storage-and-large-file-flows.md) |
| Contain untrusted paths and archives with platform-appropriate TOCTOU-safe confinement | [Contain untrusted paths and archives](practices/storage/contain-untrusted-paths-and-archives.md) |
| Configure SQLite WAL, `busy_timeout`, `BEGIN IMMEDIATE`, writer pools, and online backups | [Design SQLite and local database concurrency](practices/storage/design-sqlite-and-local-database-concurrency.md) |
| `[Micro]` Write persistent local files atomically without overclaiming durability or locking | [Write files atomically and durably](practices/storage/write-files-atomically-and-durably.md) |

### 11. Backend Testing and Verifiability (`testing/`, 1)

| Decision | Practice |
| --- | --- |
| Verify real DB/HTTP boundaries, parallel-safe state, observable sync, and targeted races/failures | [Verify backend boundaries, races, and failures](practices/testing/verify-backend-boundaries-races-and-failures.md) |

See [Sources and synthesis](references/SOURCES.md) and [Trigger Readiness](references/TRIGGER-READINESS.md) for provenance and future deterministic trigger mapping.

## Release history

- `0.2.1` (unreleased candidate): clarifies throughput chunking vs. per-item/per-aggregate fault-isolation transaction boundaries and post-commit shared-cache publication in `data.process-bulk-imports-exports-and-streams` and `data.align-transactions-and-write-semantics`, and adds legacy schema/queue-constrained fallback limits in `architecture.choose-sync-vs-async-execution-boundaries` (issue #73).
- `0.2.0`: published Registry release (`backend-engineering-v0.2.0`).
