---
id: code-review.testing.check-test-changes
title: Check Whether Changed Tests Still Catch Real Failures
stage: review
severity: warn
tech_stack: [code-review]
applies_when: reviewing a diff that adds, removes, skips, or changes tests, assertions, fixtures, mocks, or test configuration
anti_patterns:
  - id: code-review.testing.test-no-longer-protects-behavior
    name: A passing test no longer checks the behavior
    description: A changed assertion, mock, fixture, or async wrapper allows a concrete regression to pass CI unnoticed.
    severity: warn
---

**Decision:** Green CI only proves current assertions passed—trace each materially changed test through production code and ask: **what plausible bug in the changed code would still pass this test?**
- **Mocks supplying the answer or diverging from prod:** Stubs replace the logic under test, mirror or reuse buggy production helpers to compute expected outputs, return impossible shapes, or bypass real validation/serialization/error boundaries.
- **Weakened assertions or unobserved async:** Contract checks replaced with loose `contains`/truthy/status-only checks; missing `await`, unreturned promises, or assertions inside a `catch` block that never runs when the call unexpectedly succeeds.
- **Silent coverage removal:** Deleted, skipped, conditioned-out, or narrowed tests—or in-place rewrites of golden files, snapshots, or legacy-format fixtures—that erase the only guard for a required contract, backward compatibility, or past regression.
- **Severity:** Deleting, skipping, or bypassing existing regression protection without replacement—or using a tautological/false-green assertion that masks a real broken production path—is **Fix in this PR**. A **newly added** test with a somewhat loose mock (e.g., injecting a simulated timeout/error directly) while production code meets its contract, or secondary tightening when sibling tests already cover the contract, is a **Non-blocking suggestion**.

**Limits:** Report the specific plausible regression, never a generic preference for more tests or brittle implementation assertions. Inspect sibling test files first and distinguish true contract checks (exact wire bytes, status codes, contracted call order) from incidental internals.
