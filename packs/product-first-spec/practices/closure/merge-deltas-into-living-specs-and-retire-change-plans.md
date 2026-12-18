---
anti_patterns:
  - description: Copying raw delta files with ADDED/MODIFIED/REMOVED headers into living capability specs, leaving empty shell files for retired capabilities, or letting dozens of completed change folders linger in active search paths causes future Agents to treat stale proposals as current system behavior.
    id: product-first-spec.closure.unmerged-deltas-or-polluted-spec-history
    name: Delta headers left in living specs or stale change plans left active
    severity: warn
applies_when: a planned change has passed real-path verification and is ready to close, and the author must merge its change-scoped spec deltas cleanly into the repository's long-lived capability specs and decide how to retire or isolate the temporary change plan without heavy archive tooling
id: product-first-spec.closure.merge-deltas-into-living-specs-and-retire-change-plans
severity: warn
stage: closure
tech_stack:
  - spec-driven-development
title: Merge Verified Deltas into Living Specs and Isolate Retired Change Plans
---

**Decision:** After real-path verification passes, merge verified deltas cleanly into long-lived
living capability specs (`specs/<capability>/spec.md` or equivalent) with zero delta headers left
behind, and retire or isolate the temporary change plan so historical proposals never pollute future
search.

- **Merge deltas cleanly into living specs:** Read both the verified delta and the target living
  spec first. Apply `ADDED` requirements into `## Requirements`, replace `MODIFIED` blocks with
  complete post-change statements while keeping untouched requirements intact, and delete `REMOVED`
  blocks. **Never leave `## ADDED / MODIFIED / REMOVED Requirements` headers in a living spec**—a
  living spec holds only a title, a substantive `## Purpose` (never `TBD`), and current
  `## Requirements`. If removals empty a capability intentionally, delete its spec file/directory
  instead of leaving an empty shell.
- **Retire or isolate temporary change plans (plain Git, no archive CLI):**
  - _Lightweight default:_ Delete the temporary change directory in the closing PR once living specs
    and user docs are updated—Git history and the PR body preserve provenance without cluttering the
    tree.
  - _If the repo keeps on-disk archives:_ Move completed folders into a separated archive path
    (e.g., `changes/archive/YYYY-MM-DD-<name>/`) excluded from default search/indexing.
- **Keep one behavioral authority:** Living specs (backed by code and tests) define current truth;
  archived plans are provenance only and never override living specs. See
  [behavioral spec template](resource:assets/behavioral-spec-template.md) for living vs. delta
  formats.

**Limits:** If a change is abandoned unshipped, delete or mark its temporary folder abandoned
without touching living specs. Never merge unverified deltas before real-path verification passes.
Updating published user docs is a separate closure step.
