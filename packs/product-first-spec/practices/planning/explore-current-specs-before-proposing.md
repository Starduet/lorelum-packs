---
anti_patterns:
  - description: Asking users factual questions you could verify in the codebase, debating internal schemas before resolving blocking product scope, or treating discussion and clarifying answers as permission to start editing code wastes turns and locks in premature assumptions.
    id: product-first-spec.planning.speculative-interview-or-premature-edits
    name: Ungrounded discovery or edits started during exploration
    severity: warn
applies_when: exploring an open-ended feature idea, diagnosing a messy existing workflow, or clarifying requirements with a user before opening a formal change plan or editing code
id: product-first-spec.planning.explore-current-specs-before-proposing
severity: warn
stage: planning
tech_stack:
  - spec-driven-development
title: Explore Current Living Specs and Code Before Framing a Change
---

## When to apply

Use this Practice when a request is still taking shape—the problem space is open, trade-offs are
unsettled, or you need to align with the user before writing a product plan, spec, or code.
Exploration is thinking time, not implementation time.

## Guidance

1. **Ground yourself in current truth before asking questions:** Inspect the repository's existing
   living capability specs (`specs/` or equivalent), relevant source code, nearby tests, and active
   configuration first—excluding historical archives unless specifically tracing past provenance.
   Never ask the user to repeat facts you can verify directly, and never defer basic discovery to
   vague "explore the codebase" tasks later.
2. **Resolve blocking decisions in dependency order:** Clarify user outcome, scope, and external
   constraints before discussing API shapes, storage engines, or internal abstractions. Ask focused
   questions explaining which downstream choice each answer unlocks, and offer a grounded
   recommendation with trade-offs when evidence supports one.
3. **Keep a clear line between thinking and writing:** Separate confirmed decisions from proposed
   defaults and open questions in the conversation. Answering a clarifying question or agreeing on a
   trade-off during exploration is NOT implicit permission to edit code or scaffold change
   files—confirm scope before the first write when the user asked only to explore or align. When
   suggesting next steps for a behavior-changing feature, offer to write a lightweight product plan
   and spec delta before coding rather than jumping straight from Q&A into implementation.

Stop when the user has enough clarity to either open a concrete product plan, keep thinking, or walk
away—without forcing a proposal or premature implementation.

## Anti-pattern

A developer says "our export workflow feels fragile and slow; let's think through improving it."
Without reading the existing `export` capability spec or checking whether exports already stream to
disk, the assistant immediately asks six generic questions about cloud object storage, retries, and
pagination formats—then, as soon as the user answers one question about CSV size, begins refactoring
three source files without ever confirming scope or agreeing on the target user behavior.

## Why

Asking ungrounded questions wastes the user's time and misses real constraints already settled in
living specs and code. Blending exploration into immediate code edits turns tentative thoughts into
unreviewed diffs before anyone agrees on what problem is actually being solved.

## Exceptions and boundaries

When the user has already given an explicit, unambiguous implementation task within an existing
contract, do not force an exploratory interview—verify the relevant files and execute directly.
Reading files, searching code, and running read-only inspections never need confirmation; only hold
back code or persistent artifact writes while the user is explicitly in discovery or
design-alignment mode.

## Example

A maintainer says "we might need shared team presets across devices, let's think about it." Before
asking anything, the assistant reads the living `user-settings` spec and storage module, confirming
the tool currently runs as a single-user local SQLite CLI with no remote service. It summarizes that
finding in two lines and asks one blocking question: _"Are presets meant to sync live across
devices, or just be importable/exportable as a checked-in project file? If file-based sharing covers
your goal, we keep the tool local-only with zero backend to operate."_ Once the user confirms
file-based sharing, the assistant asks whether to draft a product plan—without touching code until
invited.
