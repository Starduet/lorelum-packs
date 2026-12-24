---
anti_patterns:
  - description: Entering tangled legacy code or a high-risk refactor without choosing a posture—either stuffing new branches directly into rot or launching an unauthorized rewrite while burdening simple local edits with unnecessary ceremony.
    id: anti-slop.triage.unbounded-rewrite-or-blind-patch
    name: Unbounded rewrite or blind patching
    severity: warn
applies_when: about to start a high-risk structural change, enter a tangled legacy module, start a 0-to-1 greenfield slice, handle a live incident, or run an explicit structural self-check, and needing to pick the right engineering posture without expanding scope
id: anti-slop.triage.choose-change-posture
severity: warn
stage: triage
tech_stack:
  - software-engineering
title: Choose a Structural Change Posture and Cap Scope
---

**Decision:** Before a high-risk structural edit or explicit self-check, choose one concrete change
posture, cap structural scope strictly to the requested change, and skip this triage altogether for
small local edits.

- **Pick one posture for the engineering regime:**
  - **0->1 greenfield -> anchor durable boundaries:** Invest rigor in hard-to-reverse schemas, state
    transitions, and external contracts; keep internal implementation flat and replaceable.
  - **1->100 evolution -> reshape active boundaries cleanly:** Preserve existing contracts while
    splitting diverging flows, unifying lockstep business rules, or retiring superseded internal
    paths strictly within the active area.
  - **Tangled legacy -> isolate via seam:** Open a narrow seam at the dirty edge for new behavior
    and leave surrounding untouched rot alone.
  - **Live incident -> minimal containment:** Repair the upstream invariant within the recovery
    budget; when root-cause repair exceeds the recovery budget, stabilize only the affected path
    while keeping alerting and visibility intact, and record a tracked root-cause follow-up plus an
    observable Exit Test.
- **Exempt small local edits directly:** Skip structural triage altogether for localized bug fixes,
  copy edits, or small changes inside one clean boundary.
- **Cap structural scope:** Seeing old decay nearby is never authority to rewrite unrelated modules;
  contain new work cleanly without turning a feature or fix into an unauthorized refactor.
- **Keep retrieval targeted:** Fetch only 1–3 follow-up Practices by exact ID matching your active
  decision fork (batch reads with `lore get <id1>; lore get <id2>`). After settling the immediate
  posture, consult the [probes and symptom index](resource:references/probes-and-symptom-index.md)
  only if you need the 4-regime comparison, 6 Change Probes, or symptom-to-ID lookup.

**Limits:** Distinct from `agentic-coding.planning.decide-scope-and-stop-conditions`, which governs
task admission and delivery stop criteria; this Practice governs structural modification posture. Do
not make triage mandatory for routine small edits, and do not use scope discipline to excuse
introducing fresh structural decay in the code you actively write. Stop once one posture, a clear
structural boundary, and at most 1–3 follow-up Practice IDs are chosen.
