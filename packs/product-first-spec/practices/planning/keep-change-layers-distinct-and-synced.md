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

## When to apply

Use this Practice throughout an active formal change—when organizing content across its planning
layers (whether stored as separate files such as `product.md`, a spec delta, and an optional
`design.md`, or as distinct top-level sections inside one lean Markdown change doc), whenever a
review or coding discovery alters a flag, field, status code, or workflow step, or when a revision
shifts what the change is fundamentally trying to accomplish.

## Guidance

1. **Give each kind of statement one owning layer (without forcing unnecessary files):**
   - **Product experience (`product.md` or Product section):** User goal, end-to-end journeys,
     verbatim output examples, distinct supported situations, realistic failures and recovery,
     defaults, consent, unchanged contracts, and non-goals.
   - **Behavioral contract (spec delta or Contract section):** Verifiable externally observable
     obligations and scenarios—the binding behavioral authority. Exclude user essays, motivation
     prose, and implementation steps.
   - **Technical design (`design.md` or Design section, only when needed):** Internal architecture
     choices, data structures, trade-offs, and supporting evidence.
2. **Reconcile bidirectionally whenever a decision changes:** Build order is a reading order, not a
   one-way waterfall. If a design trade-off or implementation finding changes an HTTP status code,
   CLI flag, response field, or edge behavior, propagate that update **backward** into the product
   plan and spec delta—as well as forward into any design notes—in the same edit pass before writing
   further code.
3. **Update vs. start fresh when intent changes:** Revising details, fixing contradictions, or
   folding in a refined boundary belongs in the active change. If the requested revision changes the
   change's **core user intent** (for example, pivoting from a read-only diagnostic view to an
   automatic background migrator), stop mutating the old plan and start a fresh change with a clear
   scope instead.

Stop when every fact lives in its owning layer, all active layers describe the exact same behavior
without contradiction, and the change still matches its original intent.

## Anti-pattern

Midway through implementing a billing-webhook endpoint, a developer realizes `webhook_url` conflicts
with an existing query parameter and renames it to `callback_url` in `design.md` and the PR
checklist, also changing the duplicate-registration status from `400` to `409`. Treating
`product.md` and the spec delta as "already finished," the developer leaves the old field name and
`400` JSON examples untouched. Reviewers approve code against the checklist, while QA and SDK
maintainers test against `product.md` and file defects against the shipped API.

## Why

Product narrative, testable contract, and internal design serve three different decisions. Letting
downstream edits drift from upstream product and spec layers leaves the change contradicting itself;
stretching an existing change across a pivoted intent breaks traceability for reviewers and leaves
stale assumptions buried in earlier sections.

## Exceptions and boundaries

Small or medium formal changes work well as a single Markdown document with separate `Product`,
`Contract Delta`, and optional `Design` headings rather than multiple files—the separation of
concerns matters, not the file count. Keeping unshipped active change plans out of published user
documentation is a separate closure boundary.

## Example

During review of a workspace-configuration diagnostics change, the initial draft mixed
database-index trade-offs inside the behavioral spec and listed binding error codes only in design
notes; maintainers also decided that a missing optional config file should emit a structured warning
with exit code `0` instead of failing. Before coding, the author moves the index trade-offs into the
optional design section, updates the failure table and JSON snippet in the product plan, and
rewrites the `THEN` clause in the spec delta in one pass—so every layer tells the exact same story.
