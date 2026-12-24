---
anti_patterns:
  - description: Shipping a patch straight after multi-round trial-and-error debugging finally turns tests green, leaving stacked defensive guards, leftover diagnostic branches, and dead intermediate attempts embedded in the code.
    id: anti-slop.lifecycle.fossilized-trial-and-error-patch
    name: Fossilized trial-and-error debugging patch
    severity: warn
applies_when: multi-round trial-and-error debugging or iterative fix attempts have finally made tests pass, and the patch still carries accumulated guards, diagnostic tweaks, or earlier failed-hypothesis edits
id: anti-slop.lifecycle.reset-shape-after-trial-and-error-fixes
severity: warn
stage: lifecycle
tech_stack:
  - software-engineering
title: Reset Patch Shape After Trial-and-Error Debugging
---

**Decision:** Once multi-round trial-and-error debugging finally reveals the real cause and tests
pass, step back and reshape the patch into the direct clean solution—stripping dead attempts,
diagnostic branches, and stacked band-aids before finishing.

- **Re-derive from the discovered cause:** Ask "Knowing the true root cause now, what is the
  cleanest direct change I would write from scratch?"—then reshape your diff to match that answer
  rather than preserving the chronological archaeology of failed hypotheses.
- **Strip debugging residue:** Remove speculative guards from earlier wrong guesses, leftover debug
  flags, temporary logging/counters, redundant try/catch wrappers, and unused helper edits that
  played no role in fixing the real defect.
- **Re-verify the reshaped diff:** Run the relevant verification checks after cleaning up so you
  confirm the streamlined patch alone passes without relying on an accidental side effect from an
  earlier attempt.

**Limits:** Distinct from `agentic-coding.review.run-subtractive-review-before-commit`, which checks
whether each newly added file, abstraction, or check in a normal diff still has a current reason;
this Practice specifically resets the tangled shape left by iterative debugging loops once the real
cause is understood. Skip reshaping when a fix succeeded directly on the first pass with no
accumulated guesswork. Preserve genuinely needed guards and regression tests that exercise the
original failure; after reshaping, re-run verification to confirm that failure stays covered and the
clean patch holds. Stop once every remaining line in the patch serves the discovered solution
directly and passes verification.
