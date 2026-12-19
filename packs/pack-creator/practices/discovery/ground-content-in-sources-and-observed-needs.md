---
anti_patterns:
  - description: The author turns one repository pattern or memorable incident into general guidance because it is concrete and easy to teach, while hiding the limit of the evidence and making a local response look universally authoritative.
    id: pack-creator.discovery.unsourced-synthesis-as-rule
    name: Unsourced synthesis presented as a rule
    severity: warn
applies_when: candidate guidance is about to become Pack content, but its basis in a governing source, documented behavior, or recurring observed failure has not been recorded
id: pack-creator.discovery.ground-content-in-sources-and-observed-needs
severity: warn
stage: discovery
tech_stack:
  - lorelum-pack-authoring
title: Ground Content in Sources and Observed Needs
---

## Guidance

**Decision:** Record the governing source or recurring observed failure behind every material rule,
and label author synthesis separately from what sources directly establish. Separating requirements,
observed patterns, and generalizations prevents a local habit or single postmortem from acquiring
false universal authority.

- **Trace basis and synthesis:** For each candidate rule, note the authoritative standard, contract,
  platform doc, or recurring failure that backs it, what that source directly proves, and what you
  synthesized beyond it.
- **Verify claims and preserve conflicts:** Check consequential factual claims against current
  material; surface genuine source conflicts or non-universal constraints rather than blending them
  into certainty.
- **Sanitize private evidence:** When private incidents motivate guidance, publish the sanitized
  failure mechanism and truthful provenance category without leaking repository-private details.
- **Drop or qualify ungrounded rules:** Remove guidance whose basis cannot be verified, or state its
  evidence limit explicitly.

## Exceptions and boundaries

**Limits:** Novel domains with sparse public docs may rely on repeated, sanitized observations when
their limits stay visible. Routine common knowledge needs no ceremonial citation per sentence, but
consequential claims about safety, compatibility, compliance, or platform behavior require a
checkable basis. Source provenance alone never proves retrieval or downstream behavioral
improvement. Stop when every material rule has a traceable basis and visible evidence limit.
