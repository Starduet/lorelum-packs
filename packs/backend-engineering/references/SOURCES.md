# Sources and synthesis

The Practices are independently written synthesis under the Pack's CC-BY-4.0 license. No upstream code, examples, or prose were copied. Moving product documentation was consulted on 2026-11-18 for the `0.1.0` Practices and on 2026-12-13–14 for the `0.2.0` Practices; a versioned reference documents that version, not a project's installed version or configuration.

## `backend-engineering.async.own-task-lifetimes`

- [Python 3.14 `asyncio` tasks](https://docs.python.org/3.14/library/asyncio-task.html): weak references for detached tasks, `TaskGroup` waits at exit and cancels siblings on non-cancellation failure (`TaskGroup` introduced in 3.11), and `shield` separates caller cancellation from inner cancellation.
- [Go 1.25.0 `context` source](https://github.com/golang/go/blob/go1.25.0/src/context/context.go) and [Go Pipelines and cancellation](https://go.dev/blog/pipelines): `CancelFunc` signals `Done` without waiting; channel sends must observe `ctx.Done()` to avoid hanging on early consumer exit.
- [ECMAScript 2025 promise rejection tracking](https://tc39.es/ecma262/2025/multipage/executable-code-and-execution-contexts.html#sec-host-promise-rejection-tracker) and [Node.js 24.x `process` documentation](https://nodejs.org/docs/latest-v24.x/api/process.html#event-unhandledrejection): discarding a promise result does not observe rejection.
- [Tokio task cancellation](https://docs.rs/tokio/latest/tokio/task/index.html) and [`JoinSet`](https://docs.rs/tokio/latest/tokio/task/struct.JoinSet.html): dropping an unspawned future stops polling at its current `.await` suspension point; `tokio::spawn` detaches tasks and `JoinHandle::abort()` cancels when the task next yields (`spawn_blocking` cannot be aborted once started); `JoinError` reports cancellation/panic separately from an inner `Result::Err`; `TaskTracker::wait()` joins exit without surfacing errors/panics.

## `backend-engineering.concurrency.justify-locks-and-gates`

- [PostgreSQL 18 explicit locking](https://www.postgresql.org/docs/18/explicit-locking.html#LOCKING-ROWS), [transaction isolation](https://www.postgresql.org/docs/18/transaction-iso.html), and [MySQL 8.4 InnoDB transaction isolation](https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html): PostgreSQL has no gap locks (finding no row does not block concurrent inserts under `READ COMMITTED` or `REPEATABLE READ`; `SERIALIZABLE` uses predicate conflict detection with full-transaction retry); InnoDB lock ranges depend on index paths and isolation level.
- [Redis distributed locks](https://redis.io/docs/latest/develop/clients/patterns/distributed-locks/) and [Redis `DELEX` (8.4.0+)](https://redis.io/docs/latest/commands/delex/): lease release requires atomic compare-and-delete (Lua script or `DELEX key IFEQ token`); fencing on the protected resource is a separate guarantee from lease release ownership.

## `backend-engineering.delivery.align-effects-and-acknowledgements`

- [AWS transactional outbox guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html): atomically record business state and outbox event; relay delivery can repeat.
- [Apache Kafka 4.1 `KafkaConsumer`](https://kafka.apache.org/41/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html): consumed position differs from committed offset; per-partition contiguous commit frontiers and rebalance handling matter for async processing.
- [Amazon SQS visibility timeout](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html): un-deleted messages exceeding visibility can reappear and be received again; Standard queues can duplicate within visibility.

## `backend-engineering.llm.account-for-each-attempt`

- [OpenAI Python SDK `ChatCompletionStreamOptionsParam`](https://github.com/openai/openai-python/blob/main/src/openai/types/chat/chat_completion_stream_options_param.py): `stream_options.include_usage` requests a trailing chunk before `[DONE]` that may not arrive on interruption.
- [Anthropic Messages streaming](https://platform.claude.com/docs/en/build-with-claude/streaming#event-types): `message_start.message.usage` supplies initial input/prompt-cache counts while `message_delta.usage` supplies cumulative totals; merge rather than overwriting `message_start` or summing deltas.

## `backend-engineering.side-effects.isolate-optional-work`

- [ECMAScript 2025 `Promise.all`](https://tc39.es/ecma262/2025/multipage/control-abstraction-objects.html#sec-promise.all), [Go `errgroup.WithContext`](https://github.com/golang/sync/blob/master/errgroup/errgroup.go) (cancels derived context on first error and on `Wait()` return), and [Python 3.14 `asyncio.TaskGroup`](https://docs.python.org/3.14/library/asyncio-task.html#task-groups) (cancels siblings on non-`CancelledError` failures).

## `backend-engineering.state.guard-current-generation-writes`

- [PostgreSQL 18 `UPDATE`](https://www.postgresql.org/docs/18/sql-update.html), [PostgreSQL 18 Transaction Isolation](https://www.postgresql.org/docs/18/transaction-iso.html) (Snapshot Isolation / write skew under `REPEATABLE READ`), [MySQL 8.4 InnoDB Transaction Isolation](https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html), and [MySQL `mysql_affected_rows`](https://dev.mysql.com/doc/c-api/8.4/en/mysql-affected-rows.html) (changed vs `CLIENT_FOUND_ROWS` matched-row semantics).

## `backend-engineering.boundaries.parse-untrusted-inputs-and-configs`

- [Stripe Webhook signatures](https://docs.stripe.com/webhooks/signature) (`timestamp + "." + rawBody`), [Twilio Request Validation](https://www.twilio.com/docs/usage/security) (URL + sorted parameters), [RFC 7396 JSON Merge Patch](https://www.rfc-editor.org/rfc/rfc7396), [RFC 6902 JSON Patch](https://www.rfc-editor.org/rfc/rfc6902), and [YAML 1.2.2 Specification](https://yaml.org/spec/1.2.2/) (Core Schema removing YAML 1.1 `on`/`off`/`no` coercion).

## `backend-engineering.http.control-shared-caching-and-validators`

- [RFC 9110 §8.8.3.3](https://www.rfc-editor.org/rfc/rfc9110#section-8.8.3.3) (strong vs. weak `ETag` across content-codings) and [RFC 9111 §3.5 & §5.2.2](https://www.rfc-editor.org/rfc/rfc9111#section-3.5) (shared-cache restrictions for `Authorization` requests, `Cache-Control: no-store`/`private`, and `Vary`).

## `backend-engineering.http.preserve-protocol-and-proxy-contracts`

- [RFC 9110 §7.6.1 & §8.6](https://www.rfc-editor.org/rfc/rfc9110#section-8.6) (`Connection` hop-by-hop removal; `Content-Length` rules for `HEAD`/`304`/`1xx`/`204`/`CONNECT`), [RFC 9112 §6.3](https://www.rfc-editor.org/rfc/rfc9112#section-6.3) (HTTP/1.1 `Transfer-Encoding` + `Content-Length` framing), [RFC 9113 §8.2.2](https://www.rfc-editor.org/rfc/rfc9113#section-8.2.2) (HTTP/2 connection-specific headers and request-only `TE: trailers`), [Go 1.25.0 `net/http/transport.go`](https://github.com/golang/go/blob/go1.25.0/src/net/http/transport.go), and [HTTPX Streaming](https://www.python-httpx.org/quickstart/#streaming-responses) (`iter_bytes` vs `iter_raw`).

## `backend-engineering.pipeline.compose-middleware-and-error-boundaries`

- Error provenance separation, structured boundary translation, committed-response/streaming guards, and single-continuation middleware consistency are independent design synthesis; check the deployed framework's lifecycle contract.

## `backend-engineering.api.design-stable-pagination` & `backend-engineering.api.design-idempotent-mutations`

- [IETF `Idempotency-Key` HTTP Header Field draft](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/) (draft status; exact status codes and replay storage follow the API contract). Deterministic `ORDER BY` tie-breakers, cursor predicate compatibility, and local-vs-external idempotency crash recovery are independent synthesis.

## `backend-engineering.data.*` & `backend-engineering.caching.*`

- `bound-queries-and-boundary-payloads`: query pushdown, parent-paginate-then-hydrate (avoiding one-to-many JOIN pagination truncation), and bounded IPC/API payloads (independent synthesis).
- `align-transactions-and-write-semantics`: transaction executor propagation (`tx` vs root pool/`*sql.DB`), remote I/O outside open transactions, and batch rollback boundaries (independent synthesis).
- `build-safe-dynamic-queries-and-filters`: [OWASP SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), [OWASP ReDoS](https://owasp.org/www-community/attacks/Regular_expression_Denial_of_Service_-_ReDoS), and [Rust `regex` crate](https://docs.rs/regex/latest/regex/) (linear search complexity still depends on pattern size and compilation).
- `preserve-numeric-and-monetary-precision`: [ECMAScript 2025 `Number.MAX_SAFE_INTEGER`](https://tc39.es/ecma262/2025/multipage/numbers-and-dates.html#sec-number.max_safe_integer); end-to-end decimal/integer minor-unit arithmetic and driver-to-JSON conversion checks (independent synthesis).
- `design-safe-caches-and-invalidation`: concurrent stale-refill race on post-commit delete, bounded in-memory eviction, Go value-vs-reference sharing semantics, and freshness contract alignment (independent synthesis).

## `backend-engineering.migrations.sequence-rolling-format-and-schema-changes`

- [PostgreSQL 18 `CREATE INDEX CONCURRENTLY`](https://www.postgresql.org/docs/18/sql-createindex.html) (including `INVALID` index recovery on failure) and [`ALTER TABLE ... NOT VALID` / `VALIDATE CONSTRAINT`](https://www.postgresql.org/docs/18/sql-altertable.html). Dual-read cutover, conditional backfills, and local SQLite/state upgrades are independent synthesis.

## `backend-engineering.security.*`

- `enforce-access-across-every-entry-point`: [PostgreSQL 18 Row Security Policies](https://www.postgresql.org/docs/18/ddl-rowsecurity.html) (`BYPASSRLS` and `FORCE ROW LEVEL SECURITY` caveats); non-bypassable multi-entry enforcement (independent synthesis).
- `guard-outbound-requests-and-redirects`: [OWASP SSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) and [RFC 6890 Special-Purpose IP Address Registries](https://www.rfc-editor.org/rfc/rfc6890.html).
- `handle-secrets-tokens-and-cryptography`: [RFC 6749 §1.5](https://www.rfc-editor.org/rfc/rfc6749#section-1.5) (OAuth refresh tokens re-presented by clients), [OWASP Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) (Argon2id/scrypt, legacy bcrypt 72-byte limit, compliance exceptions), [RFC 7519 §4.1](https://www.rfc-editor.org/rfc/rfc7519#section-4.1) (profile-required vs. optional registered claims), and [RFC 8725 §3.12](https://www.rfc-editor.org/rfc/rfc8725#section-3.12) (algorithm allowlisting and token-purpose isolation).

## `backend-engineering.resilience.*`, `realtime.*`, `observability.*`, `ops.*`

- `bound-outbound-calls-and-retries`: [Go 1.25.0 `net/http/client.go`](https://github.com/golang/go/blob/go1.25.0/src/net/http/client.go), [HTTPX Timeouts](https://www.python-httpx.org/advanced/timeouts/), [Python `requests` timeouts](https://requests.readthedocs.io/en/stable/user/quickstart/#timeouts), and [Undici `Dispatcher`](https://github.com/nodejs/undici/blob/main/docs/docs/api/Dispatcher.md).
- `protect-ingress-with-limits-and-backpressure`: pre-allocation size/decompression caps, instance vs global rate-limit scope, and stale-queue shedding (independent synthesis).
- `manage-websockets-sse-and-subscriptions`: [RFC 6455](https://www.rfc-editor.org/rfc/rfc6455) and [WHATWG Server-Sent Events](https://html.spec.whatwg.org/multipage/server-sent-events.html); slow-consumer isolation and snapshot-then-subscribe buffering (independent synthesis).
- `instrument-logs-metrics-and-traces`: [Prometheus label guidance](https://prometheus.io/docs/practices/naming/#labels), [W3C Trace Context](https://www.w3.org/TR/trace-context/), and [Go `context.WithoutCancel`](https://github.com/golang/go/blob/go1.25.0/src/context/context.go) (strips both cancellation and deadline).
- `design-health-probes-and-startup-readiness`: [Kubernetes Probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/) and [Container Lifecycle Hooks (`preStop` before `SIGTERM`)](https://kubernetes.io/docs/concepts/containers/container-lifecycle-hooks/).

## `backend-engineering.runtime.*` & `backend-engineering.time.*`

- `write-files-atomically-and-durably`: [Python 3.14 `os.replace`](https://docs.python.org/3.14/library/os.html#os.replace); POSIX temp-file + parent-dir `fsync` vs Windows replace/sharing caveats (independent synthesis).
- `contain-untrusted-paths-and-archives`: [Go Traversal-Resistant File APIs (`os.Root`)](https://go.dev/blog/osroot); canonicalization vs TOCTOU root-confined open APIs and archive extraction checks.
- `bound-subprocess-execution-and-io`: [Python 3.14 `subprocess`](https://docs.python.org/3.14/library/subprocess.html) (`Popen.wait()` pipe deadlock and `TimeoutExpired` requiring explicit `kill()` + `communicate()`), [Node.js 24.x `child_process`](https://nodejs.org/docs/latest-v24.x/api/child_process.html), and [Go 1.25.0 `os/exec`](https://pkg.go.dev/os/exec@go1.25.0) (with Windows `.bat`/`.cmd` caveat).
- `handle-clocks-timezones-and-scheduling`: [Go `time` Monotonic Clocks](https://pkg.go.dev/time@go1.25.0#hdr-Monotonic_Clocks), [Go `time/tick.go`](https://github.com/golang/go/blob/go1.25.0/src/time/tick.go) (serial ticker drops/adjusts ticks rather than overlapping), [Python 3.14 `time.monotonic`](https://docs.python.org/3.14/library/time.html#time.monotonic), and [Rust `std::time::Instant`](https://doc.rust-lang.org/std/time/struct.Instant.html).
