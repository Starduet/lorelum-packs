---
anti_patterns:
  - description: Writing behavioral obligations directly from an abstract feature title or technical architecture lets authors invent extra modes, switches, and speculative edge cases in a vacuum while missing real user expectations.
    id: product-first-spec.spec.spec-invented-in-a-vacuum
    name: Behavioral contract invented in a vacuum without burden of proof
    severity: warn
applies_when: deriving behavioral contract clauses from a Behavior Brief or feature request and deciding which modes, switches, states, or edge cases belong in this phase versus speculative bloat invented in a vacuum
id: product-first-spec.spec.derive-requirements-from-product-expectations
severity: warn
stage: spec
tech_stack:
  - spec-driven-development
title: Justify Every Contract Clause from Product Expectations via Three-Tier Triage
---

**Decision:** Derive every behavioral obligation directly from concrete product expectations (or
mandatory safety boundaries), apply a burden-of-proof check to both additions and removals, and
classify each candidate into `Now`, `Hold boundary`, or `Deferred` with reopening evidence.

- **Walk agreed product expectations as the sole feature source:** Derive obligations only from
  confirmed `Required` and `Proposed` user paths, verbatim outputs, distinct supported situations,
  realistic failures, defaults, consent rules, and frozen legacy boundaries.
- **Apply burden-of-proof + three-tier triage:** Before keeping any mode, switch, state transition,
  or edge case, name the specific user workflow, compatibility contract, or hard safety boundary
  that would break without it, and classify it:
  - _Now:_ Required to deliver this phase's observable user outcome.
  - _Hold boundary only:_ External contract stays stable for an already-confirmed next stage,
    without building speculative internal mechanisms today.
  - _Deferred:_ Unproven generality (unused flags, extra error sub-codes, plugin hooks, future-mode
    placeholders)—cut it and note the real evidence needed to reopen it.
- **Justify removals too:** When removing or tightening existing behavior, name which observed
  callers or stored data depend on it and what migration path replaces it. See
  [behavior brief starter](resource:assets/behavior-brief-starter.md).
- **Look-alike trap:** Copying module refactor steps or abstract goals from an OpenSpec-style
  `proposal.md` or `tasks.md` does not satisfy product traceability—every clause must trace to an
  observable caller outcome.

**Limits:** Mandatory cross-cutting guarantees (auth, authorization, data integrity, privacy
boundaries, or repository compliance rules) belong in the contract even when omitted from a
happy-path walkthrough—cite the concrete safety or policy boundary they defend.
