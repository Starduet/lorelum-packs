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

**Decision:** State defaults, override precedence, explicit user consent, state ownership, migration
impact, unchanged contracts, and non-goals in plain product language inside the product plan before
implementation starts.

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
- **Unchanged contracts and non-goals:** List existing commands, endpoints, JSON shapes, exit codes,
  UI flows, and saved layouts that stay untouched, followed by tempting adjacent features
  deliberately excluded from this phase.

**Limits:** If a change adds no persisted state or configurable defaults (such as a
contract-preserving internal refactor), state that in one line and focus on the unchanged-contracts
list rather than padding empty tables. Repository security policies remain authoritative when they
mandate an extra approval step for destructive production actions.
