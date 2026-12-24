---
anti_patterns:
  - description: Describing a feature with vague adjectives like "shows a clear status" or tracing only one idealized greenfield run hides exact wording, payload structure, and before/after compatibility impact until code is already written.
    id: product-first-spec.product.abstract-happy-path-without-examples
    name: Abstract journey with no verbatim outputs or before/after contrast
    severity: warn
applies_when: defining normal user, API, or Agent workflows in a Behavior Brief and deciding how concretely to show before/after behavior, verbatim output or payload examples, and distinct supported user situations
id: product-first-spec.product.trace-end-to-end-user-journeys-with-concrete-examples
severity: warn
stage: product
tech_stack:
  - spec-driven-development
title: Walk Concrete End-to-End Paths with Verbatim Before/After Outputs
---

**Decision:** Before writing technical design or code for any user-, API-, or Agent-facing change,
trace the concrete end-to-end path with verbatim output/payload snippets—including `Observed` Before
→ `Proposed` After contrast on existing systems—across every materially distinct supported
situation.

- **Trace starting state to usable outcome:** Name the caller's starting environment or state, exact
  command/request/UI action, immediate observable response, decision required (or why none is
  needed), and resulting usable state.
- **Show verbatim outputs, not adjectives:** Replace vague prose ("prints a helpful summary,"
  "returns structured metadata") with exact terminal text, UI copy, Agent-visible text, and
  machine-readable JSON snippets showing real field names and values. Show human copy and machine
  payloads separately when they differ.
- **Contrast Before → After in existing codebases:** When modifying legacy or existing behavior,
  show the `Observed` current input/output right above the `Proposed` output so reviewers
  immediately see what changes and what stays compatible.
- **Cover materially distinct supported situations:** Walk only cases that change what the caller
  sees or decides—e.g., first run vs. repeat run, empty vs. populated match, legacy persisted state
  vs. fresh state, or distinct auth/platform sources. Skip trivial variations with identical visible
  behavior. See [behavior brief starter](resource:assets/behavior-brief-starter.md).

**Limits:** Purely background changes with no direct interactive surface do not need fabricated CLI
or UI copy—show the observable status readout, metric/log contract, or persisted state payload that
proves the change took effect.
