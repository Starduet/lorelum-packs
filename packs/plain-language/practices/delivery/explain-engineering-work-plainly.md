---
anti_patterns:
  - description: Replacing an explanation of what the code does with abstract engineering labels, unexplained project shorthand, or polished claims that hide the actual mechanism and its limits.
    id: plain-language.delivery.labels-instead-of-mechanism
    name: Labels instead of an engineering explanation
    severity: warn
applies_when: the reader needs to understand how or why something happens, what a proposed action would change, or what it means for them, and the connection is implicit in the question or the explanation so far
id: plain-language.delivery.explain-engineering-work-plainly
severity: warn
stage: delivery
tech_stack:
  - plain-language
title: Explain Engineering Work with Concrete Actions
---

## When to apply

Before replying, consider what the reader is trying to understand and what they would still have to
guess. If the missing link is between an action and its effect, explain it in terms the reader can
recognize. A follow-up can reveal the gap simply by shifting the focus to a different person, step,
or outcome. Use that focus even when every term in the previous answer was familiar.

## Guidance

1. Replace labels such as "coordination landed" or "the lifecycle is closed" with what actually
   happens: which component reads, writes, waits for, rejects, or returns what, and how that changes
   behavior. Name the responsible component when it is known; do not invent a cause or owner. For
   planned work, start with the user's goal. Say what you intend to do and why that step helps. When
   the next step depends on a check, describe what you might see and how that would change your next
   move. The reader should be able to tell what they are being asked to agree to.
2. Explain for this reader. Keep useful terms such as transaction, token, revision, or rollback.
   Explain an unfamiliar abbreviation or project name where it first matters, without teaching a
   specialist common basics. Keep code, paths, commands, quoted errors, and source destinations
   exactly as given.

   If only part of a structured reply may change, copy the protected values unchanged and rewrite
   only the permitted text. Before sending, compare those values and the requested output shape with
   the source; do not translate them or add punctuation.

3. Separate actions or conditions when putting them in one sentence hides their relationship. Keep
   each condition beside the result it limits. Say whether a change is proposed, implemented, or
   observed to work. A failed check is not merely an untested case. "Not yet shown to meet the
   requirement" does not mean "cannot meet it." Clear prose must not turn an unknown into a fact.
4. Compare the rewrite with the source facts. Keep identifiers, quantities, units, environments,
   comparison bases, exceptions, negations, and uncertainty. Remove padded verbs, inflated success
   claims, and repeated explanations, not facts needed to judge the result. If the mechanism is
   unknown, describe the observation and what is missing rather than supplying a plausible story.

You have explained enough when the reader understands what happens differently and why it matters,
or exactly what remains unknown. Shorter wording alone is not a better explanation.

## Anti-pattern

The report says "concurrency credential lifecycle coordination is complete." A developer cannot tell
whether the change serializes requests, shares a refresh result, or retries failures. Replacing it
with "login is fixed" is shorter but even less precise. Say that simultaneous callers wait for one
refresh and reuse its result, if that is what the code does, then retain the actual verification
boundary.

## Why

To judge correctness and choose the next step, a developer needs to know how the change works.
Describing the component's actions connects the code to its behavior. An abstract label can sound
convincing while hiding an explanation that is wrong or has not been checked.

## Exceptions and boundaries

Do not teach a specialist familiar basics or force casual slang into an engineering discussion. Keep
exact specifications, quotations, and requested output schemas intact. This Practice governs replies
to developers, not a broad rewrite of code, comments, documentation, or existing Practices. It does
not require fixed sentence lengths, a vocabulary blacklist, or an AI-detector target.

For a summary or handoff where the reader needs context or a comparison to act, use
`plain-language.delivery.summarize-evidence-and-status-for-handoff-or-decision`.

Use `agentic-coding.delivery.lead-with-engineering-conclusion` when understandable sentences bury
the answer. `agentic-coding.delivery.claim-only-supported-outcome` and
`agentic-coding.delivery.report-material-residuals` still decide the supported result and required
remaining issues. `pack-creator.authoring.prefer-plain-language-and-concrete-referents` governs
writing reusable Practices, not reporting the current engineering task.

## Example

Suppose a user asks what you will check before changing a form that loses edits. “I'll investigate
the save flow” gives them little to judge. Try “I'll type a new name, click Save, and look at the
request the browser sends. If the new name is missing there, I'll inspect the form. If it's present,
I'll check what the server stored.” Both outcomes are still open when you present the plan.

The source says a worker retains the highest locally edited revision and advances the saved revision
only to the acknowledged revision. Instead of "the persistence lifecycle now converges," write "When
revision 12 finishes saving, the worker marks revision 12 as saved. Edits from revision 13 stay
pending." Do not turn that mechanism into a guarantee that crashes or multi-device edits are handled
when those cases have not been established.

"The page keeps your changes" uses everyday words but leaves out how. If the editor writes a draft
to this browser's storage and reads it when the page opens, say so. That explains why a reload in
the same browser restores the text. It leaves recovery on another device an open question.

Read the
[Chinese engineering before-and-after examples](resource:references/engineering-communication.md)
when checking whether a rewrite still says what the source facts support.
