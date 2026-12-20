---
anti_patterns:
  - description: Appending another nested branch directly into a tangled god function to match local messiness—or, conversely, starting an unauthorized rewrite of the whole legacy module instead of isolating the new behavior.
    id: anti-slop.legacy.stuffing-rot-or-unauthorized-rewrite
    name: Stuffing branches into rot or rewriting without authority
    severity: warn
applies_when: adding new behavior or a feature branch inside a tangled, overgrown, or messy legacy module where editing inline would deepen local decay
id: anti-slop.legacy.isolate-new-behavior-with-a-seam
severity: warn
stage: legacy
tech_stack:
  - software-engineering
title: Isolate New Behavior at a Narrow Legacy Seam
---

**Decision:** Open one narrow seam at the dirty edge of a tangled legacy module so new behavior
lives in a clean, independently testable unit—following repository-wide contracts without imitating
local decay and without launching an unauthorized rewrite.

- **Carve a thin entry seam:** Introduce the minimal delegation point (focused helper, strategy
  hook, or clean collaborator module) at the messy call site that passes explicit inputs into the
  new logic and receives an explicit result.
- **Follow repo contracts, not local decay:** Honor genuine repository-wide invariants (auth,
  transaction boundaries, error conventions, logging), while refusing to copy the legacy file's
  global mutable state, implicit side effects, or deeply nested flag branches.
- **Reject both extremes:** Do not bolt new business rules onto the middle of an overgrown function
  just because surrounding code is messy, and do not rewrite untouched sibling paths outside task
  scope.

**Limits:** For a tiny localized fix inside an existing legacy branch where carving a seam would add
more indirection than clarity, make the minimal direct edit instead. If the task explicitly
authorizes replacing the legacy module, run a bounded cutover rather than keeping a permanent seam.
Stop once the new behavior is isolated behind a clean, testable seam and untouched legacy branches
remain intact.
