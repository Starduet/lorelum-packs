---
anti_patterns:
  - description: Leaving default precedence, explicit consent thresholds, state ownership, frozen legacy behavior, or deferred work implicit lets implementers add surprise prompts, break legacy callers, silently mutate user files, or expand scope without review.
    id: product-first-spec.product.implicit-defaults-consent-and-boundaries
    name: Implicit defaults, consent, frozen legacy boundaries, or deferred scope
    severity: warn
applies_when: a Behavior Brief introduces or alters defaults, configuration precedence, user-confirmed mutations, persisted state, or existing interfaces—or must declare which legacy behaviors stay frozen unchanged and which adjacent features are deferred
id: product-first-spec.product.specify-defaults-consent-state-ownership-and-unchanged-contracts
severity: warn
stage: product
tech_stack:
  - spec-driven-development
title: State Defaults, Consent, Ownership, Frozen Legacy Boundaries, and Deferred Work
---

**Decision:** State defaults, override precedence, explicit user consent, state ownership, migration
impact, frozen legacy boundaries, and `Deferred` non-goals (with reopening evidence) in plain
product language before implementation starts.

- **Defaults and precedence:** State what happens with zero flags or config, and which override wins
  when CLI flags, request parameters, env vars, project settings, and user settings disagree.
- **Explicit user consent without redundant prompts:** Name the exact action that authorizes
  stateful or external mutation. Passing an explicit mutating flag (e.g., `--apply`) or clicking a
  dedicated confirm action already expresses consent—do not bolt on a second interactive
  confirmation gate; conversely, read-only checks must never mutate state silently.
- **State ownership and migration impact:** Assign every created or updated file, cache, setting, or
  database record to one owning layer (user config, project workspace, local data store, package
  manager, or remote service) so callers know what survives uninstall, reset, or project switching.
  When changing defaults or stored formats, state whether existing users keep working unchanged or
  need an explicit migration step.
- **Frozen legacy boundaries & `Deferred` work:** Explicitly list existing commands, endpoints, JSON
  shapes, exit codes, UI flows, and legacy quirks deliberately frozen untouched so existing callers
  do not break. Park tempting adjacent capabilities under `Deferred`, naming the concrete evidence
  (real caller need, scale limit, or observed failure) required to reopen them later.

**Limits:** For a focused change that adds no persisted state or configurable defaults, state that
in one line and emphasize the frozen-legacy and `Deferred` lists rather than padding empty tables.
Repository security policies remain authoritative when they mandate an extra approval step for
destructive production actions.
