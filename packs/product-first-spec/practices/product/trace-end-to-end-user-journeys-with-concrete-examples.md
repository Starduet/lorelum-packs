---
anti_patterns:
  - description: Summarizing a feature with abstract phrases like "shows a clear status" or tracing only one idealized run hides real wording, payload structure, and branching user situations until code is already written.
    id: product-first-spec.product.abstract-happy-path-without-examples
    name: Abstract journey with no concrete outputs or user variants
    severity: warn
applies_when: drafting a product experience plan for a user-facing, API-facing, or Agent-facing feature and deciding how concretely to walk the normal workflow, show verbatim output or payload examples, and cover distinct supported user situations
id: product-first-spec.product.trace-end-to-end-user-journeys-with-concrete-examples
severity: warn
stage: product
tech_stack:
  - spec-driven-development
title: Walk End-to-End User Paths with Concrete Outputs Across Key Scenarios
---

**Decision:** Before writing technical specs or tasks for any user-, API-, or Agent-facing feature,
walk the concrete end-to-end path with verbatim output/payload snippets across every materially
distinct supported situation.

- **Trace starting state to usable outcome:** Name the caller's starting environment or state, exact
  command/request/UI action, immediate observable response, decision required (or why none is
  needed), and resulting usable state.
- **Show verbatim outputs, not adjectives:** Replace vague prose ("prints a helpful summary,"
  "returns structured metadata") with exact terminal text, UI copy, Agent-visible text, and
  machine-readable JSON snippets showing real field names and values. Show human copy and
  machine/Agent payloads separately when they differ.
- **Cover materially distinct supported situations:** Walk each case that changes what the caller
  sees or decides—e.g., first run vs. repeat run, empty state vs. populated match, different
  install/auth sources, or distinct supported platforms. Skip trivial input variations with
  identical visible behavior. Copy [product plan template](resource:assets/product-plan-template.md)
  if you need a starter.

**Limits:** Purely background behavior with no direct response surface does not need fabricated CLI
or UI snippets—show the observable status readout or state payload that proves the change took
effect. Keep scenarios to materially distinct user situations rather than an exhaustive test matrix.
