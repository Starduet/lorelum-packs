---
anti_patterns:
  - description: Skipping a product plan on behavior-changing work—or inflating a small fix into a heavy multi-file ceremony over hypothetical edge cases, or splitting one coupled contract change into nominally small edits—either hides UX decisions until code review or drowns simple work in paperwork.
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

**Decision:** Gate changes honestly on external behavioral impact, scale artifact weight to the real
user goal (two core concepts—not five mandatory files), and skip formal planning completely for
small contract-preserving fixes.

- **Direct execution (no plan needed):** Bug fixes restoring an already-specified contract within an
  existing boundary, mechanical formatting, and typo/link/wording edits that change no requirement
  or scenario. Never inflate a small fix into a formal proposal over hypothetical edge cases.
- **Product-first formal change:** Any change to externally observable behavior, defaults, error
  semantics, cross-package/service contracts, startup/shutdown lifecycles, integrations,
  security/privacy guarantees, persisted state, packaging, or platform support. When uncertain,
  treat it as formal—never split one coupled contract decision into "small" edits to bypass
  planning.
- **Two lightweight core pieces (not five mandatory files):** Write a **product experience plan**
  (`product.md` or Product section, folding goal, scope, and non-goals into its opening—no separate
  `proposal.md`) plus the **behavioral spec delta** (inline for small/medium changes, or sibling
  file for multi-capability work). Add `design.md` only for non-obvious internal architecture
  trade-offs; use your normal PR checklist/tracker instead of `tasks.md`. For contract-preserving
  internal refactors (e.g., idle memory reclamation, validation consolidation), write a compact
  ~15–25 line product-impact note stating what stays unchanged instead of padding a full template.
  Copy [product plan template](resource:assets/product-plan-template.md) when you need a starter.

**Retrieval budget:** Pick only 1–3 follow-up Practices for the current phase via
`lore pack list product-first-spec` or one targeted `lore query`—never sweep all 14. Batch two reads
in one command (`lore get <id1>; lore get <id2>`).

**Limits:** When a repository mandates a specific change-directory schema or approval artifact for
regulated/breaking changes, follow that schema while still writing product expectations ahead of
technical design.
