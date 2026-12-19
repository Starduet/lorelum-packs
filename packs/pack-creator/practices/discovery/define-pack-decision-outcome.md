---
anti_patterns:
  - description: The author treats broad subject coverage as success because it mirrors the available sources, producing a useful-looking reference collection that does not help a reader make a better choice at a real decision point.
    id: pack-creator.discovery.topic-list-as-pack-outcome
    name: Topic list used as the Pack outcome
    severity: warn
applies_when: a new Pack is described by a domain, document collection, or list of topics, but the author has not stated whose recurring decisions the collection should improve
id: pack-creator.discovery.define-pack-decision-outcome
severity: warn
stage: discovery
tech_stack:
  - lorelum-pack-authoring
title: Define the Decisions the Pack Should Improve
---

## Guidance

**Decision:** Define the audience and recurring decisions a Pack must improve in one sentence before
selecting Practices—never use a broad subject or source table of contents as the goal. A decision
outcome gives you a concrete inclusion filter, whereas a topic list grows indefinitely without
helping readers choose at real decision points.

- **State audience, choices, and improvement:** Write one sentence naming who uses the Pack, which
  recurring choices they face, and how the Pack changes their judgment.
- **Filter every candidate topic:** Include a topic only if knowing it changes one of those stated
  decisions; reject impressive background material added merely for completeness.
- **Split unrelated audiences:** Narrow the Pack scope or separate distinct decision families
  instead of bundling them under one broad domain label.

## Exceptions and boundaries

**Limits:** Early discovery may start with a provisional outcome and refine it as real decision
needs emerge. One Pack may serve several related decision families when their relationship is
explicit, but should not force unrelated audiences together. This Practice does not draft individual
`applies_when` triggers or prescribe a fixed Practice count. Stop when the outcome sentence clearly
admits useful guidance and excludes topics that do not change the reader's choice.
