---
id: code-review.navigation.ui
title: Navigate User Interface Changes During Review
stage: review
severity: info
tech_stack: [code-review]
applies_when: a review involves user interface state, interaction, events, asynchronous data, or rendering in a web, desktop, or terminal application
anti_patterns:
  - id: code-review.navigation.ui-as-checklist
    name: Treat navigation topics as defects
    description: Report an interface mechanism, rerender, or effect without establishing its actual user-visible effect and applicable contract.
    severity: warn
---

**Trace the user action, visible feedback, and real stores/hooks first.** Group changes by user flow and pick only matching lenses:
- **State ownership & closures:** Trace who owns each value (current view, selected record, in-flight op) and verify displayed state matches submitted state. Distinguish intentional baseline-vs-draft splits from duplicated state that drifts; check effect/listener cleanup and whether a captured value intentionally identifies the started op.
- **Async results, re-entry & cancellation:** On overlapping ops, double-submits, optimistic-update failures, or record/tab/account switches, verify in-flight guards, ownership checks, and rollback at **every final write** (data, error, loading `finally`), including shared stores/caches surviving remounts. When overlapping requests write shared state or alter cache keys, run `lore query` describing the switch/remount race and final state write.
- **Interaction, contracts & platform semantics:** Verify users can complete actions, see failures, and recover without reloading; check keyboard/focus/dialog/terminal flows, untrusted HTML/external assets, and defensive handling of nullable fields or new backend enum values so UI does not crash on server evolution. When web platform or markup safety matters, run `lore query` naming the behavior and constraint.
- **Rendering, fetching & framework semantics:** Compare work on the user's waiting path for realistic data sizes (trigger frequency, waterfalls, heavy upfront loads—ignore trivial rerenders or small lists). For React effects, derived state, composition, server actions, Suspense, or SSR hydration, run `lore query` naming the framework and mechanism; fetch `code-review.security.check-auth-and-tenant-boundaries` only if an access/tenant boundary changes.

**Query discipline:** Phrase `lore query` around the UI mechanism and decision (not "code review"), skip off-stack/weak hits, read applicable hits in full (`lore get <id>` without `head`/truncation), and verify against the repo's framework version and contract.
