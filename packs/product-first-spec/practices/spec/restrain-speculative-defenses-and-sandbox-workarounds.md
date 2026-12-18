---
anti_patterns:
  - description: Writing automatic retry loops, self-healing daemons, background pollers, extra confirmation gates, or test-sandbox degraded modes into a behavioral spec turns temporary harness limits or hypothetical faults into permanent product complexity.
    id: product-first-spec.spec.speculative-defenses-and-sandbox-requirements
    name: Speculative defenses or sandbox workarounds written into the spec
    severity: warn
applies_when: an author or reviewer is considering adding automatic retries, self-healing loops, background polling, extra persisted state machines, redundant confirmation gates, or restricted test-sandbox fallback modes into a behavioral specification, and must decide what to cut without weakening core data or privacy safety
id: product-first-spec.spec.restrain-speculative-defenses-and-sandbox-workarounds
severity: warn
stage: spec
tech_stack:
  - spec-driven-development
title: Keep Specs Free of Speculative Defenses and Sandbox Workarounds
---

## When to apply

Apply this Practice when drafting or reviewing a behavioral specification (`spec.md` or equivalent)
that has started accumulating defensive machinery—automatic retry loops, background health pollers,
self-healing state machines, extra interactive confirmation gates, or degraded fallback modes
invented because an isolated CI or agent sandbox lacked normal network, loopback, or home-directory
permissions.

## Guidance

1. **Specify for the normal supported operating environment:** Base behavioral contracts on the real
   runtime environment users and Agents actually run in. Do not turn artificial restrictions of a
   locked-down test sandbox (such as blocked loopback sockets or read-only home directories) into
   product requirements, degraded fallback states, or acceptance criteria.
2. **Cut preemptive defensive machinery for hypothetical faults:** Reject automatic recovery loops,
   multi-attempt retries, background watchers or pollers, extra persisted state machines, and
   redundant confirmation prompts unless a realistic failure reachable in normal supported
   environments causes material harm that simpler explicit error handling cannot contain.
3. **Prefer explicit bounded failure over hidden self-healing:** When a failure is rare or belongs
   to a non-critical capability, specify a clean, bounded error or isolated skip rather than
   introducing background repair processes or implicit fallback paths that every future release must
   maintain.

Stop when every defensive requirement remaining in the behavioral spec directly addresses a
realistic, reachable user failure or a non-negotiable safety floor, with zero sandbox workarounds or
speculative machinery left behind.

## Anti-pattern

While drafting a local background-indexer spec, an agent runs tests inside a restricted CI container
where binding `127.0.0.1` fails. To make tests pass inside that container, the author adds a
`sandbox-degraded` operating mode, a three-attempt exponential retry loop, and a background
file-watcher polling thread into `spec.md`. Real users run on ordinary workstations where loopback
binding works, yet every normal invocation now carries permanent state branches, startup overhead,
and extra surface area invented solely for a test container.

## Why

Every fallback mode, retry loop, background poller, and confirmation prompt written into a
behavioral spec becomes a permanent public commitment that must be implemented, tested, documented,
and supported across upgrades. Designing contracts around sandbox restrictions or imagined faults
adds lasting complexity without protecting real users.

## Exceptions and boundaries

Restraint trims speculative machinery—never core safety floors. Keep requirements that defend these
three non-negotiable guarantees:

- **Authoritative data integrity:** realistic errors preserve authoritative user data (configs,
  databases, saved records) and leave no half-written state—for example, atomic replacement on
  interrupted writes.
- **No silent risky guesses:** the system refuses to guess silently when guessing could overwrite
  data, weaken security, or break a public contract.
- **Default privacy boundary:** local logs, runtime state, and queries do not transmit user privacy
  or project contents to external hosts by default without explicit user action.

If a product explicitly promises offline or locked-down enterprise operation as a declared product
requirement, treat that environment as a real supported user situation rather than an artificial
test sandbox.

## Example

During spec review for a local developer telemetry-free diagnostics command, a reviewer suggests
adding a background log-repair daemon, three automatic write retries, and a fallback read-only-home
mode to appease an isolated CI container. The author rejects all three from `spec.md`: if a disk
error blocks appending a diagnostic log, the command skips log emission without retrying and
completes the primary user action normally. Meanwhile, the spec keeps its hard safety boundaries
intact—atomic config updates on write, and token redaction with zero outbound transmission of
project files unless the user explicitly exports a bundle.
