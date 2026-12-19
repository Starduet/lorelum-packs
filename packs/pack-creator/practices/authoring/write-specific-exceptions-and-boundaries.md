---
anti_patterns:
  - description: Listing broad concerns such as performance, security, or business need because they sound comprehensive, without stating a condition that a reader can recognize and apply.
    id: pack-creator.authoring.blanket-exception-list
    name: Blanket exceptions that weaken the rule
    severity: warn
applies_when: a Practice has a default rule and an observable condition changes, limits, or transfers that rule in a way readers need to know
id: pack-creator.authoring.write-specific-exceptions-and-boundaries
severity: warn
stage: authoring
tech_stack:
  - lorelum-pack-authoring
title: Name Specific Exceptions and Boundaries
---

## Guidance

**Decision:** Express every exception as an observable condition paired with how the default rule
changes and which protections must stay intact—never list vague blanket categories like
"performance, security, or business needs." Concrete boundaries preserve the strength of the default
while permitting justified overrides; untestable labels turn the rule optional under pressure.

- **State trigger, override, and invariant:** For each material exception, specify the checkable
  condition, what changes from the default, what protections still hold, and any close look-alike
  case that must still follow the default.
- **Prune untestable categories:** Delete broad escape hatches that cannot be verified from
  available facts, and avoid padding the section with hypothetical edge cases.

## Exceptions and boundaries

**Limits:** Some Practices have no real exception—omit or leave boundaries minimal rather than
inventing exceptions to fill a heading. When a controlling law or published contract names a broad
category, cite the concrete operational condition it imposes. If an exception introduces its own
recurring decision, promote it to a separate Practice instead of burying a second rule here. Stop
when every stated boundary is testable from observable facts.
