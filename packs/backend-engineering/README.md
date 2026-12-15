# Backend Engineering

`backend-engineering@0.2.0` (unreleased candidate; `0.1.0` remains the latest official Registry release) covers design, implementation, and review decisions across thirty cross-language backend Practices. Use the repository's contracts and actual callers to decide which guidance applies.

## Use

To install the latest published Registry release (`0.1.0`):

```sh
lore pack install backend-engineering@0.1.0
```

For local testing of this unreleased `0.2.0` candidate, install it into an isolated Lorelum Store:

```sh
lore pack install --path ./packs/backend-engineering --store-root <isolated-store>
```

Query using the actual operation, mechanism, shared resource, and uncertainty, then read an applicable result with `lore get <practice-id>`.

## Practices

### Ingress, HTTP, and API Contracts

| Decision | Practice |
| --- | --- |
| Parse untrusted payloads, configs, PATCH intent, and signed webhooks safely | [Parse untrusted inputs and configs](practices/boundaries/parse-untrusted-inputs-and-configs.md) |
| Control HTTP shared caching, Vary headers, and strong/weak validators | [Control HTTP shared caching and validators](practices/http/control-shared-caching-and-validators.md) |
| Preserve HTTP framing, encoding, and proxy forwarding contracts across hops | [Preserve HTTP protocol and proxy contracts](practices/http/preserve-protocol-and-proxy-contracts.md) |
| Preserve error provenance and committed-response boundaries in pipelines | [Compose middleware and error boundaries](practices/pipeline/compose-middleware-and-error-boundaries.md) |
| Keep paginated list traversal deterministic across concurrent changes | [Design stable pagination](practices/api/design-stable-pagination.md) |
| Design replay-safe mutating endpoints and client idempotency contracts | [Design idempotent mutations](practices/api/design-idempotent-mutations.md) |

### Data, Storage, Caching, and Upgrades

| Decision | Practice |
| --- | --- |
| Bound query transfer and payload sizes where data crosses a boundary | [Bound queries and boundary payloads](practices/data/bound-queries-and-boundary-payloads.md) |
| Propagate transaction executors and scope atomic commits cleanly | [Align transactions and write semantics](practices/data/align-transactions-and-write-semantics.md) |
| Keep dynamic SQL/NoSQL filters, sorting, LIKE search, and regexes safe | [Build safe dynamic queries and filters](practices/data/build-safe-dynamic-queries-and-filters.md) |
| Preserve precision, units, and bounds for money, quotas, and 64-bit IDs | [Preserve numeric and monetary precision](practices/data/preserve-numeric-and-monetary-precision.md) |
| Scope cache keys, bounds, value isolation, and invalidation to consistency contracts | [Design safe caches and invalidation](practices/caching/design-safe-caches-and-invalidation.md) |
| Sequence schema and persisted-format changes across rolling and local upgrades | [Sequence rolling format and schema changes](practices/migrations/sequence-rolling-format-and-schema-changes.md) |

### Security and Trust Boundaries

| Decision | Practice |
| --- | --- |
| Enforce target-resource authorization across every backend entry point | [Enforce access across every entry point](practices/security/enforce-access-across-every-entry-point.md) |
| Validate user-supplied outbound URLs and redirects against SSRF | [Guard outbound requests and redirects](practices/security/guard-outbound-requests-and-redirects.md) |
| Handle credentials, signed tokens, and revocation safely | [Handle secrets, tokens, and cryptography](practices/security/handle-secrets-tokens-and-cryptography.md) |

### Concurrency, Async, State, and Delivery

| Decision | Practice |
| --- | --- |
| Identify the owner of a task and how it stops, reports errors, and joins | [Own task lifetimes](practices/async/own-task-lifetimes.md) |
| Establish what a lock, gate, lease, or row lock protects and when it releases | [Justify locks and gates](practices/concurrency/justify-locks-and-gates.md) |
| Guard state transitions and concurrent writes with atomic predicates | [Guard current-generation writes](practices/state/guard-current-generation-writes.md) |
| Keep retries, crashes, and poison messages aligned with durable effects | [Align effects and acknowledgements](practices/delivery/align-effects-and-acknowledgements.md) |
| Keep optional side-effect failures and delays from controlling the primary result | [Isolate optional work](practices/side-effects/isolate-optional-work.md) |

### Resilience, Realtime, Operations, OS Runtime, and Time

| Decision | Practice |
| --- | --- |
| Bound outbound client deadlines, safe retries, and response/connection cleanup | [Bound outbound calls and retries](practices/resilience/bound-outbound-calls-and-retries.md) |
| Protect service ingress with pre-allocation size caps, rate limits, and backpressure | [Protect ingress with limits and backpressure](practices/resilience/protect-ingress-with-limits-and-backpressure.md) |
| Bound slow consumers, lifecycle cleanup, and sync state on WebSockets and SSE | [Manage WebSockets, SSE, and subscriptions](practices/realtime/manage-websockets-sse-and-subscriptions.md) |
| Prevent high-cardinality metric explosion and broken async trace context | [Instrument logs, metrics, and traces](practices/observability/instrument-logs-metrics-and-traces.md) |
| Match health probes, graceful shutdown, and pool budgets to orchestrator behavior | [Design health probes and startup readiness](practices/ops/design-health-probes-and-startup-readiness.md) |
| Write persistent local files atomically without assuming durability or locking | [Write files atomically and durably](practices/runtime/write-files-atomically-and-durably.md) |
| Contain untrusted filesystem paths and archives against traversal and TOCTOU | [Contain untrusted paths and archives](practices/runtime/contain-untrusted-paths-and-archives.md) |
| Invoke subprocesses safely with bounded stdio, timeouts, and cleanup | [Bound subprocess execution and IO](practices/runtime/bound-subprocess-execution-and-io.md) |
| Separate clocks, guard job re-entry, and coordinate recurring schedules | [Handle clocks, timezones, and scheduling](practices/time/handle-clocks-timezones-and-scheduling.md) |
| Account for each LLM provider attempt, stream usage, and idempotent settlement | [Account for each attempt](practices/llm/account-for-each-attempt.md) |

See [Sources and synthesis](references/SOURCES.md) for the applicable versions and limits of product-specific guidance.
