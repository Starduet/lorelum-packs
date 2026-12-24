---
anti_patterns:
  - description: Quietly dropping an awkward scenario, narrowing an agreed error guarantee, or deferring part of the Behavior Brief when coding hits legacy entanglement turns an approved contract into a silent half-delivery that reviewers only catch by accident.
    id: product-first-spec.execution.silent-spec-narrowing-during-implementation
    name: Silently narrowing or deferring agreed behavior during coding
    severity: critical
applies_when: implementing code against an agreed Behavior Brief when legacy coupling, an unexpected constraint, or extra required work tempts the implementer to drop, narrow, stub out, defer, or weaken promised behavior—or mark work complete while part of it is skipped
id: product-first-spec.execution.protect-agreed-behavior-during-implementation
severity: critical
stage: execution
tech_stack:
  - spec-driven-development
title: Surface Gaps During Implementation Instead of Silently Narrowing Agreed Behavior
---

**Decision:** Implement faithfully against the latest agreed Behavior Brief; when coding hits legacy
entanglement or unexpected friction, pause and present concrete options instead of silently
narrowing, stubbing, or deferring promised behavior.

- **Re-read the latest agreed brief before coding:** Treat the current brief (on disk, in the PR, or
  the latest confirmed alignment)—not stale earlier chat memory—as the contract, because review
  edits may have changed fields, flags, or failure guarantees.
- **Surface friction; never narrow silently:** When delivering an agreed `Required`/`Proposed`
  behavior exposes deep legacy coupling or material unplanned work, stop and present concrete
  options (isolate the legacy seam and expand scope—pairing with `anti-slop` where needed,
  explicitly revise the brief before coding a narrowed contract, or split a named follow-up).
  **Never quietly drop, weaken, stub out, add silent exceptions to, or postpone promised user
  behavior** just to compile or make tests pass.
- **Revise the brief before coding a deviation:** If maintainers approve changing or deferring a
  promised behavior, update the Behavior Brief first (or in the same commit) so code and contract
  never diverge.
- **Mark done only when promised behavior is verified:** Never check off work or report completion
  while part of its specified behavior is stubbed, skipped, or unverified.
- **Look-alike trap:** Logging a warning instead of enforcing an agreed rollback/error check, or
  shipping a "temporary fallback" without updating the brief and getting approval, is silent
  narrowing—not pragmatic delivery.

**Limits:** Internal refactoring choices that preserve every externally observable requirement,
output, frozen legacy boundary, and failure guarantee do not require pausing to ask.
