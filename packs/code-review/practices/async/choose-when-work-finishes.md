---
id: code-review.async.choose-when-work-finishes
title: Check What Must Finish Before the Main Task Returns
stage: review
severity: warn
tech_stack: [code-review]
applies_when: reviewing a diff that awaits, serializes, detaches, or moves work to the background, or changes the order of completion, commit, or response
anti_patterns:
  - id: code-review.async.wrong-completion-boundary
    name: Work crosses the wrong completion boundary
    description: Required results arrive too late or are lost after detachment, or unrelated work blocks a completed task.
    severity: warn
---

**Decision:** Trace the primary result and every side product to its consumer: which must finish before returning, which must complete eventually with durable recovery, and which is strictly best effort? Judge by contract, not merely whether `await` appears.
- **Report concrete boundary breaks:** Flag required work whose result can be lost on process exit, tied to the wrong operation, or read too early—and flag best-effort work that stalls or fails an already-completed primary operation when separation is permitted.
- **Verify existing guarantees first:** Check joins, task ownership, deadlines, error handling, cancellation, and durable handoff/reconciliation before flagging. Detaching an in-process task is not durable across crash; logs and usage records are not automatically optional.

**Limits:** Concurrent tasks joined before their results are needed are valid. When the verdict hinges on optional side-effect isolation or shutdown draining, run `lore query` naming the runtime mechanism and contract before deciding.
