---
anti_patterns:
  - description: The author copies every parent Pack into a child directory to change one Practice, or disables inheritance because a child needs one override, causing valid parent guidance and lower-priority fallbacks to disappear.
    id: pack-creator.design.child-layer-copies-or-hides-parent
    name: Child layer copies or hides its parent
    severity: warn
applies_when: a repository has parent and child directories with .lorelum layers, and the author must decide which Practices and configuration fields the child should inherit, override, or isolate
id: pack-creator.design.compose-inherited-project-layers
severity: warn
stage: design
tech_stack:
  - lorelum-pack-authoring
title: Compose Project Layers as Incremental Overlays
---

## Guidance

**Decision:** Keep shared repository guidance in the nearest parent `.lorelum` layer and place only
child-specific Packs or same-ID Practice overrides in child layers. Replacing only what differs
preserves active parent guidance, makes local exceptions visible, and avoids duplicated files that
drift during routine edits.

- **Rely on parent-to-child folding:** Lorelum merges layers from parent to child—a same-ID child
  Practice wins, while unreplaced parent Practices remain active. A same-name child Pack overlays
  individual Practices rather than replacing the entire parent Pack.
- **Let omitted config fields inherit:** Set `packs.<name>.enabled` or `priority` only for an
  explicit Pack-level rule, and use `base: none` only when a child must exclude the selected user
  Store.
- **Reserve `inherit: false` for true isolation:** Disabling inheritance drops every parent layer,
  not just one parent Practice.
- **Record and verify winners:** Note which file should win for every same-ID override and verify
  activation from the child directory.

## Exceptions and boundaries

**Limits:** Use `inherit: false` for a vendored, regulated, or intentionally independent subtree
that parent rules must not affect. Explicit `priority` may order two genuinely valid sources, but
must not mask unclear or duplicate Practice IDs. This Practice does not alter the user Store's own
installed-Pack conflict rules. Stop when the child layer holds only its specific deltas, unaffected
parent Practices stay active, and every active winner is explainable.
