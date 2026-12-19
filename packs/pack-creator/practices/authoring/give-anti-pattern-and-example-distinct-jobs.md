---
anti_patterns:
  - description: Reversing the outcome of one scenario for the Example because consistency feels clear, while adding no new demonstration of how to apply the rule.
    id: pack-creator.authoring.duplicate-section-scenario
    name: Same scenario told twice
    severity: warn
applies_when: a Practice has both an Anti-pattern and an Example, and the author must check whether each section contributes different decision-relevant information
id: pack-creator.authoring.give-anti-pattern-and-example-distinct-jobs
severity: warn
stage: authoring
tech_stack:
  - lorelum-pack-authoring
title: Give the Anti-Pattern and Example Different Jobs
---

## Guidance

**Decision:** Treat prose `## Anti-pattern` and `## Example` sections as optional when frontmatter
`anti_patterns` plus clear Guidance and Limits already settle the decision; if you include both,
give each a distinct job. Repeating one scenario in reverse burns retrieval context without teaching
how to apply the rule elsewhere.

- **Omit prose sections that add no new signal:** Rely on concise frontmatter `anti_patterns` for
  failure framing and direct Guidance/Limits for the decision. Reserve inline examples for cases
  where exact syntax, structure, or output format is itself the decision.
- **Give kept prose sections separate jobs:** When a Practice needs both, summarize in one sentence
  what each adds: use Anti-pattern to show the tempting incentive, failure mechanism, and
  consequence, and use Example to demonstrate correct application, boundary, or output in a
  different scenario.
- **Cut mirrored wording:** Remove duplicated setup and flipped sentences so deleting either kept
  section would genuinely lose a lesson.

## Exceptions and boundaries

**Limits:** Both scenarios may share a domain when that domain is essential, provided they
contribute different facts or decision boundaries. Omitting a redundant body section never alters
the required fields of structured frontmatter `anti_patterns` when present. Stop when every kept
prose section carries decision-relevant signal that frontmatter and Guidance do not already cover.
