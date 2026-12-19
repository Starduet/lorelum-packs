---
anti_patterns:
  - description: Saving space by referring to familiar incidents or internal names, leaving a retrieved example unable to explain the decision outside its original authoring context.
    id: pack-creator.authoring.example-requires-hidden-context
    name: Example that assumes private history
    severity: warn
applies_when: an Example depends on names, incidents, policies, or relationships that a reader cannot infer from the retrieved Practice itself
id: pack-creator.authoring.make-examples-self-contained
severity: warn
stage: authoring
tech_stack:
  - lorelum-pack-authoring
title: Make Each Example Understandable on Its Own
---

## Guidance

**Decision:** Supply every goal, constraint, alternative, and consequence an Example needs to
explain its decision on its own, without relying on private incidents, internal codenames, or
unretrieved Practices. Because a Practice is retrieved far from its authoring context, missing
relationships force readers to guess and can invert the intended lesson.

- **Inline decision-driving facts:** State the policy constraint, tempting shortcut, and correct
  boundary explicitly whenever the Example depends on them.
- **Replace internal shorthand with roles:** Explain unfamiliar project or system names through
  their concrete role and relationship to the choice, and trim chronology or decorative details that
  do not affect the outcome.

## Exceptions and boundaries

**Limits:** Public standards and widely understood terms may be named directly when the relevant
rule is also stated. Anonymize confidential incident details while keeping roles, constraints, and
causality intact. Check the rest of the Practice separately for hidden cross-file dependencies. Stop
when a first-time reader can follow the Example's decision without opening external notes or prior
Practices.
