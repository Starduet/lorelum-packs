---
id: code-review.navigation.large-or-mixed-pr
title: Navigate Large Cross-Module or Mixed Pull Requests
stage: review
severity: info
tech_stack: [code-review]
applies_when: reviewing a large cross-module PR spanning multiple subsystems or risk domains, a diff large enough to risk context compaction, or a PR mixing unrelated edits or heavy mechanical noise
anti_patterns:
  - id: code-review.navigation.file-order-or-dogmatic-split
    name: Read large diffs in file order, demand splits on cohesive PRs, or post mid-review guesses
    description: Reviewing files alphabetically before tracing entrypoints, rejecting a cohesive multi-module feature solely for size, losing exact line anchors to compaction, or posting unverified comments before reading downstream files.
    severity: warn
---

**Triage scope before deep reading.** Inspect `diff --stat`, file paths, and the PR goal first:
- **Cohesive cross-module PR** (one clear goal requiring coordinated API, schema, worker, UI, or caller updates): review the full behavior end to end—never reject or demand a split merely for size.
- **Mixed PR with unrelated edits** (drive-by refactors, unrelated fixes, or stray dependency bumps): recommend splitting the unrelated work for safer review and independent revert, while still reviewing declared core changes; explicitly disclose any unreviewed unrelated files.
- **Noise-heavy PR** (bulk formatting, renames, or generated files hiding logic): isolate semantic hunks first; if noise prevents reliable verification, ask to separate mechanical changes and disclose unverified scope instead of approving blindly.

**Traverse main call chains first, then sweep leftovers and seams:**
1. **End-to-end main chains:** Follow each core behavior from entrypoint → orchestration/domain logic → persistence/external side effects → responses and callers (including unmigrated callers) before inspecting standalone helpers.
2. **`diff --stat` leftover sweep:** After main chains, inspect every remaining changed file not visited on those paths (secondary entrypoints, migrations, config defaults, edited/deleted tests, drive-by edits).
3. **Cross-slice seam check:** Explicitly verify shared assumptions across module boundaries: wire/API/event contracts, schema and rollout migration order, error codes/propagation, auth/tenant context propagation, and feature-flag/rollback ordering.

**Externalize findings incrementally to survive compaction:**
- After each chain or slice, append findings to one persistent draft using target review-comment syntax: exact `path:line` (side + head/snapshot), `confirmed` or `provisional`, trigger/causal chain, contract impact, and which later file must resolve a `provisional` item.
- Default to a local draft file **outside the target repository worktree** (never pollute `git status`). Write to a single remote Pending Review **only** when explicitly authorized by the user or host; never post public comments mid-review. In write-restricted environments without a draft file, reopen source/diff to re-verify line anchors after any compaction—never cite from memory.
- **Final reconciliation:** After all slices and leftover sweeps, re-read the draft, drop disproved `provisional` items, move unverified hypotheses to open questions, deduplicate shared root causes, verify final line anchors, then submit or output once.

**Bounded budget and slice collaboration:**
- When a large PR genuinely crosses distinct high-risk domains, `start-review`'s normal caps expand with hard bounds: up to **2** domain navs (`backend` + `ui`), up to **5** follow-up `code-review` Practices after `start-review` (including this Practice—never sweep every category), and at most **1 `lore query` per distinct high-risk mechanism, capped at 4 total** (skip queries when repo evidence suffices or repo-evidence-only mode applies).
- Slice-level fact gathering and `provisional` draft preparation may be split or delegated by call chain, but the designated reviewer must personally perform cross-slice seam checks, verify source/diff evidence for every blocking finding, reconcile and deduplicate the draft, and own the final verdict.
