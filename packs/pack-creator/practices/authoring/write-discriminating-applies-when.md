---
anti_patterns:
  - description: Naming a broad area or activity because it improves apparent recall, even though the wording gives retrieval no basis for choosing this Practice over its neighbors.
    id: pack-creator.authoring.topic-label-trigger
    name: Topic label used as a trigger
    severity: warn
applies_when: a Practice has a settled decision and the author must write when that one decision arises without also selecting neighboring Practices
id: pack-creator.authoring.write-discriminating-applies-when
severity: warn
stage: authoring
tech_stack:
  - lorelum-pack-authoring
title: Write a Trigger That Selects One Practice
---

## Guidance

**Decision:** Write `applies_when` around the specific decision moment and discriminating condition
that selects this Practice over its neighbors—never a broad topic label. Retrieval can route
accurately only when the trigger names what is happening and what narrows selection to this single
rule; broad area labels inflate apparent recall while pulling in irrelevant neighbors.

- **Name action, target, and narrowing condition:** State what the reader is about to decide or do,
  what artifact or system it affects, and the concrete condition that makes this Practice relevant.
- **Keep triggers lean and discriminating:** Put only selection-changing facts into `applies_when`,
  remove broad topic words that fail to distinguish neighbors, and leave action steps or background
  context in the body where needed.
- **Capture neighbor contrast:** When another Practice could plausibly match the same query, record
  a close near-miss query in the retrieval fixtures or authoring notes to test the boundary.

## Exceptions and boundaries

**Limits:** One trigger may span multiple technologies or roles when they face the exact same
decision under the same conditions. Do not stuff implementation steps into `applies_when` just to
look specific. If two distinct decisions remain inside one trigger, split the Practice before tuning
wording. Stop when a first-time reader can distinguish when to choose this Practice versus its
closest neighbor.
