---
anti_patterns:
  - description: Explaining a rule with broad ideals or remote business value because they sound important, while omitting the immediate mechanism that makes the action necessary.
    id: pack-creator.authoring.distant-rationale
    name: Distant benefit used as the rationale
    severity: warn
applies_when: readers need a direct explanation of the consequence of following or ignoring a Practice's action to make the decision
id: pack-creator.authoring.explain-the-direct-causal-reason
severity: warn
stage: authoring
tech_stack:
  - lorelum-pack-authoring
title: Explain the Immediate Cause and Effect
---

## Guidance

**Decision:** State the immediate system or decision consequence of taking or omitting the
action—never substitute distant business ideals or generic reliability slogans. The direct mechanism
lets readers recognize when the rule applies to new cases and judge whether an exception is safe,
whereas a broad benefit cannot guide technical choices.

- **Trace the first concrete effect:** Start with the immediate mechanism (e.g., blocking write
  locks, cross-service token acceptance) and connect it to the decision outcome in one short,
  source-backed causal link.
- **Cut generic rationale:** Remove mission statements or benefits that could justify almost any
  good engineering rule; no dedicated `## Why` heading is required when the causal reason fits
  directly into guidance.

## Exceptions and boundaries

**Limits:** When a rule comes from an external legal, regulatory, or contractual obligation rather
than a technical mechanism, cite the controlling obligation and its direct compliance consequence
instead of inventing engineering causality. Do not stretch the causal chain beyond what sources
support. Stop when the explanation lets readers tell whether a similar case triggers the rule or
qualifies for an exception.
