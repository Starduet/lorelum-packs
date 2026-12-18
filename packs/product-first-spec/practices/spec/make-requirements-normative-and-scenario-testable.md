---
anti_patterns:
  - description: Writing hedged prose with words like "should" or "appropriately," omitting concrete WHEN/THEN scenarios, leaving partial diff fragments for modified rules, or blending unapproved roadmap ideas into normative clauses leaves reviewers unable to determine objectively whether an implementation passes.
    id: product-first-spec.spec.untestable-or-blended-requirements
    name: Hedged requirements without scenarios or clear delta boundaries
    severity: warn
applies_when: phrasing normative requirements, WHEN/THEN acceptance scenarios, or ADDED/MODIFIED/REMOVED delta clauses in a behavioral specification, and deciding how to make obligations objectively decidable and cleanly separated from shipped baseline facts or unapproved proposals
id: product-first-spec.spec.make-requirements-normative-and-scenario-testable
severity: warn
stage: spec
tech_stack:
  - spec-driven-development
title: Write Decidable Normative Requirements Backed by Concrete Scenarios
---

**Decision:** State every behavioral obligation with unambiguous `SHALL`/`MUST` wording, back every
requirement with concrete `WHEN`/`THEN` scenarios, separate shipped baseline facts from proposed
`ADDED`/`MODIFIED`/`REMOVED` deltas (excluding unapproved roadmap plans), and make modifications
self-contained and removals explicit about migration.

- **Use normative wording only:** State obligations with `SHALL`/`MUST` and prohibitions with
  `SHALL NOT`/`MUST NOT`. Replace hedged words (`should`, `may`, `ideally`, `when appropriate`,
  `cleanly`) with the exact observable condition.
- **Pair every requirement with testable scenarios:** Add named scenarios (`#### Scenario: ...`)
  with explicit **WHEN** (observable trigger/input/state) and **THEN** (observable output, state
  transition, HTTP status, or exit code) so any reviewer can objectively judge pass/fail.
- **Separate baseline from deltas; exclude unapproved plans:** Distinguish shipped baseline behavior
  from proposed `ADDED`/`MODIFIED`/`REMOVED` changes. Never pull proposed ADRs, roadmap wishes, or
  archived history into normative requirements.
- **Self-contained `MODIFIED`, migration-explicit `REMOVED`:** For `MODIFIED`, restate the complete
  post-change requirement and scenarios—never fragile diff prose ("also accept X"). For `REMOVED`,
  state the retirement reason and migration/impact for existing callers or stored data. Copy
  [behavioral spec template](resource:assets/behavioral-spec-template.md) if you need a starter.

**Example:** `## ADDED Requirements` — _`POST /v1/webhooks` SHALL reject duplicate `name` without
`replace: true`._ `#### Scenario: Duplicate rejected` — **WHEN** `invoice-paid` exists and `replace`
is omitted, **THEN** return HTTP `409` and leave the existing webhook intact.
`## REMOVED Requirements` — _Legacy `http://` registration_ (**Reason:** plaintext exposure;
**Migration:** existing hooks run until sunset, new hooks require `https://`).

**Limits:** Put optional caller choices in `WHEN` while keeping the system obligation normative
(`WHEN format is omitted, THEN return application/json`). Prose may use the team's language while
preserving structural markers (`SHALL`/`MUST`, `WHEN`/`THEN`, `#### Scenario:`) where repo
convention requires them.
