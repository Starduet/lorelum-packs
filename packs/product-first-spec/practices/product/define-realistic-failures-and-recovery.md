---
anti_patterns:
  - description: Documenting common failures only as "returns an error" while padding the plan with improbable edge cases leads implementers to default to in-place writes and raw error bubbling, leaving users with corrupted state or blocked primary workflows.
    id: product-first-spec.product.unspecified-or-unrealistic-failure-paths
    name: Missing recovery guarantees or fabricated failure modes
    severity: warn
applies_when: defining user-facing error handling and recovery in a product experience plan and deciding which realistic failures to cover, what data-safety and recovery guarantees each needs, and how to keep auxiliary feature failures from blocking the primary workflow
id: product-first-spec.product.define-realistic-failures-and-recovery
severity: warn
stage: product
tech_stack:
  - spec-driven-development
title: Specify Realistic User Failures, Data Safety, and One Actionable Next Step
---

**Decision:** Cover only failures real users actually hit in normal supported environments, bind
every failure to exact visible output + authoritative data safety + one actionable next step, refuse
silent risky guesses, and isolate auxiliary failures from the primary workflow.

- **Select realistic faults only:** Focus on common real-world failures—missing files,
  offline/timed-out networks, malformed input, permission denial, version/schema mismatch, or
  interrupted transfers. Do not pad the plan with improbable disasters (e.g., symlink loops, clock
  skew).
- **State three facts for every listed failure:**
  1. _Visible outcome:_ exact error message, HTTP status/error code, or exit code.
  2. _Authoritative data and working state:_ guarantee user configs, databases, saved records, and
     any prior working installation/service stay intact and usable—no truncated files or partial
     mutations.
  3. _One actionable next step:_ one concrete command, request, or UI action—never vague advice like
     "check your setup."
- **No silent guesses across safety boundaries:** If guessing could overwrite/lose data, weaken
  security/privacy, or break a public contract, fail explicitly instead of silently falling back.
- **Isolate auxiliary failures:** When a secondary capability fails (passive update check, optional
  analytics, best-effort diagnostic logging, optional webhook), contain it so the user's primary
  command or request still succeeds cleanly.

**Limits:** If authoritative data is already corrupted before the operation starts, state clearly
that the operation refuses further mutation and points to the single recovery or backup step.
Rejecting speculative retry loops, pollers, or test-sandbox workarounds inside formal specs is
handled separately.
