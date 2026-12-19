---
anti_patterns:
  - description: Choosing a toy or plainly negligent failure because it is easy to explain, even though it teaches nothing to a capable reader facing a reasonable competing incentive.
    id: pack-creator.authoring.incompetent-straw-man
    name: Obvious mistake used as proof
    severity: warn
applies_when: an anti-pattern is being drafted and the author must decide whether its mistake, incentive, and consequence form a credible recurring failure
id: pack-creator.authoring.use-realistic-failure-mechanisms
severity: warn
stage: authoring
tech_stack:
  - lorelum-pack-authoring
title: Use a Mistake a Capable Practitioner Could Make
---

## Guidance

**Decision:** Ground every anti-pattern in a mistake a capable practitioner could plausibly make
under real local incentives—never use a careless straw-man. Showing why the wrong option looks
reasonable (reuse, speed, clean local checks) lets readers spot the trap before it passes review,
whereas obvious negligence teaches nothing.

- **Build from real causality:** Start from an observed incident, documented near miss, or
  anonymized composite that preserves the actual facts, attractive shortcut, supporting local cue,
  and hidden failure a superficial review would miss.
- **Reject implausible carelessness:** Discard scenarios that require ignoring an explicit rule or
  making an elementary blunder just to prove the Practice right.

## Exceptions and boundaries

**Limits:** Foundational Packs may cover novice mistakes provided the scenario still has a
believable cause and a decision the guidance can change. Never invent dramatic consequences
unsupported by sources. If no recurring or plausible failure exists, question whether the Practice
changes a real decision. Stop when a reviewer can explain both why a competent practitioner would
take the wrong path and how this Practice redirects them.
