---
anti_patterns:
  - description: Skipping a product plan on behavior-changing work—or conversely inflating a small fix into a heavy multi-file ceremony because of hypothetical edge cases, or splitting one coupled contract change into nominally small edits—either hides UX decisions until code review or drowns simple work in paperwork.
    id: product-first-spec.planning.mismatched-change-gate-or-artifact-ceremony
    name: Wrong change gate or heavy multi-file ceremony
    severity: warn
applies_when: deciding whether a proposed change can go straight to code as a small contract-preserving fix or requires a product experience plan and behavioral spec first, and deciding how lightweight the planning artifacts should be
id: product-first-spec.planning.decide-spec-and-product-plan-gate
severity: warn
stage: planning
tech_stack:
  - spec-driven-development
title: Gate Behavior-Changing Work and Scale Artifact Weight to the User Goal
---

## When to apply

Before drafting technical design or editing code, decide whether the change alters any externally
observable promise—and choose the lightest artifact weight that makes that change reviewable. Small
contract-preserving bug fixes and pure documentation typos skip formal planning completely.

## Guidance

1. **Apply the behavior-change gate honestly:**
   - **Direct execution (no change plan needed):** Bug fixes that restore an already-specified
     contract within an existing boundary, mechanical formatting, and doc/spec corrections that fix
     typos, links, or wording without changing a requirement or scenario.
   - **Product-first formal change:** Any change to externally observable behavior, defaults, error
     semantics, cross-package or service contracts, startup/shutdown lifecycles, external
     integrations, security/privacy guarantees, persisted state, release packaging, or platform
     support. When uncertain, treat it as formal—never split one coupled contract decision into
     several nominally "small" edits to bypass planning.
2. **Apply the gate to the real user goal, not imagined edge cases:** A hypothetical rare failure
   does not justify inflating a small fix into a formal proposal, adding extra state, or writing new
   safeguards.
3. **Keep planning artifacts lightweight—two core pieces, not five mandatory files:**
   - Require only a **product experience plan** (`product.md` or equivalent, folding user goal,
     scope, and non-goals into its opening so no separate `proposal.md` is needed) plus the
     **behavioral spec change** (inline in the same file for compact changes, or alongside it for
     larger multi-capability work).
   - Write a short technical design note (`design.md`) only when non-obvious internal architecture
     trade-offs exist; rely on your normal task tracker or PR checklist instead of maintaining a
     separate `tasks.md` file.
   - For contract-preserving internal refactors (such as memory reclamation or validation
     consolidation), use a compact ~15–25 line product-impact note stating what user behavior and
     contracts stay unchanged rather than padding a full feature template.

Stop when the change is cleanly classified and queued with the lightest sufficient product plan and
spec delta—or cleared for direct implementation. Copy the
[product plan template](resource:assets/product-plan-template.md) (which includes both full and
compact variants) into your workspace before editing when you need a starter.

## Anti-pattern

Two opposite mistakes happen around the same gate. In one team, an engineer adds an automatic CLI
update checker by filling in technical specs and tasks without writing a product plan; during code
review, maintainers clash over `stdout` vs `stderr`, `--json` fields, and offline behavior, forcing
late rework. In another team, a developer fixing a one-line parsing bug imagines three rare
filesystem corruption scenarios and opens a five-file proposal (`proposal.md`, `product.md`,
`spec.md`, `design.md`, `tasks.md`) that stalls a 10-line fix for days.

## Why

Skipping product expectations on behavior-changing work creates two failures at once: authors and
Agents speculate in a vacuum without a product boundary while hiding real UX choices until code
review. Conversely, forcing heavy five-file ceremonies onto small fixes or contract-preserving
refactors trains teams to bypass planning altogether or leave half-finished change folders piled up
in the repository.

## Exceptions and boundaries

When a repository explicitly mandates a specific change-directory schema or approval artifact for
regulated or breaking changes, follow that repository's rule while still keeping product
expectations ahead of technical design. This Practice decides whether formal planning applies and
how heavy it should be; keeping active layers distinct and synchronized once open is a separate
decision.

## Example

A platform team plans to reclaim idle local-model memory after ten minutes of inactivity. No new CLI
flag or HTTP parameter is added, so it first looks like a routine internal refactor. Because idle
eviction changes daemon lifecycle and first-request latency after a pause, the author opens a formal
change—without splitting it into "small" PRs—and writes a concise 20-line compact product note
confirming that existing query endpoints, JSON response shapes, and loading-state hints stay
identical, paired with a brief spec delta for unload/reload behavior. No separate `proposal.md` or
`tasks.md` is created, and reviewers align in minutes.
