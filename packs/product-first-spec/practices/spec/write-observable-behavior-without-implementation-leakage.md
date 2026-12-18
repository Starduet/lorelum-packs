---
anti_patterns:
  - description: Naming internal classes, helper functions, third-party libraries, or internal execution order inside a behavioral spec couples the contract to one implementation and makes harmless refactors look like breaking changes.
    id: product-first-spec.spec.implementation-leaked-into-contract
    name: Internal implementation leaked into behavioral spec
    severity: warn
applies_when: reviewing or writing individual clauses inside a behavioral specification (either a long-lived canonical spec or a change-scoped delta spec) and deciding via external observability whether a clause belongs in the contract or describes internal classes, libraries, or algorithms that belong in technical design
id: product-first-spec.spec.write-observable-behavior-without-implementation-leakage
severity: warn
stage: spec
tech_stack:
  - spec-driven-development
title: Specify Externally Observable Behavior, Not Internal Implementation
---

## When to apply

Use this Practice while writing or reviewing clauses inside a behavioral specification (`spec.md`,
whether a repository's long-lived canonical capability spec or a change-scoped delta spec). Apply it
to keep every clause strictly black-box observable and to ensure every newly introduced capability
opens with a clear user-facing purpose.

## Guidance

1. **Apply the external-substitution test to every clause:** Ask, "If we replaced an internal class,
   helper function, library, cache structure, or internal call sequence without changing anything an
   external user, API caller, or Agent can observe, would this sentence become false?" If yes, move
   that detail out of the behavioral spec into the technical design document (`design.md` or
   equivalent).
2. **State a substantive capability purpose:** For every new capability spec, open with a concrete
   purpose section (such as `## Purpose`) explaining what user or caller problem the capability
   solves and what external boundary it defends—never a bare label or internal module description.
3. **Express project-wide product invariants as observable boundaries:** When a repository enforces
   fixed product constraints (for example, supported integration protocols, privacy boundaries, or
   single-binary distribution), state them in terms of externally observable guarantees and
   forbidden public surfaces rather than internal implementation patterns.

Stop when every remaining sentence in the behavioral spec is verifiable from outside the
implementation boundary, and every internal choice lives in technical design. When you need a
starter skeleton to adapt, copy the
[behavioral spec template](resource:assets/behavioral-spec-template.md) into your active change
directory before editing.

## Anti-pattern

A specification for local diagnostic logging states: "The `LogRingBuffer` class SHALL wrap `pino`
with a `MutexMap` and flush entries on a 250ms `setInterval` timer." Six months later, the team
switches to a synchronous file writer that produces the exact same JSONL log files, rotation sizes,
and CLI `logs` output. Because the spec encoded internal class and library names, a zero-impact
refactor appears to violate the spec.

## Why

A behavioral spec is a long-lived contract that must survive internal rewrites and guide black-box
verification. Encoding internal classes or libraries either freezes suboptimal code or trains
engineers to ignore specs as stale implementation notes.

## Exceptions and boundaries

When an interface, wire format, or file format IS the externally observable contract—such as a
public CLI flag, HTTP status code, JSON response schema, on-disk format read by users, or supported
protocol—naming those exact identifiers belongs in the spec. Do not strip public contract names in
the name of avoiding implementation details.

## Example

A capability spec for an idle-model memory manager opens with a `## Purpose` section explaining that
the capability releases local model memory after inactivity so long-running developer sessions do
not retain unused RAM while preserving transparent recovery on the next request. Its clauses specify
only observable behavior: after the configured idle window with no active requests or leases, model
status transitions to unloaded and resident memory is released; a subsequent request reloads or
returns the standard loading status without altering the JSON response shape. Timer wheels,
reference counters, and worker shutdown hooks stay in technical design.
