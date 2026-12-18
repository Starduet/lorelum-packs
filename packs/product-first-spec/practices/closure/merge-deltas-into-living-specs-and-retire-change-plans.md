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

## When to apply

Apply this Practice at closure—only **after** real-path verification has passed—when updating the
repository's long-lived living capability specs (`specs/<capability>/spec.md` or equivalent) and
cleaning up the temporary active change plan (`product.md`, delta spec, optional design notes). This
replaces heavy spec-CLI `sync` and `archive` rituals with plain file edits and Git.

## Guidance

1. **Merge verified deltas intelligently into living capability specs:**
   - Read both the change's verified delta and the target living capability spec before editing.
   - Apply `ADDED` requirements into `## Requirements`, replace `MODIFIED` requirements with their
     complete post-change statements while preserving untouched requirements and scenarios in their
     existing order, and remove `REMOVED` requirement blocks cleanly.
   - **Never copy raw delta headers (`## ADDED / MODIFIED / REMOVED Requirements`) into a living
     spec.** After merging, a living spec contains only a title, `## Purpose`, and a single
     `## Requirements` section describing what the system does _today_.
   - **Retire empty capabilities cleanly:** If removing requirements leaves zero requirements in a
     capability spec and retirement is intentional, delete that capability spec file (and its empty
     directory) rather than leaving an empty `## Requirements` shell.
   - For a brand-new capability, create its living spec with a substantive `## Purpose` copied from
     the change's purpose statement—never leave a `TBD` placeholder.
2. **Retire or isolate the temporary change plan so history cannot mislead future work:**
   - **Preferred lightweight default:** Delete the temporary change directory in the closing PR once
     living specs and user docs are updated—Git commit history and the PR body preserve full
     provenance without cluttering the working tree.
   - **When a repository explicitly keeps an on-disk archive:** Move the completed change folder
     into a clearly separated archive directory (such as `changes/archive/YYYY-MM-DD-<name>/`) and
     exclude that directory from default codebase search/indexing so Agents never treat superseded
     designs or old plans as current behavior.
3. **Preserve a single behavioral authority:** Current living specs (verified against code and
   tests) define current system truth; historical plans and archived changes are provenance only and
   never override living specs during normal development.

Stop when every modified capability's living spec reflects only the verified current contract with
zero delta headers left behind, and the completed temporary change plan is either deleted (in Git
history) or isolated outside ordinary code exploration. For both living-spec and change-delta
structures, see the [behavioral spec template](resource:assets/behavioral-spec-template.md).

## Anti-pattern

Over three months, a team closes 25 spec-driven features without cleaning up active change folders
and pastes `## ADDED Requirements` blocks straight into `specs/auth/spec.md`. Later, an Agent fixing
a login bug searches the repository, reads an old unarchived change folder whose design was later
superseded, and re-implements a retired session cookie format because nothing distinguished active
truth from historical proposals.

## Why

Living capability specs work only when they stay clean, current, and unmistakable as the single
behavioral authority. Leaving delta syntax inside living specs turns them into unreadable
changelogs, while letting completed change folders pile up in default search paths actively poisons
future human and Agent exploration.

## Exceptions and boundaries

If a change was intentionally abandoned without shipping, delete or mark its temporary folder
abandoned without touching living specs. Do not merge unverified delta specs prematurely—if a change
has not yet passed real-path verification, keep the delta in the active change workspace until
verification closes. Updating published user-facing guides and maintainer docs is handled
separately.

## Example

After a billing-webhook change passes staging verification, the author updates
`specs/webhooks/spec.md`: adds the new `https://` validation requirement under `## Requirements`,
deletes the retired `http://` registration block, verifies no `ADDED`/`REMOVED` headings remain and
all untouched delivery-retry scenarios stay intact, and deletes the temporary
`changes/https-only-webhooks/` directory in the same closing PR (linking the PR description for
historical context). Future contributors opening `specs/webhooks/spec.md` see only the clean current
contract.
