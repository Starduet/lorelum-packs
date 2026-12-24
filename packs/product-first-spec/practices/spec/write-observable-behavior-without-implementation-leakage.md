---
anti_patterns:
  - description: Naming internal classes, helper functions, database tables, third-party libraries, or internal execution order inside a behavioral contract couples external promises to one implementation and makes harmless refactors look like breaking changes.
    id: product-first-spec.spec.implementation-leaked-into-contract
    name: Internal implementation leaked into behavioral contract
    severity: warn
applies_when: writing or reviewing individual clauses in a Behavior Brief or behavioral contract and deciding via external observability whether a clause belongs in the contract or describes internal classes, libraries, tables, or legacy patch mechanics that belong in technical notes
id: product-first-spec.spec.write-observable-behavior-without-implementation-leakage
severity: warn
stage: spec
tech_stack:
  - spec-driven-development
title: Specify Strictly Black-Box Observable Behavior Without Implementation Leakage
---

**Decision:** Keep every behavioral contract clause strictly black-box observable from outside the
implementation boundary, state what caller problem the behavior solves, and move all internal
classes, libraries, schemas, and legacy refactor mechanics into optional technical notes.

- **Apply the external-substitution test:** Ask, _"If we replaced an internal class, helper
  function, library, cache structure, or internal call sequence without changing anything an
  external user, API caller, or Agent can observe, would this sentence become false?"_ If yes,
  remove it from the behavioral contract and move it to optional technical design notes.
- **Resist bottom-up legacy leakage:** In messy existing repositories, tracing code exposes tangled
  internal helpers, flags, and tables. Describe only the externally visible trigger, output, error,
  timing, or compatibility boundary—never turn internal legacy wiring or cleanup steps into
  behavioral clauses.
- **Express project invariants as observable boundaries:** State repository-wide constraints
  (supported protocols, privacy boundaries, distribution guarantees) as externally observable
  obligations and forbidden public surfaces rather than internal implementation patterns. See
  [behavior brief starter](resource:assets/behavior-brief-starter.md).

**Limits:** When an interface, wire format, or file format **is** the externally observable
contract—public CLI flags, HTTP status codes, JSON schemas, user-read config formats, or supported
protocols—name those exact identifiers in the contract.
