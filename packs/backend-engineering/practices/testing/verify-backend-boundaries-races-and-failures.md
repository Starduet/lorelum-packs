---
id: backend-engineering.testing.verify-backend-boundaries-races-and-failures
title: Verify Real Backend Boundaries, Isolated State, Races, and Failure Paths
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: writing or reviewing backend integration or unit tests for SQL queries, migrations, transactions, auth middleware, concurrency, retries, timeouts, or flaky parallel test suites
anti_patterns:
  - id: backend-engineering.testing.mock-internals-or-flaky-happy-path-tests
    name: Mock SQL internals, share mutable test state, sleep for async completion, or test only happy paths
    description: Mocking DB calls hides SQL, constraint, RLS, and rollback bugs, shared schemas/ports and fixed sleep() calls create flaky suites, and happy-path-only tests miss races, timeouts, and duplicate-delivery regressions.
    severity: warn
---

**Decision:** Test storage, auth, and wire contracts against **real ephemeral engines** where repo infrastructure supports it (stubbing only external networks and non-deterministic clocks/IDs), isolate every test's state for parallel runs, synchronize async checks on observable signals instead of fixed `sleep()`, and verify real failure and concurrency edges proportional to change risk.
- **Test real DB & HTTP/RPC boundaries instead of mocking internals:** Mocking `db.query` or ORM methods verifies call counts, not SQL syntax, `NULL` behavior, constraints, Postgres RLS, affected-row semantics, or transaction executor propagation. Exercise queries/migrations against a real ephemeral DB and routes through real middleware/serialization; replace third-party HTTP vendors with adapter fakes or local test servers, and inject clocks/IDs for determinism.
- **Keep test state parallel-safe & ditch fixed `sleep()`:** Bind ephemeral port `0`, allocate per-test temp dirs, and isolate DB state via per-test transaction rollback (single-tx paths) or unique tenant/schema per test—note table **truncation** is safe only with an exclusive schema/DB or serial execution, never across concurrent tests sharing tables. Replace `sleep(200ms)` with explicit completion latches/channels, deterministic triggers, or bounded condition polling.
- **Verify concurrency & failure contracts on critical paths:** Alongside happy paths, add focused tests for **replayed/duplicate requests** (idempotency), **two concurrent conflicting writers** (barrier-synchronized 2–5 tasks), **mid-operation timeouts/`5xx`** (rollback, cleanup, optional-work isolation), and **cross-tenant access denial** (`403`/`404`).

**Limits:** Pure domain logic (formulas, parsers, state transition tables) belongs in fast pure unit tests without DB setup. In code review, match the repo's existing test harness—do not block a narrow fix demanding a brand-new Testcontainers CI stack (file as follow-up) or heavy load/chaos suites in ordinary PRs.

**Example:** A repo test mocks `pool.query` to return `{ rowCount: 1 }`, while two parallel integration tests truncate the same table and call `sleep(200ms)`—CI flakes randomly while missing a broken rollback and a concurrent double-spend. Ephemeral-DB tests with per-test schemas, observable latches, and a 2-way barrier race test catch both deterministically.
