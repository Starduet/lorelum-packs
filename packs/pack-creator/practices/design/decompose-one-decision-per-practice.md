---
anti_patterns:
  - description: The author keeps several decisions together because one guide or repository module discusses them together, producing a polished Practice that is too broad for focused retrieval and too costly for readers who need only one choice.
    id: pack-creator.design.source-section-as-practice-boundary
    name: Source section used as the Practice boundary
    severity: warn
applies_when: a candidate Practice contains several actions or rules that could be needed by different queries, and the author must decide whether to split the content
id: pack-creator.design.decompose-one-decision-per-practice
severity: warn
stage: design
tech_stack:
  - lorelum-pack-authoring
title: Decompose Guidance into One Decision per Practice
---

## Guidance

**Decision:** Split a draft into separate Practices whenever a reader could reasonably need one
choice or action without the others, instead of mirroring a source chapter's boundaries.
One-decision Practices give retrieval a sharp target and let readers act without carrying unrelated
instructions.

- **Test independent triggers:** Inspect every action in a draft; if one can arise under a different
  query or decision moment than the rest, give it its own Practice, trigger, and self-contained
  guidance.
- **Share provenance, not files:** Keep a multi-topic guide as shared provenance or a linked
  reference rather than bundling its topics into one Practice.
- **Merge non-independent fragments:** Recombine drafts that offer no independent decision and only
  repeat setup; include failure mechanisms or limits only where the decision needs them.

## Exceptions and boundaries

**Limits:** Steps that always occur as one inseparable choice—and would mislead if retrieved
alone—should stay in one Practice, including a multi-step check where every step answers the same
question. Do not split a Practice merely to cut word count or make one file per paragraph. After
splitting, check neighboring triggers for query collisions. Stop when each Practice resolves one
decision without dragging in unrelated guidance.
