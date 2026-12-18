---
id: code-review.navigation.backend
title: Navigate Backend Changes During Review
stage: review
severity: info
tech_stack: [code-review]
applies_when: a review involves backend request handling, persistent state, concurrency, background tasks, messaging, CLI daemons, or external service calls
anti_patterns:
  - id: code-review.navigation.backend-as-checklist
    name: Treat backend mechanisms as defects
    description: Report concurrency, retries, or asynchronous work without establishing the actual contract, existing protections, and observable effect.
    severity: warn
---

**Trace the primary operation, callers, and failure contract first.** Group the diff by behavior, follow unchanged code that controls the outcome, and pick only matching lenses:
- **Premise check on optimization/caching layers:** If the diff adds substantial caching, dedup state machines, or retry/sync layers to optimize or work around an existing step, check first whether that underlying step can be removed directly (`code-review.maintainability.weigh-complexity-and-scope`).
- **Admission, execution, and release:** Trace locks, busy flags, semaphores, queue gates, and SQL row locks across success, early return, error, timeout, cancellation, and shutdown. When locking or admission changes, run `lore query` naming the shared invariant, competing callers, and release/transaction scope.
- **State writes and invariants:** Check the final atomic write predicate (an earlier read before `await` does not guard a later write). When concurrent updates, retries, or recreated records can overwrite newer/terminal state, run `lore query` describing competing writers and write predicates.
- **Retries, delivery, and recovery:** Place a crash or lost response between every pair of steps (DB commit, external call, publish, ack/offset, dedupe mark). When commit/ack ordering or replay changes, run `lore query` describing the crash window and broker/API guarantee.
- **Main work, side products, and task lifetimes:** Check whether each side product must finish before returning, survive crashes, or run best effort; verify task owners, error observers, and shutdown joins before closing shared pools. When optional work sits on a response path, LLM usage spans retries/streams, or shutdown changes, run `lore query` describing the runtime mechanism.

- **Bounds, external calls & caches:** When diffs add queries, loops over growing data, outbound calls/retries, resource handles, or caches, load `code-review.reliability.check-bounds-and-external-calls` and run `lore query` if pool sizing, retry budgets, or invalidation semantics are non-trivial.

**Adjacent checks & query discipline:** Fetch `code-review.reliability.*`, `async.*`, `security.*`, `contracts.*`, or `correctness.*` only on a concrete risk signal. The triggers above are **candidate lenses sharing `start-review`'s `lore query` budget (1–2 normally, or up to 4 on large PRs spanning distinct high-risk domains or mechanisms per `large-or-mixed-pr`)**—prioritize only the highest-impact mechanism deciding this PR (and skip Practice queries if user instructions restrict to repo evidence only). Phrase `lore query` around the mechanism and decision (not "code review"), skip weak hits, read applicable hits in full (`lore get <id>` without `head`/truncation), and verify against actual code.
