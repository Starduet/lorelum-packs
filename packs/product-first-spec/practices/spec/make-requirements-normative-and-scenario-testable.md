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

## When to apply

Apply this Practice when converting product decisions into formal clauses inside a behavioral
specification (`spec.md`) or a change-scoped delta spec (the additions, modifications, and removals
proposed against a repository's long-lived canonical spec). Use it whenever a requirement could be
interpreted two ways, modifies or retires an existing obligation, or sits near unapproved roadmap
ideas.

## Guidance

1. **Use unambiguous normative wording:** State mandatory obligations with `SHALL` or `MUST` and
   prohibitions with `SHALL NOT` or `MUST NOT`. Replace hedged words (`should`, `may`, `ideally`,
   `when appropriate`, `cleanly`) with the exact observable condition under which the behavior
   applies or does not apply.
2. **Pair every requirement with at least one concrete scenario:** Under each requirement, add one
   or more named scenarios (for example `#### Scenario: ...`) using explicit **WHEN** (observable
   trigger, input, or external state) and **THEN** (observable output, state transition, status
   code, or exit code) clauses so any reviewer can judge pass or fail without asking the author.
3. **Separate shipped baseline facts from proposed deltas and exclude unapproved plans:** Clearly
   distinguish existing shipped behavior from newly proposed obligations (`ADDED`, `MODIFIED`, or
   `REMOVED`, or your spec format's equivalent). Never pull proposed architecture records, roadmap
   wishes, or archived historical plans into normative requirements.
4. **Make modifications self-contained and removals explicit about migration:** For a `MODIFIED`
   requirement, restate the complete post-change obligation and scenarios rather than writing
   fragile diff prose ("also accept X"); for a `REMOVED` requirement, state the retirement reason
   and what existing callers or stored data do instead.

Stop when every clause carries a clear obligation word, at least one testable `WHEN`/`THEN`
scenario, clean baseline-versus-delta boundaries, and explicit migration impact for any modified or
retired contract. When you need a starter file to adapt, copy the
[behavioral spec template](resource:assets/behavioral-spec-template.md) into your active change
directory before editing.

## Anti-pattern

A change-scoped delta spec for search diagnostics states: "The query endpoint should gracefully
explain empty results and may include recovery hints where appropriate; future cross-region
federated search will also follow this schema." No `WHEN`/`THEN` scenarios are provided, and a
modified pagination rule says only "update limit handling as discussed." During implementation, one
engineer treats empty-index hints as optional, another adds placeholder fields for the unapproved
federated search idea, and reviewers have no objective criterion to reject either deviation.

## Why

Hedged modal verbs downgrade binding contracts into optional advice, missing scenarios conceal
branching conditions until code review, and fragile diff snippets force readers to reconstruct
obligations by hand. Mixing unapproved roadmap ideas into normative clauses quietly expands scope
and leaves canonical specs claiming behavior that was never approved or shipped.

## Exceptions and boundaries

When a caller genuinely has an optional choice—such as omitting an optional query parameter or CLI
flag—put that choice in the `WHEN` condition and keep the system's obligation normative
(`WHEN the caller omits format, THEN the endpoint SHALL return application/json`). Prose inside
requirements may use the repository's collaboration language while preserving structural markers
(`SHALL`/`MUST`, `WHEN`/`THEN`, `#### Scenario:`) when repository convention requires them.

## Example

A delta spec for a billing API notes in its summary that existing invoice retrieval remains
unchanged, then writes under `## ADDED Requirements` and `## REMOVED Requirements`:

- **ADDED Requirement:** _`POST /v1/webhooks` SHALL validate that `callback_url` uses `https://`
  before persisting a subscription, and SHALL NOT overwrite an existing subscription with the same
  `name` unless the caller passes `replace: true`._
  - `#### Scenario: Valid webhook saved` — **WHEN** a caller posts a unique `name` and valid
    `https://` `callback_url`, **THEN** the API returns HTTP `201` and `GET /v1/webhooks` lists the
    subscription.
  - `#### Scenario: Duplicate name rejected` — **WHEN** a subscription named `invoice-paid` already
    exists and the caller posts `name: "invoice-paid"` without `replace: true`, **THEN** the API
    returns HTTP `409`, leaves the existing subscription untouched, and identifies `invoice-paid` in
    the error body.
- **REMOVED Requirement:** _Legacy `http://` webhook registration_ — **Reason:** plaintext callbacks
  expose billing payloads in transit. **Migration / Impact:** existing `http://` subscriptions
  continue delivering until the announced sunset date, while new registrations require `https://`.
