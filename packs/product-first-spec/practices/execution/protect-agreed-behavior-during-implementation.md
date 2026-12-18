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

## When to apply

Apply this Practice while writing code for a planned change whenever implementation hits friction:
an agreed behavior turns out to require work beyond the planned scope, an external dependency makes
one scenario harder than expected, or a task looks "mostly done" if one inconvenient requirement is
skipped or postponed.

## Guidance

1. **Read the active product plan and behavioral spec from disk before implementing:** Treat the
   current on-disk plan and spec—not earlier conversation memory—as the target contract, because
   review edits may have changed a detail since planning started.
2. **Pause and surface scope or feasibility gaps explicitly:** When implementing a requirement
   demands material extra work outside the agreed change, or reveals a flaw in the planned design,
   stop and present the concrete constraint and options (expand scope, adjust the product/spec
   contract, or split follow-up work). Never absorb unplanned scope silently, and **never quietly
   narrow, simplify away, add silent exceptions to, or defer specified user behavior** just to get
   the code compiling or tests green.
3. **Update the contract before coding a deviation:** If the user or maintainer agrees to change a
   promised behavior or defer a scenario, revise the product plan and spec delta first (or in the
   same commit) so code and spec never diverge.
4. **Count work complete only when its promised behavior and verification are complete:** Do not
   check off a task or report a slice done while part of its specified behavior is stubbed,
   deferred, or unverified.

Stop when every implemented slice matches the current agreed product plan and spec—or any necessary
deviation has been explicitly approved and reflected back into those documents.

## Anti-pattern

While implementing a CLI self-update command, the developer discovers that verifying the newly
installed binary on Windows requires spawning the updated wrapper script rather than checking an
in-memory version constant. Because handling Windows wrapper spawning looks messy, the developer
quietly skips post-switch verification on Windows, logs a soft warning instead, and marks the
self-update task complete. Code compiles and mocked tests pass, yet broken Windows upgrades now
report "Updated successfully" in direct violation of the approved product plan.

## Why

The point of writing product expectations and behavioral specs first is to align on user-visible
guarantees before code hardens. Silently trimming inconvenient requirements during implementation
breaks that agreement invisibly, leaving specs claiming guarantees the code does not uphold and
shifting surprises onto end users.

## Exceptions and boundaries

Minor internal refactoring choices that preserve every externally observable requirement, output,
and failure guarantee do not require pausing to ask. If a genuine blocker prevents delivering one
non-critical part and the user explicitly approves reducing scope, record the narrowed scope in the
product plan and spec delta rather than leaving stale promises behind.

## Example

While implementing a CSV invoice importer whose product plan promises atomic all-or-nothing imports
on malformed rows, the engineer discovers that the existing batch writer commits every 100 rows and
lacks transaction wrapping across chunks. Instead of quietly letting partial batches commit and
calling the importer done, the engineer pauses, reports the extra transaction-boundary work needed,
and offers two concrete paths: add staging-table commit support inside this change, or explicitly
change the product plan and spec to row-level partial import with an error report. The team picks
staging-table commits, updates the design note, and ships the promised atomic guarantee intact.
