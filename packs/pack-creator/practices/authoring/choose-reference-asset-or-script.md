---
anti_patterns:
  - description: Calling every supplementary file a reference obscures whether a reader should read it, copy it, or explicitly execute it; treating a script as an installation hook silently turns a Pack file into authority it does not have.
    id: pack-creator.authoring.resource-kind-hides-consumption-boundary
    name: Resource kind hides how it is consumed
    severity: warn
applies_when: an author has decided to include Pack-native supplementary material and must choose whether it is a reference, an asset, or a script while preserving predictable Agent behavior and no automatic execution
id: pack-creator.authoring.choose-reference-asset-or-script
severity: warn
stage: authoring
tech_stack:
  - lorelum-pack-authoring
title: Choose a Resource Kind by the Reader's Next Action
---

## Guidance

**Decision:** Place each supplementary Pack file into `references/`, `assets/`, or `scripts/`
according to the reader's next action—read on demand, copy before editing, or explicitly run when
authorized. Matching the directory to the consumption action establishes safe defaults without
per-file descriptors, avoiding wasted context loading and accidental execution assumptions.

- **`references/` (read on demand):** Store long policies, field tables, evidence notes,
  compatibility matrices, or runbooks that readers consult only after the immediate decision
  requires extra detail.
- **`assets/` (copy before editing):** Store report outlines, checklists, config skeletons, or
  starter files, and instruct readers to copy them into the target workspace before editing rather
  than mutating installed Pack files.
- **`scripts/` (explicitly run when authorized):** Store repeated, deterministic diagnostics,
  checks, or conversions; state in the linking Practice when it helps, its inputs and expected
  output, and any stop condition. Keep scripts self-contained and inspectable—installation must
  never install dependencies, read credentials, contact services, or auto-execute scripts.
- **Keep resources minimal and bounded:** For a bounded review inventory, an author may explicitly
  run the [resource inventory helper](resource:scripts/inspect-resources.py) with the Pack root as
  its only input (it prints JSON file paths and does not replace `lore validate`; run only when the
  current task authorizes that inspection).

## Exceptions and boundaries

**Limits:** Choose the directory by next action, not file extension—a static JSON file belongs in
`references/` when read as evidence or `assets/` when copied into output; assets may be binary and
scripts may include unlinked helper files. Placing a file in `scripts/` does not make it trusted,
sandboxed, or portable, and `lore validate` checks structure without running scripts. Stop when a
reader can infer one safe next action from the directory and link text alone.
