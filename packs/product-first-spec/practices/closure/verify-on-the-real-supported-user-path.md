---
anti_patterns:
  - description: Closing a spec-driven change and promoting change-scoped delta specs into canonical specs on the strength of mocked unit tests or schema linters alone leaves real packaging, permissions, and end-to-end UX defects hidden until users hit them.
    id: product-first-spec.closure.unit-tests-substituted-for-real-path-acceptance
    name: Unit tests or schema checks substituted for real-path acceptance
    severity: warn
applies_when: implementation and automated unit suites for a spec-driven change are green, and the author must decide what end-to-end verification on a real built artifact or supported runtime environment is required before closing the change and promoting change-scoped specs
id: product-first-spec.closure.verify-on-the-real-supported-user-path
severity: warn
stage: closure
tech_stack:
  - spec-driven-development
title: Verify Product and Failure Paths on a Real Supported Environment Before Closure
---

## When to apply

Apply this Practice before marking a formal change complete, checking off final acceptance criteria,
or merging its change-scoped delta specs into the repository's long-lived living capability specs
(`specs/` or equivalent). Do not treat passing unit tests, mocked handlers, or spec-format
validators as proof that the shipped user journey works end to end.

## Guidance

1. **Exercise the product plan end to end on a real supported environment:** Using the actual
   compiled binary, deployed staging service, or built application in a real supported installation
   or runtime layout (not mocked unit harnesses), run:
   - the full normal happy path from the product plan (`product.md` or equivalent), checking real
     outputs, status or exit codes, and resulting state;
   - each distinct supported user situation declared in the product plan that is reachable in the
     test environment; and
   - the key realistic failure and recovery paths, confirming authoritative user data and prior
     working state remain intact and that the single documented next step actually works.
2. **Back every behavioral spec scenario with appropriate evidence:** Verify each `WHEN`/`THEN`
   scenario from the change-scoped spec via real-path execution or targeted automated tests
   appropriate to its boundary, with real-path execution proving the integrated user flow.
3. **Update living specs only after verification closes—or state gaps explicitly:** Merge reviewed
   delta specs into living capability specs and retire the temporary change plan only after
   real-path checks pass. If a supported platform or external path cannot be exercised locally,
   record the exact unverified boundary explicitly rather than claiming full acceptance.

Stop when real-path evidence confirms both happy and key realistic failure flows—or every remaining
unverified boundary is recorded honestly before closure.

## Anti-pattern

A developer finishes a CLI self-update change. All 42 mocked unit tests pass and the spec linter
reports zero schema errors, so the developer closes the change and merges the delta spec into
canonical specs. On the first release, the compiled Windows binary fails to replace itself because a
running executable is file-locked—a packaging defect that mocked filesystem tests never observed and
a single real-path run on the compiled binary would have caught immediately.

## Why

Unit tests and schema checks verify isolated functions and Markdown structure, not the assembled
binary, deployment packaging, file permissions, wire responses, and terminal or UI output users
actually face. Promoting unverified change-scoped specs into canonical specs turns broken behavior
into official repository truth.

## Exceptions and boundaries

When a change spans a target platform or external integration unavailable on the current workstation
(for example, macOS installer signing tested from a Linux machine), run every reachable real path
locally, delegate the missing platform to CI or a real target host, and document that split
explicitly before closure. Never use local mocks to claim a cross-OS or external-service path was
verified.

## Example

Before closing a change that adds structured empty-search diagnostics to a local package-search CLI,
the author builds the compiled binary, installs it into an isolated local data directory matching
the real install layout, and runs three live commands: querying an empty catalog, querying before
the search index is built, and querying a non-matching term in both default text and `--json` modes.
The author checks exact stdout, stderr, and exit codes against the product plan and delta spec, then
triggers one realistic failure (a malformed config file) to confirm existing catalog data stays
untouched and the printed recovery command succeeds. Only then are the delta specs merged into
canonical specs.
