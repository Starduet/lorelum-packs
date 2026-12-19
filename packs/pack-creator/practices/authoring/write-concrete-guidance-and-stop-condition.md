---
anti_patterns:
  - description: Providing considerations and background without an actionable decision, or omitting a stopping point when it is needed to prevent unnecessary investigation.
    id: pack-creator.authoring.guidance-without-decision
    name: Guidance that never reaches a decision
    severity: warn
applies_when: a Practice does not yet make the decision or action clear, or readers need a stopping point to avoid unnecessary investigation
id: pack-creator.authoring.write-concrete-guidance-and-stop-condition
severity: warn
stage: authoring
tech_stack:
  - lorelum-pack-authoring
title: Make Guidance Actionable and Bound Work When Needed
---

## Guidance

**Decision:** State the concrete action or decision the reader must execute—and add an explicit
stopping point whenever investigation or cleanup could otherwise expand unboundedly. Turning
principles into observable steps produces a clear decision instead of open-ended study that leaves
the underlying risk unresolved.

- **Specify observable operations:** Tell the reader what to inspect, compare, choose, record, or
  change, together with the facts and expected result needed to act.
- **Bound the work when scope can creep:** State the exact condition that finishes the check so
  readers know when evidence is sufficient and do not audit unrelated components.
- **Cut non-decisive advice:** Remove background principles or option lists that do not help reach
  the decision.

## Exceptions and boundaries

**Limits:** An exploratory Practice may rightly end by naming missing evidence or escalating a
decision to a human owner rather than picking a technical fix. Safety or incident-response Practices
may require immediate containment before deep analysis—state containment or handoff triggers
whenever they govern the decision. Stop when the guidance reaches an executable choice and bounds
any open-ended work.
