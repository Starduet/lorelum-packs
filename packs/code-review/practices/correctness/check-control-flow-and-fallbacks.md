---
id: code-review.correctness.check-control-flow-and-fallbacks
title: Trace Branching, Error Propagation, and Fallback Overwrites
stage: review
severity: warn
tech_stack: [code-review]
applies_when: reviewing a diff that changes branching, early exits, catch or fallback paths, falsy/default coercions, empty-collection checks, numeric/time comparisons, or multi-step updates where a path could silently overwrite a result or diagnostic, swallow a failure, or leave partial state
anti_patterns:
  - id: code-review.correctness.silent-fallback-overwrite
    name: Let later or broader logic silently erase a specific outcome
    description: Fallthrough, misordered branches, or a broad catch/default silently overwrites an earlier specific result or error, or turns a real failure into silent success.
    severity: warn
---

**Decision:** Trace changed control flow, validation, and error paths **past** the branch to function exit and callers—non-crashing bugs that silently overwrite results/diagnostics or leave partial state still block.
- **Shadowed or overwritten outcomes:** Verify a specific branch (narrow match, explicit status, detailed error/diagnostic) cannot be shadowed by an earlier broad condition or overwritten by later fallback logic via missing `return`/`continue`/`break`/`else`, overlapping `if`s, or misordered rules.
- **Swallowed or flattened failures:** Check broad `catch`, `unwrap_or`/nil fallbacks, and error-to-boolean conversions so I/O, permission, or corruption errors are not turned into "not found", empty results, or generic errors.
- **Partial state & asymmetric siblings:** On mid-function early exits/throws, verify earlier mutations/flags/counters are not left half-updated. When fixing validation or transitions on one path (create/sync), check sibling paths (update/delete/batch/retry) maintaining the same invariant.
- **Boundary values, falsy defaults & empty inputs:** Flag falsy/zero-value coercion (`||`, `if (!x)`) that silently replaces valid `0`, `false`, or `""` with defaults; empty-collection vacuous truth (`every([])`/`all([])` failing open in auth or validation) or empty `IN ()` queries; and unsafe float-money or naive-timezone comparisons.
- **Severity:** Statically proven control-flow or boundary defects introduced by this PR that drop data, compute wrong results, erase diagnostics callers rely on, or leave partial state are **Fix in this PR** (even without crashes or local test runs). Pre-existing copies on untouched sibling paths are **Separate follow-up**.

**Limits:** Intentional best-effort fallbacks, documented coercions, or catch blocks translating errors per contract are not defects. When multi-step retry or fallback recovery is disputed, run `lore query` describing the failure mode and recovery boundary.
