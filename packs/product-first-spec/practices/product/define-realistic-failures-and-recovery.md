---
anti_patterns:
  - description: Documenting common failures only as "returns an error" while padding the plan with improbable edge cases leads implementers to default to in-place writes and raw error bubbling, leaving users with corrupted state or blocked primary workflows.
    id: product-first-spec.product.unspecified-or-unrealistic-failure-paths
    name: Missing recovery guarantees or fabricated failure modes
    severity: warn
applies_when: defining user-facing error handling and recovery in a product experience plan and deciding which realistic failures to cover, what data-safety and recovery guarantees each needs, and how to keep auxiliary feature failures from blocking the primary workflow
id: product-first-spec.product.define-realistic-failures-and-recovery
severity: warn
stage: product
tech_stack:
  - spec-driven-development
title: Specify Realistic User Failures, Data Safety, and One Actionable Next Step
---

## When to apply

Use this Practice when defining error behavior in a product experience plan (`product.md` or
equivalent). Focus on failures users genuinely hit in normal supported environments so every real
failure leaves existing user work safe and gives the caller one clear way forward.

## Guidance

1. **Cover realistic failures users actually encounter:** Focus on common real-world faults—missing
   files, offline or timed-out networks, malformed input, permission denial, version or schema
   mismatch, or interrupted transfers. Do not pad the product plan with low-probability hypothetical
   disasters.
2. **State three facts for every listed failure:**
   - **Visible outcome:** The exact observable error message, HTTP status or error code, or exit
     status.
   - **Existing data and working state:** Explicitly guarantee that authoritative user data (such as
     user configs, databases, or saved records, as opposed to disposable caches) and any prior
     working installation or service state remain intact and usable, with no half-written files or
     partial mutations left behind.
   - **One actionable next step:** Name one concrete command, request, or UI action the user can
     take next, rather than vague advice like "check your setup."
3. **Never guess silently across safety boundaries:** When guessing could overwrite or lose user
   data, weaken security or privacy, or violate a public contract, stop with an explicit error
   instead of silently falling back.
4. **Isolate non-critical auxiliary failures from the primary workflow:** When a secondary feature
   fails—such as a passive update check, optional analytics, or best-effort diagnostic
   logging—contain that failure so the user's primary command or request still succeeds cleanly.

Stop when every realistic failure states what the caller sees, guarantees authoritative data and
prior working state survive intact, provides one actionable next step, and prevents auxiliary faults
from blocking primary tasks.

## Anti-pattern

An engineer writing the product plan for a CLI installer copies a long defensive checklist of rare
OS edge cases—symlink loops, clock skew, and full inode tables—so the document looks thorough, while
summarizing ordinary mid-download network disconnects as "exit non-zero with error" because they
assume the HTTP library handles transport errors. During implementation, the downloader streams
straight onto the active binary path; when a user's laptop drops Wi-Fi mid-transfer, the tool leaves
a truncated binary on disk, dumps a raw stack trace, and breaks the previously working installation.

## Why

When a product plan omits data-preservation and recovery commitments for common failures,
implementers default to in-place writes and raw exception bubbling. Users judge failure handling by
whether their existing data survives intact and whether the message tells them the exact next
step—not by how many exotic failure modes appear in a planning table.

## Exceptions and boundaries

When authoritative data or configuration is already corrupted before the operation starts, the
system cannot always repair it safely; state clearly that the operation refuses to overwrite further
state and points to the single recovery or backup step. Deciding whether to reject speculative retry
loops, background pollers, or test-sandbox workarounds inside a formal behavioral spec is a separate
specification decision.

## Example

A product plan for a bulk CSV invoice importer in a billing web app specifies two realistic
failures: a malformed row in the uploaded CSV, and an upstream payment-gateway timeout while syncing
optional tax labels. For a malformed row, the UI shows the exact row number and column error,
returns HTTP `422`, commits zero partial invoices so existing billing records stay untouched, and
offers one action (`Fix row 14 and re-upload invoices.csv`). For the optional tax-label sync
timeout, the primary invoice import still succeeds with HTTP `200`, flags only the un-synced label
badge as pending, and provides a single `Retry tax sync` button without blocking invoicing.
