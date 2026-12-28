---
id: code-review.navigation.start-review
title: Start a Pull Request or Diff Review
stage: review
severity: info
tech_stack: [code-review]
applies_when: beginning a review of existing code changes, whether broad, focused, or a re-review
anti_patterns:
  - id: code-review.navigation.block-without-impact
    name: Block on a mechanism without establishing its impact
    description: Request changes because a mechanism can fail in principle without showing how it affects a supported use or violates an agreed contract.
    severity: warn
  - id: code-review.navigation.downgrade-proven-regression
    name: Downgrade a proven non-crashing regression
    description: Label a statically proven contract break, silent wrong result, overwritten diagnostic, or missing access check as non-blocking merely because it does not crash or could not be run locally.
    severity: warn
---

**Start with `diff --stat`, behavior, premise, and real callers.** Check the changed-file list and PR goal first. Group the diff by changed behavior (not file order) and trace real callers, config, and tests before judging. If the diff spans multiple independent subsystems or risk domains, risks context compaction, or mixes unrelated edits or heavy mechanical noise, fetch `code-review.navigation.large-or-mixed-pr` before deep reading. When a PR adds substantial caching, state machinery, retries, or new layers to optimize or work around an existing step, check first whether that underlying step can be removed directly instead of only tuning the workaround. On re-review, verify each fix against every affected path.

**Classify by supported action (read-only evidence bar):** Static code + contract proof is enough to block without running tests; list unverified runtime assumptions as open questions—never block on speculation.
- **Fix in this PR (blocking):** Breaks an agreed outcome, security/tenant boundary, data integrity, compatibility, or contract on a reachable path—including non-crashing silent breaks (wrong result, lost/overwritten diagnostic, dropped input, partial state, dropped regression coverage, or heavy machinery masking a repo-verified removable step).
- **Non-blocking suggestion / conditional risk note:** Concrete in-scope improvement when current code meets its contract, or a concise compatibility/scale note when the diff touches a known friction boundary (e.g., additive payload fields with unseen external consumers) that repo evidence cannot prove.
- **Separate follow-up:** Substantiated pre-existing or out-of-scope defect (including untouched optional-auth/local-dev defaults). Never hold a focused fix hostage to legacy debt unless this PR worsens or relies on it.
- **Do not report:** Unverified suspicions, pure style preferences, artificial limits outside supported workloads, or filler nits on a clean PR.

**Plain-language feedback:** Lead with what breaks and for whom, exact location, trigger path, and smallest fix. Deduplicate root causes, stay peer-to-peer, and note verification limits separately.

**Select 1–3 follow-up `code-review` Practices sparingly (never sweep every category; loading `large-or-mixed-pr` does not squeeze out the 0–2 targeted checks on a single-domain mixed/large PR, and large PRs spanning distinct high-risk domains or mechanisms may load up to 5 follow-up Practices including `large-or-mixed-pr`).** Run each `lore get <id>` as its own standalone command (in parallel when supported; **never** chain multiple `lore get` calls with `;`, mix them with file dumps/diffs, or pipe/truncate output):
- *Domain nav (at most 1; skip for narrow diffs; both allowed when a large PR substantially changes both backend and UI):* `code-review.navigation.backend` (handlers, persistence, concurrency, jobs, messaging, external calls) | `code-review.navigation.ui` (UI state, interactions, async data, rendering).
- *Scale/scope nav (only on large cross-module, compaction-risk, or mixed/noisy PRs):* `code-review.navigation.large-or-mixed-pr`.
- *Targeted checks (0–2 on concrete signals; up to 3 on a single-domain large PR within the 5-Practice follow-up cap):*
  - `code-review.maintainability.weigh-complexity-and-scope` — new caching/state machinery/layers optimizing or working around an existing step, redundant safeguards, duplicated state, or narrow fixes in messy legacy code.
  - `code-review.correctness.check-control-flow-and-fallbacks` — branches/fallbacks/exits, falsy defaults, empty-collection checks, or numeric/time boundaries risking wrong results, overwritten outcomes, swallowed errors, or partial state.
  - `code-review.testing.check-test-changes` — changed, removed, skipped, or mocked tests risking false-green CI.
  - `code-review.contracts.check-compatibility-and-migrations` — changed public APIs, payloads/enums (including additive fields or serialization tweaks), wire formats, CLI/config defaults, or schemas.
  - `code-review.reliability.check-bounds-and-external-calls` — queries, loops/buffers, outbound HTTP/RPC/subprocess calls, retries, resource handles, or caches.
  - `code-review.security.check-auth-and-tenant-boundaries` — new/exposed protected paths, changed auth/permissions, or tenant scoping.
  - `code-review.async.choose-when-work-finishes` — work newly awaited, detached, or moved across a commit/response boundary.
  - `code-review.logging.check-log-changes` — changed logging, redaction, audit events, or log middleware order.

**Query domain Packs selectively (at most 1–2 `lore query` calls total per PR; bounded up to 4 on large PRs spanning distinct high-risk domains or mechanisms per `large-or-mixed-pr`; skip if user instructions restrict to repo-evidence-only).** Before finalizing a blocking finding or approval turning on concurrency/locks, async lifecycle/delivery crash windows, stale state or UI races, optional side effects, framework/web semantics, or a disputed safeguard/layer, run one targeted `lore query` naming the mechanism and decision (not "code review")—even when familiar. Skip weak/off-stack hits; read applicable hits in full via `lore get` and verify against repo code. Skip `lore query` for straightforward diffs.

For snapshot-bound evidence or handoff details, see [review workflow](resource:references/review-workflow.md).
