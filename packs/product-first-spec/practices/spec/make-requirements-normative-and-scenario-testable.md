---
anti_patterns:
  - description: Writing hedged prose with words like "should" or "appropriately," omitting concrete WHEN/THEN pass/fail scenarios, mixing unapproved roadmap wishes into current obligations, or writing fragile partial diff fragments leaves reviewers unable to judge objectively whether an implementation passes.
    id: product-first-spec.spec.untestable-or-blended-requirements
    name: Hedged obligations without scenarios or clear state boundaries
    severity: warn
applies_when: phrasing normative behavioral obligations, WHEN/THEN acceptance scenarios, or retired-behavior migration rules in a Behavior Brief or contract so reviewers can judge pass/fail objectively without relying on heavy delta-merge syntax
id: product-first-spec.spec.make-requirements-normative-and-scenario-testable
severity: warn
stage: spec
tech_stack:
  - spec-driven-development
title: Write Decidable Obligations Backed by Concrete WHEN/THEN Scenarios
---

**Decision:** Make every behavioral promise objectively decidable (zero hedged prose), keep
`Observed`/`Required`/`Proposed`/`Deferred` states cleanly separated, restate changed rules
completely, and declare migration impact for removals—using unambiguous `SHALL`/`MUST` +
`WHEN`/`THEN` scenarios for formal contract clauses while accepting concrete Before→After
input/output checks in focused briefs.

- **Use decidable wording only:** Replace hedged words (`should`, `may`, `ideally`,
  `when appropriate`, `cleanly`) with exact observable conditions; use `SHALL`/`MUST` and
  `SHALL NOT`/`MUST NOT` on formal contract clauses.
- **Pair formal obligations with concrete scenarios (scale to the brief):** For formal or multi-case
  contracts, write explicit **WHEN** (observable trigger, input, or starting state) and **THEN**
  (observable output, state transition, HTTP status, or exit code) checks. For a focused brownfield
  brief, equivalent concrete Before→After input/output checks suffice—do not reconstruct formal
  multi-section specs when examples already decide pass/fail objectively.
- **Separate evidence states; exclude unapproved roadmaps:** Keep `Observed` baseline facts,
  `Required`/`Proposed` obligations, and `Deferred` ideas visibly distinct. Never pull unapproved
  roadmap wishes, proposed ADRs, or archived history into current obligations.
- **Complete restatement on changes; explicit migration on removals:** When altering an existing
  rule, restate the complete post-change obligation and surviving scenarios—never fragile diff prose
  ("also accept X"). When retiring behavior, state the reason and exact migration impact on existing
  callers or stored data.

**Example:** _Obligation:_ `POST /v1/webhooks` SHALL reject a duplicate `name` unless
`replace: true` is passed. _Scenario:_ **WHEN** `invoice-paid` exists and `replace` is omitted,
**THEN** return HTTP `409` and leave the existing webhook intact. _Removal:_ Legacy `http://`
webhook URLs are retired (**Reason:** plaintext exposure; **Migration:** existing hooks run until
sunset, new registrations require `https://`).

**Limits:** Put optional caller choices in `WHEN` while keeping the system obligation normative
(`WHEN format is omitted, THEN return application/json`). If a repository already maintains an
existing living spec file with its own markers, adapt at closure without adopting multi-file
scaffolds.
