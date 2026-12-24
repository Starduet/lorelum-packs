---
anti_patterns:
  - description: Yielding to stale `openspec/` folders or five-file templates (`proposal.md`, `specs/`, `design.md`, `tasks.md`), skipping concrete behavior alignment on user-visible work, or inflating a small contract-preserving fix into heavy paperwork hides UX decisions behind technical ceremony.
    id: product-first-spec.planning.mismatched-change-gate-or-artifact-ceremony
    name: Heavy spec ceremony, OpenSpec hijack, or skipped behavior gate
    severity: warn
applies_when: deciding whether a task can go straight to code or needs a lightweight Behavior Brief first, resisting five-file OpenSpec or heavy RFC ceremony in existing or legacy repositories, and sizing planning artifacts to the real user goal
id: product-first-spec.planning.decide-spec-and-product-plan-gate
severity: warn
stage: planning
tech_stack:
  - spec-driven-development
title: Gate Behavior Changes with One Lightweight Brief and Resist Heavy Spec Ceremony
---

**Decision:** Gate work on external behavioral impact, enforce a strict authority order against
unrequested five-file spec ceremony, and lock concrete external behavior in one lightweight
**Behavior Brief** before design, tasks, or code.

- **Authority & anti-ceremony:** On conflicts, follow: **current user authorization > observed
  code/runtime and active contracts > stale `openspec/` folders, old templates, or archives**. Never
  promote unrequested five-file spec scaffolds (`proposal.md`, `specs/`, `design.md`, `tasks.md`)
  into mandatory ceremony—use them only when requested by the user or enforced by CI (note any
  skipped repo-documented scaffold so the user can opt in; keep genuine security/compliance
  approvals intact).
- **Three-tier scale (single artifact, zero folder ceremony):**
  - _Direct execution (0 docs, terminal gate):_ Contract-preserving bug fixes, formatting, or
    wording edits. Execute directly and skip the checklist below; never inflate small fixes over
    hypothetical edge cases.
  - _Focused / Brownfield Brief (15–35 lines, legacy default):_ Changes to observable behavior,
    defaults, errors, contracts, lifecycles, persistence, security/privacy, or platform support. Put
    it inline in the reply, PR body, or one temp file—never backfill full specs for a legacy module.
  - _Full Behavior Brief (0→1 or multi-situation):_ Expand the same brief with distinct situations,
    defaults/consent/ownership, and `WHEN`/`THEN` checks. See
    [behavior brief starter](resource:assets/behavior-brief-starter.md).
- **Five questions required for any Behavior Brief (before design, tasks, or code):**
  1. On existing systems, what is `Observed` on the real entry chain and **frozen unchanged**? (For
     0→1 capabilities, note `Observed: none`.)
  2. What are concrete **Before → After** (or `Proposed` for 0→1) inputs and verbatim outputs/state
     changes (no vague adjectives)?
  3. For 1–3 realistic failures: visible outcome, intact authoritative data/state, and actionable
     next step (or none for isolated auxiliary faults)?
  4. Which mechanisms serve `Required` paths, and what is `Deferred` with reopening evidence?
  5. What is the **realest reachable verification path**? (Pair architecture with technical design
     and legacy seam isolation with `anti-slop`.)
- **Look-alike trap (for Behavior Brief work):** A `proposal.md` or `design.md` listing background,
  modules, and tasks does **not** pass; without verbatim outputs, failure recovery, and (on existing
  systems) frozen boundaries, do not start design or coding. Never silently narrow agreed behavior
  mid-coding.

**Retrieval budget:** Read 1–3 follow-up Practices per phase via `lore pack list product-first-spec`
or one focused `lore query`—never sweep all 13. Run each `lore get <id>` standalone (in parallel
where supported).

**Limits:** When uncertain if a change crosses an external contract, open a Focused Brief—never
split one coupled contract change into small edits to bypass alignment.
