---
anti_patterns:
  - description: Adding hollow passthrough service/interface wrappers that only forward calls, or chopping linear logic into tiny single-use micro-helpers purely to make functions look short.
    id: anti-slop.evolution.hollow-layers-or-micro-fragmentation
    name: Hollow passthrough layers or cosmetic micro-helpers
    severity: warn
applies_when: considering adding a wrapper class, service/repository layer, interface abstraction, or extracting helper functions during coding or refactoring, and deciding whether the added indirection earns its keep
id: anti-slop.evolution.require-real-job-for-layers-and-splits
severity: warn
stage: evolution
tech_stack:
  - software-engineering
title: Require a Real Boundary Job for Every Layer and Helper Split
---

**Decision:** Require every new wrapper, interface, service layer, or extracted helper to earn its
indirection cost with a concrete boundary job—rejecting both hollow passthrough layers and cosmetic
tiny-helper splits created solely to shorten functions.

- **Name the concrete job before adding a layer:** Accept a layer or interface only when it performs
  a real responsibility: translating data across boundaries, enforcing an invariant or policy (auth,
  transactions, rate limits), isolating an external/testable dependency, or serving genuine
  multi-caller reuse.
- **Reject hollow passthroughs:** Delete `FooController -> FooService -> FooManager -> FooRepo`
  tiers that merely rename parameters and forward calls with identical signatures and zero added
  semantics.
- **Keep linear logic readable without micro-fragmentation:** Do not chop a cohesive sequential flow
  into five single-use private helpers that force readers to jump around the file just to chase
  cosmetic short-function appearance; extract a helper only when it creates a meaningful,
  self-explanatory conceptual boundary or genuine reuse.

**Limits:** Never judge splits or layers by arbitrary line-count or cyclomatic-complexity
thresholds—a clear 60-line linear workflow beats six scattered 10-line helpers, while a tiny helper
that encapsulates a tricky invariant or shared calculation earns its place. Distinct from
`agentic-coding.implementation.choose-smallest-sufficient-design`, which picks among competing
end-to-end solution designs; this Practice audits individual layer and function-split boundaries.
Stop once every remaining layer and extracted helper carries a nameable boundary job that pays for
its indirection.
