---
anti_patterns:
  - description: Testing only queries that repeat a Practice title or wording makes retrieval look accurate while hiding near-miss and nearest-neighbor queries that select the wrong guidance.
    id: pack-creator.evaluation.positive-query-only-confidence
    name: Confidence from positive queries alone
    severity: warn
applies_when: a Practice set is ready for retrieval evaluation, and the author must determine whether each Practice is selected for its intended decision rather than for broad topic words shared with neighboring guidance
id: pack-creator.evaluation.test-retrieval-with-contrasting-queries
severity: warn
stage: evaluation
tech_stack:
  - lorelum-pack-authoring
title: Test Retrieval with Queries That Should and Should Not Match
---

## Guidance

**Decision:** Evaluate retrieval with contrasting query sets—direct requests, natural paraphrases,
nearest-neighbor pairs, and non-triggering negative controls—while keeping fixtures frozen during
Pack text iteration and diffing regressions against matching `fixture_set` baselines. Positive
queries alone show a Practice can be found, never whether broad wording acts as a false-positive
magnet that steals unrelated or neighboring queries.

- **Build four-way query contrasts before running:** For each key Practice, declare expected hits
  and non-hits upfront using realistic user/Agent phrasing:
  1. a direct request for the target decision;
  2. a natural paraphrase that avoids copying the Practice title;
  3. a nearest-neighbor pair targeting the closest sibling Practice; and
  4. a non-triggering negative control (out-of-scope or adjacent wording that must not trigger broad
     magnets).
- **Guard against Goodharting:** Keep evaluation fixtures frozen while iterating on Pack text so
  improvements reflect clearer triggers rather than rewriting tests to pass, and compare every run
  against a baseline recorded on the exact same `fixture_set`.
- **Act only on Pack-design confusion:** Inspect missed hits and plausible wrong hits; narrow
  triggers, split, or merge Practices only when confusion stems from Pack wording rather than a
  known retrieval-engine bug.

## Exceptions and boundaries

**Limits:** Early drafts may rely on small manual contrast checks if reported as limited
observations. Exact rank order is unnecessary when the contract only requires returning the right
small set, though harmful neighbors and magnet false positives must still be rejected. Query count,
catalog coverage, and valid fixture YAML do not prove retrieval quality, and accurate retrieval
alone never proves downstream decision improvement. Stop when representative contrasts separate key
neighbors and negative controls without regression against the matching baseline.
