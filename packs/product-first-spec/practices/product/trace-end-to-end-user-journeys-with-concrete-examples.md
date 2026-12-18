---
anti_patterns:
  - description: Summarizing a feature with abstract phrases like "shows a clear status" or tracing only one idealized run hides real wording, payload structure, and branching user situations until code is already written.
    id: product-first-spec.product.abstract-happy-path-without-examples
    name: Abstract journey with no concrete outputs or user variants
    severity: warn
applies_when: drafting a product experience plan for a user-facing, API-facing, or Agent-facing feature and deciding how concretely to walk the normal workflow, show verbatim output or payload examples, and cover distinct supported user situations
id: product-first-spec.product.trace-end-to-end-user-journeys-with-concrete-examples
severity: warn
stage: product
tech_stack:
  - spec-driven-development
title: Walk End-to-End User Paths with Concrete Outputs Across Key Scenarios
---

## When to apply

Use this Practice while writing the product experience plan (`product.md` or equivalent) for any
feature that humans, API callers, or AI Agents invoke directly—such as a CLI command, HTTP endpoint,
UI flow, or diagnostic surface. Apply it before writing technical specs or implementation tasks so
concrete experience choices drive the contract instead of trailing behind code.

## Guidance

1. **Trace the normal path from starting state to usable outcome:** Name the caller's starting
   environment or account state, the exact command, request, or UI action they perform, what they
   immediately observe, what decision they make (or why none is needed), and the usable state they
   reach afterward.
2. **Paste concrete output or payload examples, not prose summaries:** Whenever the change shapes
   terminal text, Agent-visible messages, UI copy, or machine-readable responses, include verbatim
   text and JSON snippets showing actual wording, field names, and structure. Show human-facing copy
   and Agent- or machine-facing payloads separately when they differ.
3. **Cover meaningfully distinct supported situations:** Walk each supported case that genuinely
   changes what the user sees or decides—for example, first run versus repeat run, empty state
   versus populated match, different installation or authentication sources, or distinct supported
   platforms. Skip trivial input variations whose visible behavior is identical.

Stop when a reader unfamiliar with the codebase can trace the entire flow, picture the exact
outputs, and see how every materially different user situation behaves. When you need a starter
skeleton to adapt, copy the [product plan template](resource:assets/product-plan-template.md) into
your active change directory before editing.

## Anti-pattern

A web-app team plans an empty-state diagnostic panel for a workspace search page and writes: "When
search returns zero results, the UI explains why and suggests helpful next steps, and the search API
returns structured reason metadata." No verbatim UI copy or JSON response is shown, and the plan
ignores the difference between "workspace has no indexed documents yet," "background indexing is
still in progress," and "query terms matched nothing." During implementation, frontend and backend
engineers invent incompatible reason strings and redesign the API payload during QA.

## Why

Abstract adjectives like "helpful," "clear," or "structured" let every engineer and reviewer picture
a different interface. Verbatim journeys and real snippets expose wording ambiguities, field names,
and branching user states when fixing them costs a few lines of Markdown rather than API or UI
churn.

## Exceptions and boundaries

Purely background behavior with no direct response surface does not need fabricated CLI or UI
snippets; instead show the observable state readout or status payload that proves the change took
effect. Do not expand the scenario list into an exhaustive test matrix—include only user situations
that materially alter visible output or user decisions. Failure handling and defaults are governed
separately.

## Example

A product plan for a CLI plugin manager's `pkg update --check` traces a user starting from a
standalone binary installation: running `pkg update --check` prints exact human text showing current
version `1.2.0`, available version `1.3.0`, and the single command `pkg update --apply`; running
with `--json` prints a verbatim snippet with `"status": "update-available"`, `"currentVersion"`,
`"latestVersion"`, and `"canSelfApply": true`. The plan then walks a second materially different
situation—a user who installed via Homebrew—showing `"canSelfApply": false` and the exact
`brew upgrade` text instead of a self-update command.
