---
anti_patterns:
  - description: Introducing a temporary migration bridge, rollout switch, or dual-write path without naming one authority during overlap or setting a concrete exit condition, causing two parallel worlds to calcify permanently.
    id: anti-slop.lifecycle.unbounded-dual-world-calcification
    name: Unbounded temporary paths calcifying into dual worlds
    severity: warn
applies_when: introducing a temporary workaround, rollout flag, compatibility bridge, or dual-write/dual-read migration where old and new paths must coexist during transition
id: anti-slop.lifecycle.bound-temporary-paths-and-dual-worlds
severity: warn
stage: lifecycle
tech_stack:
  - software-engineering
title: Bound Temporary Paths and Dual Worlds with an Exit Test
---

**Decision:** Whenever a temporary workaround, rollout switch, or dual-write/dual-read migration
requires two paths to coexist, declare one authoritative source during overlap, freeze new features
on the retiring path, and attach a concrete observable Exit Test so the bridge cannot calcify.

- **Name one authority during overlap:** State explicitly which system or schema is the source of
  truth while both paths run, how discrepancies are resolved, and when authority flips—never leave
  two paths silently competing as equals.
- **Freeze the retiring path:** Allow only critical bug fixes on the old path during transition; new
  capabilities land exclusively on the target path so migration debt stops growing while you
  migrate.
- **Attach a concrete Exit Test:** Record an observable condition—not a vague "clean up later"—that
  proves the bridge is ready for deletion (e.g., "100% backfill verified, zero legacy reads for 7
  days, and zero still-supported client versions requiring v1, with any remaining legacy-only
  versions past published end-of-support").

**Limits:** Distinct from `code-review.contracts.check-compatibility-and-migrations`, which audits
upgrade compatibility inside an existing PR diff; this Practice structures temporary overlap paths
as you author them. Permanent product modes (such as multi-tenant protocol support or long-term
public API versions with published deprecation windows) are contractual features, not temporary
bridges—design them as supported contracts instead. Stop once single overlap authority,
retiring-path feature freeze, and an observable Exit Test are explicitly recorded alongside the
temporary path.
