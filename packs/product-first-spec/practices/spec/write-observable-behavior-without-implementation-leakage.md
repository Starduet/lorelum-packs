---
anti_patterns:
  - description: Naming internal classes, helper functions, third-party libraries, or internal execution order inside a behavioral spec couples the contract to one implementation and makes harmless refactors look like breaking changes.
    id: product-first-spec.spec.implementation-leaked-into-contract
    name: Internal implementation leaked into behavioral spec
    severity: warn
applies_when: reviewing or writing individual clauses inside a behavioral specification (either a long-lived canonical spec or a change-scoped delta spec) and deciding via external observability whether a clause belongs in the contract or describes internal classes, libraries, or algorithms that belong in technical design
id: product-first-spec.spec.write-observable-behavior-without-implementation-leakage
severity: warn
stage: spec
tech_stack:
  - spec-driven-development
title: Specify Externally Observable Behavior, Not Internal Implementation
---

**Decision:** Keep every behavioral spec clause strictly black-box observable from outside the
implementation boundary, open every new capability with a substantive user-facing `## Purpose`, and
move all internal classes, libraries, and execution mechanics to technical design.

- **Apply the external-substitution test:** Ask, _"If we replaced an internal class, helper
  function, library, cache structure, or internal call sequence without changing anything an
  external user, API caller, or Agent can observe, would this sentence become false?"_ If yes, move
  it out of `spec.md` into optional technical design notes (`design.md`).
- **Write a substantive capability purpose:** Open every new capability spec with `## Purpose`
  stating what caller problem it solves and what external boundary it defends—never a bare label or
  internal module description.
- **Express project invariants as observable boundaries:** State repository-wide constraints
  (supported protocols, privacy boundaries, distribution guarantees) as externally observable
  obligations and forbidden public surfaces rather than internal implementation patterns. Copy
  [behavioral spec template](resource:assets/behavioral-spec-template.md) if you need a starter.

**Limits:** When an interface, wire format, or file format IS the externally observable
contract—public CLI flags, HTTP status codes, JSON schemas, user-read file formats, or supported
protocols—name those exact identifiers in the spec.
