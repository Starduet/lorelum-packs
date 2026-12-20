---
anti_patterns:
  - description: Spending 0-to-1 design effort on speculative internal frameworks while leaving persisted schemas, state transitions, and external APIs sloppy—or shipping prototype shortcuts and hardcoded fixtures on the main runtime path.
    id: anti-slop.evolution.sloppy-boundaries-or-speculative-internals
    name: Sloppy durable boundaries or speculative internal frameworks
    severity: warn
applies_when: building greenfield 0-to-1 code and deciding where to invest strict structural rigor versus keeping internal implementation flat and replaceable, or cleaning up prototype shortcuts before shipping
id: anti-slop.evolution.anchor-greenfield-on-durable-boundaries
severity: warn
stage: evolution
tech_stack:
  - software-engineering
title: Anchor Greenfield Code on Durable Boundaries and Flat Internals
---

**Decision:** In 0->1 greenfield code, invest strict structural rigor in hard-to-reverse boundaries
(data model, state transitions, external contracts), keep internal implementation flat and easy to
delete, and strip prototype shortcuts and hardcoded fixtures out of the main execution path before
shipping.

- **Lock down hard-to-reverse boundaries first:** Spend design care on persisted schemas,
  identifier/ownership invariants, legal state transitions, and external API/event contracts—these
  outlive the first implementation and resist later repair.
- **Keep internal code flat and replaceable:** Prefer direct modules, plain functions, and simple
  data flow over speculative plugin hooks, multi-tier service hierarchies, or generic internal
  frameworks before real variation exists.
- **Keep prototype shortcuts off the main path:** Isolate seed data, mock stubs, and hardcoded demo
  switches behind explicit dev/test entry points and strip them from production paths before the
  first real users arrive.

**Limits:** Distinct from `agentic-coding.implementation.choose-smallest-sufficient-design`, which
compares competing end-to-end candidate designs for a single task; this Practice allocates rigor
between durable boundaries and disposable internals during 0->1 creation. Do not delay shipping a
throwaway spike to polish schemas if the entire spike is explicitly marked non-shipping and excluded
from production branches; once a prototype becomes production code, tighten its durable boundaries
immediately. Stop once durable boundaries are explicit, internals remain flat without speculative
frameworks, and no prototype shortcut sits on the main path.
