---
anti_patterns:
  - description: Finishing an internal replacement while leaving superseded code paths, uncontracted _legacy aliases/re-exports, commented-out code blocks, or comments that merely restate the code.
    id: anti-slop.lifecycle.zombie-shims-and-noise-comments
    name: Lingering dead paths, fake shims, and what-restating comments
    severity: warn
applies_when: completing an internal refactor or replacing an older implementation and deciding whether to delete superseded internal paths, backward-compatibility aliases, commented-out code, and redundant comments
id: anti-slop.lifecycle.retire-superseded-code-and-fake-shims
severity: warn
stage: lifecycle
tech_stack:
  - software-engineering
title: Retire Superseded Code, Fake Shims, and Restating Comments
---

**Decision:** When an internal replacement lands, delete superseded code paths, uncontracted
`_legacy` aliases/re-exports, commented-out code graveyards, and "what-restating" comments in the
same change—keeping only real external compatibility contracts and comments that explain non-obvious
"why" or invariants.

- **Delete dead internal paths and fake shims:** Once internal callers move to the replacement,
  remove the old function, unused feature branches, and renamed `_legacy` / `compat` re-exports
  instead of keeping them "just in case"—version control already preserves history.
- **Clear commented-out code graveyards:** Remove commented-out old implementations and dead debug
  blocks that mislead readers and drift out of sync with active code.
- **Keep only Why/invariant comments:** Strip comments that narrate obvious syntax
  (`// increment counter`, `// fetch user by id`), and preserve comments that record non-obvious
  invariants, external protocol quirks, ordering constraints, or why a surprising workaround exists.

**Limits:** Distinct from `agentic-coding.review.run-subtractive-review-before-commit`, which audits
newly added items in a completed diff before commit; this Practice governs retiring old superseded
code, fake shims, and noisy commentary left behind by a replacement. Never delete a compatibility
shim that protects a real external API contract, persisted wire format, or active multi-release
deprecation window—bound those as explicit contracts or migrations instead. Stop once superseded
internal paths, uncontracted shims, commented code, and what-restating comments are gone.
