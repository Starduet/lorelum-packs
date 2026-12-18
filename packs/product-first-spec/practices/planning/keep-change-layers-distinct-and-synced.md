---
anti_patterns:
  - description: Mixing user walkthroughs, verifiable contract clauses, and internal architecture trade-offs into the wrong layer—or updating only design notes after a field, flag, or status code changes mid-work—turns an active change into contradictory sources of truth; mutating an existing plan when its core intent changes hides scope drift.
    id: product-first-spec.planning.blurred-or-drifted-change-layers
    name: Blurred planning layers, one-way drift, or mutated intent
    severity: warn
applies_when: an active change has multiple planning layers (product experience, behavioral spec delta, and any optional technical design notes—as separate files or sections of one change doc) and the author must divide ownership, synchronize sibling layers bidirectionally after a mid-work decision changes, or decide whether to revise the current change versus starting a fresh one
id: product-first-spec.planning.keep-change-layers-distinct-and-synced
severity: warn
stage: planning
tech_stack:
  - spec-driven-development
title: Keep Active Product, Spec, and Design Layers Distinct and Bidirectionally Synced
---

**Decision:** Give product experience, behavioral contract, and optional technical design distinct
ownership (as files or top-level sections), propagate every mid-work change bidirectionally across
sibling layers in the same pass, and start a fresh change when core user intent pivots.

- **One owning layer per statement:**
  - _Product experience (`product.md` or Product section):_ user goal, end-to-end journeys, verbatim
    output examples, distinct situations, realistic failures/recovery, defaults, consent, unchanged
    contracts, and non-goals.
  - _Behavioral contract (spec delta or Contract section):_ verifiable externally observable
    obligations and scenarios—no motivation essays or implementation steps.
  - _Technical design (`design.md` or Design section, optional):_ internal architecture, data
    structures, trade-offs, and evidence.
- **Reconcile bidirectionally, not one-way:** Build order is a reading order, not a waterfall.
  Whenever review or coding alters a flag, field name, status code, error, or workflow step,
  propagate it **backward** into the product plan and spec delta as well as forward into design
  notes in the same edit pass before writing further code.
- **Revise vs. start fresh:** Fold detail refinements and contradiction fixes into the active
  change. If the revision changes the **core user intent** (e.g., pivoting from a read-only
  diagnostic view to an automatic background migrator), stop mutating the old plan and open a fresh
  change.

**Limits:** Small and medium formal changes work well as one Markdown document with separate
`Product`, `Contract Delta`, and optional `Design` headings—separation of concerns matters, not file
count. Keeping unshipped plans out of published user docs is a separate closure boundary.
