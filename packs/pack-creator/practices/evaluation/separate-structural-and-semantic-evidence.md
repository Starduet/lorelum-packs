---
anti_patterns:
  - description: Using valid files, complete catalogs, or passing fixture checks to claim useful guidance or improved Agent behavior turns evidence about structure into a broader claim it never tested.
    id: pack-creator.evaluation.structural-pass-as-semantic-proof
    name: Structural pass reported as semantic quality
    severity: warn
applies_when: the author is reviewing Pack readiness or reporting evaluation results and must decide what schema checks, human content review, retrieval runs, and downstream Agent tasks each actually prove
id: pack-creator.evaluation.separate-structural-and-semantic-evidence
severity: warn
stage: evaluation
tech_stack:
  - lorelum-pack-authoring
title: Keep Different Kinds of Pack Evidence Separate
---

## Guidance

**Decision:** Report each Pack evaluation layer separately and scope every readiness claim to what
that layer directly observed—never let green structural or retrieval checks imply improved
downstream Agent behavior. Each layer answers a different failure mode; collapsing them hides
whether a defect lies in syntax, selection, rule clarity, or real-world execution.

- **Keep four empirical evidence layers distinct (plus human domain review):**
  - _Deterministic structural checks (`pack-check`):_ prove valid YAML/frontmatter, safe paths,
    unique IDs, intact links, format parity, and localization sync—nothing about domain accuracy or
    usefulness.
  - _Retrieval selection (`eval-queries` + baseline diffs):_ shows which Practices a retrieval
    backend selects for declared queries versus a matching baseline—not whether following them
    improves decisions.
  - _Compliance-framed single-decision probes:_ compare blind vs. injected decisions on the same
    strong model, calibrated with a corrupted-body control to verify the model is responding to the
    Practice's actual rule rather than topic priming.
  - _Real-repository end-to-end A/B runs:_ compare baseline vs. Pack-assisted runs on representative
    tasks under comparable conditions, recording both decision quality (including regressions) and
    prompt-token/turn cost.
- **Keep human domain review separate:** Domain reviewers judge factual correctness and
  decision-relevant context (not a fixed body template); expert approval is still judgment, not
  measured retrieval or runtime behavior.
- **Record exact scope:** For every reported result, state the tasks, model, Pack revision,
  conditions, observed outcomes, and untested boundaries. Never average separate layers into one
  composite score unless an explicit evaluation contract defines it.

## Exceptions and boundaries

**Limits:** One experiment may observe more than one layer if each layer's findings are logged
separately. A single passing downstream task includes retrieval evidence only for that task and
never proves Pack-wide coverage. This Practice classifies evidence claims rather than mandating one
benchmark size or runner. Stop when every claim names its supporting layer and explicitly flags what
was not tested.
