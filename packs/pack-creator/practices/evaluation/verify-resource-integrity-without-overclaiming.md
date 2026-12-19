---
anti_patterns:
  - description: Treating a valid resource directory or a successful local script invocation as proof that a released Pack materializes the same bytes, that the link routes the right decision, or that an Agent will use the material correctly conflates separate evidence layers.
    id: pack-creator.evaluation.resource-structure-as-end-to-end-proof
    name: Resource structure reported as end-to-end behavior
    severity: warn
applies_when: a Pack adds or changes references, assets, scripts, or resource links and the author must decide what validation, installation, retrieval, and Agent evidence is needed before describing those materials as ready
id: pack-creator.evaluation.verify-resource-integrity-without-overclaiming
severity: warn
stage: evaluation
tech_stack:
  - lorelum-pack-authoring
title: Verify Resource Integrity as Its Own Evidence Chain
---

## Guidance

**Decision:** Verify Pack-native resources through separate, explicit checks—structure,
installed-artifact bytes, routing clarity, authorized script runs, retrieval, and downstream
use—never conflating local validation or one script run with end-to-end readiness. Resources must
both survive remote materialization intact and be routed at the right decision moment.

- **Check structure first:** Run `lore validate` and record the Pack revision and diagnostics; this
  verifies allowed resource paths and declared `resource:` links without executing scripts or
  checking their logic.
- **Verify materialized bytes on release candidates:** Install via the supported Registry path into
  an isolated Store, fetch the linked Practice, resolve a representative reference or asset from its
  returned source root, and record the version, ref, target path, and observed bytes or digest.
- **Keep script execution and routing review separate:** Run a script only in a separately
  authorized task with stated inputs and expected output. Independently review whether the Practice
  still settles the immediate decision alone and points to the resource at the right moment;
  evaluate retrieval selection and Agent usage separately. Record actual observations using the
  [resource review checklist](resource:assets/resource-review-checklist.md).

## Exceptions and boundaries

**Limits:** Unlinked helper files can be structurally valid, and binary assets may be verified by
size or digest rather than rendered as text. A clean install never proves a script works, and a
local script run never proves a release artifact preserves it—never execute scripts merely to tick a
release box. Stop when every claim specifies whether it covers structure, installation, content
review, retrieval, script execution, or Agent behavior.
