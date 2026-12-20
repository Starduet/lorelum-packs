---
anti_patterns:
  - description: Bolting boolean flags or mode enums onto an existing function until its core invariants, side effects, and return contract split across tangled conditional branches.
    id: anti-slop.evolution.boolean-flag-soup
    name: Growing flag soup across diverging flows
    severity: warn
applies_when: extending an existing function, endpoint, or module for a new workflow variant or operating mode and deciding whether to add a boolean flag/mode enum or split into separate entry points
id: anti-slop.evolution.split-diverging-flows-instead-of-flag-soup
severity: warn
stage: evolution
tech_stack:
  - software-engineering
title: Split Diverging Flows Instead of Growing Flag Soup
---

**Decision:** When a new variant alters core semantics—different invariants, side effects,
permissions, or return shapes—split it into a separate entry point and share mode-agnostic rules and
helpers (free of caller-mode branching) instead of adding boolean flags or mode enums to an existing
function.

- **Spot semantic forks vs. parameter tweaks:** A parameter like `pageSize`, `sortOrder`, or
  `timeoutMs` tunes one uniform flow; a flag like `isDryRun`, `skipAuth`, `asAdmin`, or
  `mode="bulk_import"` changes what the operation guarantees and invites combinatorial branch bugs.
- **Split at the entry point, share mode-agnostic helpers:** Create explicit callers/functions
  (e.g., `previewInvoice` vs. `issueInvoice`) that compose shared rules and helpers with stable
  contracts and no caller-mode branching (such as pricing/tax rules, formatting, validation) rather
  than threading `if (isDryRun)` checks down five call frames.
- **Eliminate hidden caller coupling:** Callers of flow A should not have to read or test branches
  invented solely for flow B.

**Limits:** Keep an option parameter when the core invariant, side-effect model, and output contract
stay identical and the flag only selects a local knob (e.g., `caseSensitive`, `limit`). Do not split
purely to hide two lines of trivial formatting if both callers share the exact same lifecycle. Stop
once each semantically distinct flow has its own clear entry point and shared helpers remain free of
caller-mode branching.
