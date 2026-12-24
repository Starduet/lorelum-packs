---
anti_patterns:
  - description: Silencing a null dereference, unexpected state, or flaky timing race at the crash site with defensive if (!x) return, arbitrary sleep delays, or blind retries while leaving the broken upstream invariant intact.
    id: anti-slop.semantics.symptom-suppression-band-aid
    name: Silencing crash sites instead of fixing upstream invariants
    severity: warn
applies_when: debugging a null dereference, unexpected state, or flaky race condition and deciding whether to add a crash-site guard, sleep, or blind retry versus tracing and fixing the broken upstream assumption
id: anti-slop.semantics.fix-the-broken-assumption-not-the-symptom
severity: warn
stage: semantics
tech_stack:
  - software-engineering
title: Fix the Broken Assumption, Not the Symptom Site
---

**Decision:** When debugging a null dereference, impossible state, or flaky race, trace upstream and
repair the broken invariant or lifecycle assumption instead of silencing the symptom site with
defensive `if (!x) return`, arbitrary `sleep`, or blind retries.

- **Trace the violated invariant:** Ask how an allegedly non-null value arrived missing, why two
  operations raced, or which writer violated the contract—then fix that producer, ordering, or
  synchronization boundary directly.
- **Never hide bugs with silent bail-outs or timing guesses:** Adding `if (!user) return;` mid-flow
  turns a loud defect into silent data loss or partial writes; adding `sleep(200)` or retrying a
  deterministic race hides the synchronization bug until heavier load breaks it again.
- **Allow tracked containment only during live incidents:** If production is actively degraded and
  root-cause repair takes longer than recovery budgets allow, permit minimal containment on the
  affected path only when alerting/error visibility stays intact and a tracked root-cause fix plus
  Exit Test is opened immediately.

**Limits:** Distinct from `agentic-coding.testing.classify-failure-before-changing-test`, which
classifies whether code or a failing test is wrong; this Practice prevents symptom-suppressing
band-aids when fixing runtime bugs. Defensive validation still belongs at untrusted external inputs
where missing data is a real caller condition—just never use it internally to paper over a broken
program invariant. Stop once the upstream assumption is repaired (or, in a live incident where
root-cause repair exceeds the recovery budget, contained with intact alerting, a tracked root-cause
follow-up, and an observable Exit Test).
