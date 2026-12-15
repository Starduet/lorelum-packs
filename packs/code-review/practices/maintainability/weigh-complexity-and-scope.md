---
id: code-review.maintainability.weigh-complexity-and-scope
title: Weigh PR-Introduced Complexity, Underlying Premise, and Scope
stage: review
severity: warn
tech_stack: [code-review]
applies_when: reviewing a diff that adds caching, state machinery, abstractions, safeguards, duplicated logic, or cross-module coupling to optimize or guard an existing flow, or makes a focused change inside messy legacy code
anti_patterns:
  - id: code-review.maintainability.block-on-legacy-or-ignore-hazards
    name: Tune a workaround for a removable step or block a narrow fix on legacy debt
    description: Polishing a complex new cache or layer without questioning whether the step it optimizes is needed, ignoring new duplicated state or redundant safeguards, or blocking a focused fix over pre-existing file mess.
    severity: warn
---

**Decision:** Separate complexity introduced by this PR from pre-existing debt—and **question the premise before tuning a complex workaround**.
- **Question the premise first (removable-step check):** When a PR introduces substantial caching, TTL/in-flight dedup state machines, synchronization layers, retries, or wrappers to speed up or mask a slow/fragile step, stop before debugging cache keys or edge cases—check whether the underlying step, pre-probe, or old constraint is actually needed at all. If eliminating or folding that step into the primary path is simpler and feasible in scope, challenge the premise as a primary design blocker (**Fix in this PR**) instead of polishing the workaround.
- **Flag new maintainability hazards introduced by this PR:** Report concretely (who gets bitten next and how) when the diff adds: (1) **duplicated sources of truth / parallel state** synced only by convention; (2) **hidden cross-module coupling** relying on undocumented call order or private shapes; (3) **redundant safeguards or speculative layers** (extra `try/catch`, wrappers, config knobs, internal re-checks) where an owning boundary already covers the failure; or (4) **reinvented local helpers** drifting from existing repo utilities.
- **Classify proportionally:** Escalate to **Fix in this PR** when added complexity creates an active correctness/recovery hazard or builds heavy machinery around a demonstrably removable step; classify smaller clarity/simplification improvements as **Non-blocking suggestions** with a concrete smaller alternative.

**Limits (do not block on legacy debt):** Never block a focused fix or urgent patch on pre-existing naming, long functions, or structural debt unless this PR worsens or relies on the broken invariant (file serious old hazards as **Separate follow-up**). Respect acceptable staged tradeoffs inside narrow fixes, and skip pure style preferences without concrete maintenance impact.

When a disputed safeguard, cache layer, or architectural layer needs domain grounding, run `lore query` describing the proposed layer, the failure it claims to prevent, and existing protections.
