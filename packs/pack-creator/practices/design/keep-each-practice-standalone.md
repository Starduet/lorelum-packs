---
anti_patterns:
  - description: The author removes repeated context because the README and neighboring Practices already explain it, leaving an individually retrieved entry with references and instructions that only make sense in the full Pack order.
    id: pack-creator.design.hidden-sequence-dependency
    name: Hidden Pack sequence dependency
    severity: warn
applies_when: a complete Practice draft is being reviewed, and its action may depend on Pack order, an earlier Practice, an unexplained local term, or source context that will not accompany retrieval
id: pack-creator.design.keep-each-practice-standalone
severity: warn
stage: design
tech_stack:
  - lorelum-pack-authoring
title: Make Every Practice Usable on Its Own
---

## Guidance

**Decision:** Make every Practice actionable when retrieved alone, without relying on Pack order,
README context, neighboring files, or unexplained local shorthand. Because Lorelum selectively
retrieves individual entries, hidden sequence dependencies break valid guidance precisely when
retrieval works as intended.

- **Audit in isolation:** Read the Practice with the directory name, README, sibling Practices, and
  source docs closed; replace back-references ("as established above", "use Practice 2's threshold")
  and local jargon with the minimum facts required to decide.
- **Carry only decision-critical context:** Inline the constraints, definitions, reasons, limits, or
  stop conditions this decision actually depends on—not a universal template—and link deeper
  background rather than copying a manual.

## Exceptions and boundaries

**Limits:** A Practice may cite a stable public standard, source document, or sibling entry for
additional depth, provided the citation never hides a fact needed for the immediate decision. Do not
duplicate a full glossary or workflow into every file; define only uncommon terms and constraints
required to apply this entry safely. Stop when a cold reader can act on the retrieved Practice
without missing decisive facts.
