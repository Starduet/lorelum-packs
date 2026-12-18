---
anti_patterns:
  - description: Writing a behavioral specification directly from an abstract feature title or technical architecture lets authors invent extra modes, hypothetical edge cases, and unrequested extension hooks in a vacuum while missing real user expectations.
    id: product-first-spec.spec.spec-invented-in-a-vacuum
    name: Behavioral spec invented without product-expectation grounding
    severity: warn
applies_when: deriving a behavioral specification from a product plan or feature idea and deciding which modes, switches, states, or edge cases trace to real product functionality versus speculative bloat invented in a vacuum
id: product-first-spec.spec.derive-requirements-from-product-expectations
severity: warn
stage: spec
tech_stack:
  - spec-driven-development
title: Derive Spec Scope from Product Expectations Instead of Speculating in a Vacuum
---

**Decision:** Derive every behavioral spec clause directly from concrete product expectations (or
mandatory safety boundaries), cutting speculative modes, switches, and edge cases invented in a
vacuum.

- **Walk the agreed product plan as the sole feature source:** Derive obligations only from agreed
  user journeys, verbatim outputs, distinct supported situations, realistic failures, defaults,
  consent boundaries, and unchanged contracts.
- **Apply the product-trace test to every clause:** Before keeping any requirement, state
  transition, option, or edge case, name the specific user workflow, realistic failure, or hard
  safety boundary it serves. If it traces to none, cut it or park it as a non-goal.
- **Reject "just in case" generality at spec time:** Do not add unused config switches, extra error
  sub-codes, generalized plugin hooks, or future-mode placeholders merely because the data model
  could support them. Copy [behavioral spec template](resource:assets/behavioral-spec-template.md)
  if you need a starter.

**Limits:** Mandatory cross-cutting guarantees (auth, authorization, data integrity, privacy
boundaries, or repository compliance rules) belong in the spec even when omitted from a happy-path
walkthrough—cite the concrete safety or policy boundary they protect. Internal-class leakage and
operational retry/sandbox machinery are separate spec checks.
