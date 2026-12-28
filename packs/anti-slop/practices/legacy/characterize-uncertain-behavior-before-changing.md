---
anti_patterns:
  - description: Refactoring or deleting strange-looking legacy branches before checking callers, history, or pinning current behavior with characterization tests, causing silent regressions in undocumented dependents.
    id: anti-slop.legacy.chestertons-fence-removal
    name: Removing unexplained legacy behavior blind
    severity: warn
applies_when: about to modify, untangle, or stabilize a tightly coupled legacy workflow, opaque handler, or lightly tested module with unclear callers, implicit side effects, shared mutable state, or undocumented historical fallbacks
id: anti-slop.legacy.characterize-uncertain-behavior-before-changing
severity: warn
stage: legacy
tech_stack:
  - software-engineering
title: Characterize Uncertain Legacy Behavior Before Changing It
---

**Decision:** Before altering confusing, ugly, or lightly tested legacy code, inspect its callers
and history (Chesterton's Fence), pin its current observable behavior with characterization tests,
and separate behavior-preserving cleanup from functional changes.

- **Inspect why it exists first:** Trace callers, configuration flags, shared mutable state or cache
  mutations, and git history before deleting an odd fallback, ordering quirk, or guard in a tightly
  coupled legacy pipeline that looks redundant in isolation.
- **Pin observable behavior as it runs today:** Add characterization tests covering real inputs,
  outputs, and implicit side effects—including surprising ordering or fallback edge cases—so
  refactoring cannot silently break undocumented consumers.
- **Separate cleanup from behavior change:** Complete behavior-preserving restructuring while the
  characterization tests stay green, then apply the intended functional change in a distinct step
  with explicitly updated expectations.

**Limits:** Distinct from `agentic-coding.testing.assert-observable-behavior`, which selects stable
assertions for already-known requirements; this Practice pins undocumented legacy behavior before
touching code. Skip redundant characterization suites when the target path already has strong
behavioral tests and every caller is known. Mark exploratory characterization tests as temporary
while investigating—they record current legacy behavior rather than eternal requirements. Once
investigation or cleanup finishes, retain only assertions backed by confirmed contracts or clear
regression risk and deliberately delete the rest (see
`agentic-coding.testing.anchor-tests-to-requirements`), updating or removing tests when retiring a
quirk is approved. Stop once uncertain external behavior is pinned, cleanup is separated from
intentional behavior changes, and only justified long-term assertions remain.
