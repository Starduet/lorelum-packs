---
anti_patterns:
  - description: Updating content behind an old version or tag because the change looks minor breaks reproducible installs, while vague source claims prevent reviewers from separating documented facts from author synthesis.
    id: pack-creator.release.mutable-release-with-blurred-provenance
    name: Existing release rewritten as a correction
    severity: warn
applies_when: canonical Pack content or its release sources have changed and the maintainer must decide how to publish a reproducible version without rewriting an existing release or overstating where the guidance came from
id: pack-creator.release.preserve-versioned-content-and-provenance
severity: warn
stage: release
tech_stack:
  - lorelum-pack-authoring
title: Publish Changed Content as a Traceable New Version
---

## Guidance

**Decision:** Publish every post-release change to canonical Practice text or Pack resource bytes as
a new immutable version and ref, paired with provenance that separates source-explicit requirements
from author synthesis. Because wording shifts retrieval and resource-only edits change materialized
artifacts, mutating an existing tag breaks reproducible installs while vague citations mask
unverified synthesis.

- **Bump version and freeze one commit:** Never move an existing release tag or replace files behind
  a published version—even for wording-only or `references/`/`assets/`/`scripts/`-only updates.
  Update Registry metadata and release notes only once the new immutable release object is ready,
  explicitly stating whether the release modifies Practices, resource bytes, or both.
- **Keep provenance reviewable:** Record sources with enough precision for reviewers to distinguish
  governing requirements, recurring observed failures, and generalized author synthesis; never
  describe synthesis as measured behavioral effectiveness.

## Exceptions and boundaries

**Limits:** Unreleased drafts may be edited in place until a Registry release or immutable ref
promises reproducibility. Broken tags or accidentally exposed secrets require repository governance
and incident remediation—never retain harmful data for immutability. Provenance need not cite
routine sentences, only material claims and synthesis boundaries. A traceable versioned release
proves reproducibility only, never semantic quality or installability. Stop when version, commit,
ref, canonical files, resource tree, and provenance all identify the same reproducible artifact.
