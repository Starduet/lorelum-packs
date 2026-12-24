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
heavy five-file spec ceremony, and lock concrete external behavior in one lightweight **Behavior
Brief** before design, task lists, or code.

- **Authority & anti-ceremony:** When sources conflict, follow: **current user authorization >
  observed code/runtime and active contracts > stale `openspec/` folders, old RFC templates, or
  archived plans**. Never silently promote a detailed five-file template (`proposal.md`, `specs/`,
  `design.md`, `tasks.md`) into mandatory ceremony just because it exists in the repo or skills—use
  multi-file schemas only when explicitly requested by the user or required by CI.
- **Three-tier scale (single artifact, zero folder ceremony):**
  - _Direct execution (0 docs, terminal gate):_ Contract-preserving bug fixes, formatting, or
    wording edits changing no observable behavior. Execute directly and skip the brief checklist
    below; never inflate small fixes over hypothetical edge cases.
  - _Focused / Brownfield Brief (15–35 lines, legacy default):_ Any change to observable behavior,
    defaults, errors, cross-boundary contracts, lifecycles, persistence, security/privacy, or
    platform support. Write inline in the reply, PR body, or one temp Markdown file—never backfill
    full specs for an entire legacy module.
  - _Full Behavior Brief (0→1 or multi-situation changes):_ Expand the same brief with distinct user
    situations, defaults/consent/ownership, and plain `WHEN`/`THEN` checks. See
    [behavior brief starter](resource:assets/behavior-brief-starter.md).
- **Five questions required for any Behavior Brief change (before design, tasks, or code):**
  1. What is the `Observed` behavior on the real entry-point chain, and which legacy behaviors are
     **frozen unchanged**?
  2. What are concrete **Before → After** inputs and verbatim outputs/state changes (no vague
     adjectives)?
  3. For 1–3 realistic failures, what is the visible outcome, how do authoritative data and working
     state stay intact, and what is the single actionable next step?
  4. Which mechanisms trace to `Required` paths, and what adjacent ideas are `Deferred` with
     reopening evidence?
  5. What is the **realest reachable verification path** before closure? (Pair complex internal
     architecture with technical design and legacy seam isolation with `anti-slop`.)
- **Look-alike trap (for Behavior Brief work):** A `proposal.md` or `design.md` listing background,
  touched modules, and tasks does **not** pass this gate; without verbatim outputs, frozen legacy
  boundaries, and failure recovery, do not start design or coding. Never silently narrow agreed
  behavior mid-coding.

**Retrieval budget:** Read 1–3 follow-up Practices per phase via `lore pack list product-first-spec`
or one focused `lore query`—never sweep all 13. Run each `lore get <id>` standalone (in parallel
where supported).

**Limits:** When uncertain whether a change crosses an external contract boundary, open a Focused
Brief—never split one coupled contract decision into nominally small edits to bypass alignment.
