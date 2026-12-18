---
anti_patterns:
  - description: Asking users factual questions verifiable in the codebase, debating internal schemas before resolving blocking product scope, or treating clarifying answers as permission to edit code wastes turns and locks in premature assumptions.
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

**Decision:** Ground exploration in current living specs and real code before asking questions,
resolve blocking product decisions in dependency order, and keep thinking strictly separate from
code or artifact writes.

- **Read current truth first:** Inspect existing living capability specs (`specs/` or equivalent),
  relevant source code, nearby callers/tests, and active config first—excluding historical archives
  unless tracing past provenance. Never ask the user facts verifiable on disk, and never defer basic
  discovery to a later "explore codebase" task.
- **Clarify in dependency order:** Resolve user outcome, scope, and external constraints before
  discussing API shapes, storage engines, or internal abstractions. Explain which downstream choice
  each question unlocks, and offer a grounded recommendation with trade-offs when codebase evidence
  supports one.
- **Do not treat Q&A as write permission:** Distinguish confirmed decisions, proposed defaults, and
  open questions. Answering a clarifying question during discovery is not implicit permission to
  edit code or scaffold change files; confirm scope first, and offer a lightweight product plan +
  spec delta before coding when the change alters external behavior.

**Limits:** When the user gives an explicit, unambiguous implementation task inside an existing
contract, skip exploratory interviews—verify relevant files and execute directly. Read-only file
inspection and search never require confirmation; hold back only code or persistent artifact writes
during discovery or design alignment.
