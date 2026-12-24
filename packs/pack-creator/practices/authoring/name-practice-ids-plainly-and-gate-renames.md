---
anti_patterns:
  - description: Coining abstract slogans for Practice IDs (such as `committed-set-from-concerns` or `authoritative-baseline`), stuffing long `applies_when` clauses into a slug until it steals neighboring queries, or batch-renaming published IDs without regression checks and anchor-word preservation.
    id: pack-creator.authoring.opaque-or-ungated-practice-ids
    name: Opaque slogans, magnet slugs, or ungated renames
    severity: warn
applies_when: an author is naming a new Practice ID (`<pack>.<topic>.<slug>`) or considering renaming an existing Practice ID, especially for an official or shared Pack that readers may select from ID-only query views
id: pack-creator.authoring.name-practice-ids-plainly-and-gate-renames
severity: warn
stage: authoring
tech_stack:
  - lorelum-pack-authoring
title: Name Practice IDs Plainly and Gate Renames
---

## Guidance

**Decision:** Name each Practice ID (`<pack>.<topic>.<slug>`) with the concrete action and object
that trigger the rule, keep the slug concise so it does not steal neighboring queries, and treat
renaming any published ID as a small-batch, regression-gated change. Official Packs hold ID
readability as a review baseline so readers who enable ID-only query views can choose `lore get`
targets reliably without opening every candidate.

- **Name concrete action and object:** Use plain words a practitioner recognizes in the slug instead
  of internal shorthand or abstract slogans (avoid phrases like `committed-set-from-concerns` or
  `authoritative-baseline`).
- **Keep slugs restrained:** Do not cram a full `applies_when` condition list into the slug to
  compensate for `id-only` output. Overlong slugs accumulate overlapping keywords and act as
  cross-Practice magnets that steal picks from clear neighbors.
- **Preserve anchors and gate renames:** When revising an existing ID, keep established core anchor
  words that already route queries (such as `scope` or `handoff`). Test each rename alone or in a
  small batch against positive, nearest-neighbor, and ID-only selection baselines across models, and
  keep only changes with net positive gain and no regression on clear or unchanged neighbors.
- **Complete migration cleanly:** When a rename passes its gate, update the canonical path,
  frontmatter `id`, in-Pack references, `README.md`, `SOURCES.md`, `i18n/`, and `fixtures/`, then
  bump the Pack version with an explicit old-ID to new-ID mapping.

## Exceptions and boundaries

**Limits:** Pure ID-only discriminability is a review baseline for official Packs, not a mandatory
gate for private, repository-local, or third-party Packs whose users rely on the default summary
view (`practiceId` plus `appliesWhen`). Never bulk-rename dozens of published IDs in one ungated
sweep; a rename breaks external `lore get` references and must earn its churn with measured
cross-model ID-only gain. Stop when a cold reader can distinguish the Practice from its closest
neighbors by ID alone without inflating slug length or breaking existing routing.
