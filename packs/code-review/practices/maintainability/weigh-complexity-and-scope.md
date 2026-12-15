---
id: code-review.maintainability.weigh-complexity-and-scope
title: Weigh PR-Introduced Complexity, Underlying Premise, and Scope
stage: review
severity: warn
tech_stack: [code-review]
applies_when: reviewing a diff that adds caching, state machinery, strict parameter allowlists, abstractions, safeguards, duplicated logic, or cross-module coupling, or makes a focused change inside messy legacy code
anti_patterns:
  - id: code-review.maintainability.block-on-legacy-or-ignore-hazards
    name: Tune a workaround for a removable step, over-lock extensible surfaces, or block on legacy debt
    description: Polishing a complex new cache without questioning whether the step it optimizes is needed, freezing benign upstream options into rigid allowlists or hardcoded versions, or blocking a narrow fix over pre-existing file mess.
    severity: warn
---

**Decision:** Separate complexity introduced by this PR from pre-existing debt—**question the premise before tuning a workaround**, and balance safety against extensibility instead of swinging between rigid lock-downs and blind passthrough.
- **Question the premise first (removable-step check):** When a PR adds substantial caching, TTL/in-flight dedup state machines, sync layers, retries, or wrappers to speed up or mask a slow/fragile step, check first whether the underlying step or old constraint is needed at all. Escalate to **Fix in this PR** only when repository evidence establishes that removing or folding the step is safe in scope (preserving compatibility, auth, and error contracts) and avoids heavy unjustified machinery or an active correctness/maintenance hazard; if removability cannot be proven statically from repo evidence, raise it as a **Non-blocking** premise question.
- **Reject both over-defensive lock-down and blind passthrough:** Do not push rigid allowlists or hardcoded point-in-time upstream versions that reject benign extensible provider options (forcing code deploys on every upstream upgrade). Conversely, when loosening an over-strict schema, never drop checks on **policy-bearing fields** (cost/pricing tier, entitlements, quotas, tenant scope, routing, or secondary/in-band parameter overrides)—upstream syntax validation never enforces your business policy.
- **Flag new maintainability hazards introduced by this PR:** Report concretely (who gets bitten next and how) for: duplicated sources of truth synced only by convention; hidden cross-module coupling; redundant safeguards (`try/catch`, wrappers, internal re-checks already covered by an owning boundary); or reinvented helpers drifting from repo utilities. Escalate to **Fix in this PR** only for concrete correctness/recovery hazards or heavy machinery masking a repo-verified removable step; keep smaller simplifications and unproven design alternatives **Non-blocking**.

**Limits (do not block on legacy debt):** Never block a focused fix or urgent patch on pre-existing mess unless this PR worsens or relies on it (file old hazards as **Separate follow-up**). Respect staged tradeoffs and skip pure style preferences. Run `lore query` when a disputed layer, schema boundary, or safeguard needs domain grounding.
