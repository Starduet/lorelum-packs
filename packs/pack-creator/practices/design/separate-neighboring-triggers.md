---
anti_patterns:
  - description: The author preserves separate, familiar rules because they came from different sources, even though readers describe both with the same query and cannot tell which action applies.
    id: pack-creator.design.neighbor-collision-by-label
    name: Familiar labels hide a retrieval collision
    severity: warn
applies_when: two or more atomic Practice drafts appear relevant to the same realistic query, and the author must distinguish their triggers and actions or merge them
id: pack-creator.design.separate-neighboring-triggers
severity: warn
stage: design
tech_stack:
  - lorelum-pack-authoring
title: Separate Practices That Compete for the Same Query
---

## Guidance

**Decision:** When two atomic Practices appear relevant to the same realistic query, sharpen the
concrete condition that separates their actions—or merge them if no real decision boundary exists.
Indistinguishable triggers produce noisy retrieval and conflicting instructions even when each entry
looks valid alone.

- **Cross-test with contrasting requests:** Draft a realistic query and paraphrase for each
  neighbor; verify that Practice A's query is a close near-miss for Practice B and vice versa.
- **State the decisive differentiating fact:** Revise `applies_when`, title, and guidance until a
  first-time reader can see what situational fact routes to A rather than B (instead of relying on
  familiar source labels alone).
- **Merge when boundaries collapse:** If two drafts cannot sustain a meaningful action difference,
  merge them or reframe what each owns rather than leaning on fragile wording tweaks.

## Exceptions and boundaries

**Limits:** Two Practices may legitimately retrieve together when one user situation contains two
distinct decisions, each owning a separate action. Familiar domain terms may remain in titles when
readers use them, but labels alone cannot carry the routing boundary. Stop when both Practices
co-retrieve only because both decisions genuinely apply.
