---
anti_patterns:
  - description: Leaving default precedence, explicit consent thresholds, state ownership, migration impact, unchanged contracts, or non-goals implicit lets implementers add surprise prompts, silently mutate user files, or expand scope without review.
    id: product-first-spec.product.implicit-defaults-consent-and-boundaries
    name: Implicit defaults, consent, ownership, and scope boundaries
    severity: warn
applies_when: a product experience plan introduces or alters defaults, configuration precedence, user-confirmed mutations, persisted state, or existing interfaces—or must declare which existing contracts remain unchanged and which adjacent features stay out of scope
id: product-first-spec.product.state-defaults-consent-ownership-and-invariants
severity: warn
stage: product
tech_stack:
  - spec-driven-development
title: State Defaults, Explicit Consent, State Ownership, and What Stays Unchanged
---

## When to apply

Apply this Practice whenever a change introduces default behavior, precedence rules, persisted
state, opt-in mutations, or touches areas near existing interfaces—as well as on internal refactors
that must declare which user contracts remain untouched. Write these boundaries in plain product
language inside `product.md` (or equivalent) before implementation begins.

## Guidance

1. **Explain defaults and precedence plainly:** State what happens with zero flags or configuration,
   and which override wins when command-line flags, request parameters, environment variables,
   project settings, and user settings disagree.
2. **Define what counts as explicit user consent:** Name the exact user action that authorizes a
   stateful or external effect, and avoid bolting on redundant prompts. For example, passing an
   explicit mutating flag such as `--apply` or clicking a dedicated confirm action already expresses
   consent—do not add a second confirmation gate; conversely, a read-only check must never mutate
   state silently.
3. **Assign persisted state to one owning layer and note migration impact:** For every file, cache,
   setting, or database record created or updated, state plainly which layer owns it—user config,
   project workspace, local data directory, external package manager, or remote service—so callers
   know what survives uninstall, project switching, or reset. When changing a default or stored
   format, state whether existing users keep working unchanged or need an explicit migration step.
4. **List unchanged contracts and explicit non-goals:** Enumerate the existing commands, endpoints,
   JSON response shapes, exit codes, UI flows, and saved data layouts that stay untouched, followed
   by tempting adjacent capabilities deliberately excluded from this phase.

Stop when a reader can tell what happens by default, what action authorizes mutation, which layer
owns every piece of state, how existing users are affected, what contracts stay unchanged, and what
this phase refuses to promise.

## Anti-pattern

A cache-cleanup product plan says only "adds a cleanup command with safe defaults." It never
clarifies whether dry-run or deletion is the default, whether passing `--apply` still prompts
interactively, whether project build caches are touched alongside user caches, or whether old JSON
fields stay intact. The developer adds an interactive prompt even when `--apply` is passed (breaking
automation scripts) and deletes project-local artifacts the user expected to keep.

## Why

Unstated defaults and state ownership turn into conflicting assumptions between engineers,
automation scripts, and end users. Naming explicit consent prevents both silent destructive writes
and redundant interactive friction, while stating unchanged contracts and non-goals blocks silent
regressions and scope creep.

## Exceptions and boundaries

If a change creates no persisted state and adds no configurable defaults—such as a
contract-preserving internal refactor—state that in one line and focus on the unchanged contracts
list rather than filling empty tables. Repository-specific security policies remain authoritative
when they mandate an extra approval step for destructive production actions.

## Example

A product plan for a workspace log-retention API states: default retention is `30` days when
unconfigured; precedence is per-workspace setting > organization policy > built-in `30`-day default.
Sending `PATCH /workspaces/{id}/retention` with an explicit `days` value is itself explicit consent
with no secondary confirmation token, while `GET` remains strictly read-only. Retention policies are
owned by the workspace configuration store and never alter exported audit archives in object
storage; existing workspaces without a saved value inherit the `30`-day default without manual
migration. Existing export endpoints, response schemas, and authentication headers stay unchanged;
legal-hold overrides and per-event-type retention tiers are explicitly listed as non-goals for this
phase.
