---
anti_patterns:
  - description: Writing a behavioral specification directly from an abstract feature title or technical architecture lets authors invent extra modes, hypothetical edge cases, and unrequested extension hooks in a vacuum while missing real user expectations.
    id: product-first-spec.spec.spec-invented-in-a-vacuum
    name: Behavioral spec invented without product-expectation grounding
    severity: warn
applies_when: deriving a behavioral specification from a product plan or feature idea and deciding which modes, switches, states, or edge cases trace to real product functionality versus speculative bloat invented in a vacuum
id: product-first-spec.spec.derive-requirements-from-product-expectations
severity: warn
stage: spec
tech_stack:
  - spec-driven-development
title: Derive Spec Scope from Product Expectations Instead of Speculating in a Vacuum
---

## When to apply

Use this Practice when turning product expectations (`product.md` or equivalent) into formal
behavioral requirements (`spec.md` or equivalent), or when reviewing a draft spec that has grown
crowded with extra modes, speculative states, and hypothetical edge cases. Apply it to keep every
clause bounded to real product functionality rather than open-ended engineering speculation.

## Guidance

1. **Derive requirements directly from concrete product expectations:** Walk through the agreed
   product plan—normal user journeys, concrete outputs, distinct supported user situations,
   realistic failures, defaults, consent boundaries, and unchanged contracts—and write only the
   behavioral obligations required to guarantee those outcomes.
2. **Apply the product-trace test to every candidate clause:** Before keeping any requirement, state
   transition, option, or edge case in the spec, name the specific user workflow, realistic failure,
   or hard safety boundary it serves. If nobody can trace the clause back to a real product
   expectation, cut it or park it as a non-goal instead of encoding it into the contract.
3. **Reject "just in case" feature and abstraction creep at spec time:** Do not add speculative
   configuration switches, unused error sub-codes, generalized plugin hooks, or hypothetical
   future-mode placeholders into a spec merely because the data model could support them. Let
   concrete product needs—not imagined generality—define the consideration space.

Stop when every requirement in the behavioral spec traces to either a concrete product expectation
or an explicit safety/invariant boundary, with zero speculative feature or edge-case bloat
remaining. When you need a starter skeleton to adapt, copy the
[behavioral spec template](resource:assets/behavioral-spec-template.md) into your active change
directory before editing.

## Anti-pattern

A team decides to build a "scheduled report export" feature and starts straight from an abstract
technical spec. Without first anchoring concrete product expectations, the author reasons in a
vacuum about everything a report exporter _could_ need: five output formats, custom cron
expressions, partial-row resume checkpoints, multi-region destination routing, and pluggable
templates. Two weeks are spent debating speculative edge cases, while the actual user need—weekly
CSV export to one workspace folder—still lacks an agreed filename format or empty-report message.

## Why

In traditional spec-driven development, writing technical specs before concrete product expectations
leaves the problem space unbounded: engineers and AI Agents fill the vacuum by inventing
plausible-sounding modes and edge cases that never serve a real user path. Deriving the spec
directly from product expectations shrinks consideration space to real functionality, cutting wasted
design debate and permanent maintenance load.

## Exceptions and boundaries

Mandatory cross-cutting guarantees—such as authentication, authorization, data integrity, privacy
boundaries, or compliance rules already required by the repository—remain valid spec clauses even
when a user never mentions them in a happy-path walkthrough; cite the concrete safety or policy
boundary they protect. Keeping internal classes out of specs and rejecting operational retry/sandbox
machinery are separate specification checks.

## Example

A product plan for a workspace notification digest defines two supported user situations (daily
summary email for active workspaces, and no email when there were zero events), one default (`09:00`
workspace timezone), and one realistic failure (invalid recipient address rejected on save). When
deriving `spec.md`, the author includes only the obligations needed for those exact behaviors—and
explicitly cuts three speculative proposals raised during drafting (per-channel custom schedules,
digest localization overrides, and automatic bounce-retry queues) because none maps to a product
expectation in this phase.
