---
anti_patterns:
  - description: Flattening errors, unknown states, or missing records into fake valid defaults (such as catch returning [] or coercing missing values to empty strings) or encoding mutually exclusive states as independent booleans.
    id: anti-slop.semantics.flattened-failures-or-boolean-soup
    name: Flattened failures or illegal boolean state combinations
    severity: warn
applies_when: designing return values, domain types, or state representations where failure, unknown, absent, and valid-empty have different meanings, or where mutually exclusive states risk illegal combinations
id: anti-slop.semantics.preserve-failure-and-state-distinctions
severity: warn
stage: semantics
tech_stack:
  - software-engineering
title: Preserve Failure, Unknown, Absent, and Valid-Empty Distinctions
---

**Decision:** Keep failure, unknown, absent, and valid-empty explicitly distinct in types, return
values, and domain state—never collapse errors or missing states into fake valid defaults or
mutually exclusive boolean flags.

- **Do not disguise failures as valid empties:** Never swallow exceptions into
  `catch { return [] }`, `return 0`, or `x ?? ""` when a caller cannot tell "query failed" from
  "zero records exist" or "unknown value" from "intentionally blank." Return explicit errors, tagged
  results, or typed optionals/enums instead.
- **Model mutually exclusive states as one sum type/enum:** When the domain contract makes states
  mutually exclusive, replace parallel flags like `isDraft`, `isAuthorized`, `isSettled`, `isVoided`
  (which allow impossible combinations like settled and voided simultaneously) with a single
  discriminated state union or enum carrying only the payload valid for each state. Keep orthogonal
  state dimensions (such as `isArchived` alongside a refresh or prior-error state) independent so
  legitimate combinations remain representable.
- **Preserve semantic boundaries across layers:** Keep the four-way distinction intact until a
  deliberate presentation or business boundary explicitly decides how to render or act on each case.

**Limits:** Distinct from `agentic-coding.implementation.make-recovery-behavior-explicit` (deciding
retry/fallback ownership when a dependency fails) and
`code-review.correctness.check-control-flow-and-fallbacks` (reviewing fallback paths in an existing
PR diff); this Practice governs modeling types and return semantics while writing code. Coalescing
missing values to a display default (e.g., showing `"—"` in a UI cell) is fine at the final
rendering edge once business logic has already handled absence and failure. Stop once illegal state
combinations are unrepresentable and callers can tell failure, unknown, absent, and empty apart.
