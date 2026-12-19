---
anti_patterns:
  - description: The author uses policy chapters or repository folders as retrieval moments because they preserve source organization, leaving real decision queries scattered across several topics or unmatched by any Practice.
    id: pack-creator.discovery.source-outline-as-retrieval-map
    name: Source outline used as the retrieval map
    severity: warn
applies_when: the Pack outcome is known and the author is about to select Practices without first identifying the recurring moments when a reader would benefit from the collection
id: pack-creator.discovery.identify-retrieval-moments
severity: warn
stage: discovery
tech_stack:
  - lorelum-pack-authoring
title: Identify When the Pack Should Be Retrieved
---

## Guidance

**Decision:** Map the recurring moments in a reader's work where guidance can change a choice,
approval, diagnosis, or report before decomposing sources into Practices. Retrieval starts from the
reader's active situation rather than a document's table of contents, so mapping real moments
exposes gaps and cross-chapter questions early.

- **Trace real work, not source outlines:** List points where a reader is about to decide or act and
  the conditions making help valuable; mine real questions, review comments, incidents, and near
  misses that policy headings miss.
- **Deduplicate and prune against the outcome:** Merge moments describing the same decision
  situation, cut entries that do not serve the Pack's decision outcome, and flag high-consequence
  moments where guidance is still missing.
- **Avoid forcing a linear lifecycle:** Reflect how decisions actually arrive (event-driven,
  review-time, or rare high-risk triggers) instead of inventing stages just to fill a workflow.

## Exceptions and boundaries

**Limits:** A source chapter heading can serve as a retrieval moment only when readers genuinely
frame their decision in those terms. This Practice maps collection-level retrieval moments and does
not finalize individual Practice files or `applies_when` wording. Stop once the important recurring
decisions are covered and critical gaps are flagged.
