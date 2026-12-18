---
anti_patterns:
  - description: Quietly dropping an awkward scenario, narrowing an agreed error guarantee, or deferring part of the product plan during implementation to make code fit turns an approved spec into a silent half-delivery that reviewers only catch by accident.
    id: product-first-spec.execution.silent-spec-narrowing-during-implementation
    name: Silently narrowing or deferring agreed behavior during coding
    severity: warn
applies_when: implementing code against an agreed product plan and behavioral spec when an unexpected constraint, missing detail, or extra required work tempts the implementer to drop, narrow, defer, or weaken specified behavior—or mark a task done while part of its promised behavior is skipped
id: product-first-spec.execution.protect-agreed-behavior-during-implementation
severity: warn
stage: execution
tech_stack:
  - spec-driven-development
title: Surface Gaps During Implementation Instead of Silently Narrowing the Spec
---

**Decision:** Implement against the current on-disk product plan and behavioral spec; when coding
hits friction, pause and surface concrete options instead of silently narrowing, deferring, or
bypassing agreed behavior.

- **Re-read current on-disk plan and spec before coding:** Treat on-disk documents—not earlier chat
  memory—as the contract, because review edits may have changed fields, flags, or error guarantees.
- **Surface gaps; never narrow silently:** When delivering an agreed requirement requires material
  unplanned work or exposes a design flaw, stop and present concrete options (expand scope,
  explicitly revise the product/spec contract, or split follow-up work). Never absorb unplanned
  scope silently, and **never quietly drop, weaken, stub out, add silent exceptions to, or postpone
  specified user behavior** just to compile or make tests pass.
- **Revise the contract before coding a deviation:** If maintainers approve changing or deferring a
  promised behavior, update the product plan and spec delta first (or in the same commit) so code
  and spec never diverge.
- **Mark done only when promised behavior is verified:** Never check off a task or report completion
  while part of its specified behavior is stubbed, skipped, or unverified.

**Limits:** Internal refactoring choices that preserve every externally observable requirement,
output, and failure guarantee do not require pausing to ask. If a genuine blocker forces narrowing
one non-critical part and the user explicitly approves, record that narrowed scope in the product
plan and spec delta rather than leaving stale promises behind.
