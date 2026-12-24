---
anti_patterns:
  - description: The summary assumes the reader knows the work so far and omits the facts or comparison they need to decide.
    id: plain-language.delivery.summary-without-the-needed-context
    name: Report accurate details that do not answer the question
    severity: warn
applies_when: the reader needs an account of work so far to interpret a result, make a decision, or carry the work forward, and needs context about what was compared, observed, or left open
id: plain-language.delivery.summarize-evidence-and-status-for-handoff-or-decision
severity: warn
stage: delivery
tech_stack:
  - plain-language
title: Summarize Engineering Work for the Reader's Decision
---

## When to apply

Use this when the reader asks what the work so far means for them or someone taking it over. They
may express the need through the decision they face. Read their latest question alongside the
earlier work and bring together the facts they need to use it.

## Guidance

Work out what the reader wants to know or do with the summary. Use the latest question and intended
audience to choose what to include. Give the answer with the facts that change it, even if they
appeared earlier. For a comparison, say what was measured, what criteria determined the result, and
what it was compared with. If a necessary comparison is missing, say what the evidence cannot
answer. Leave out steps and background that do not help the reader use the answer.

For a handoff, name what the recipient is picking up, where the last check stopped, and what result
would let them finish. Make the note usable without the chat. When someone asks for the results
again, find the question the earlier reply left open and answer it with the relevant comparison or
limitation.

## Anti-pattern

Asked whether reranking is worth keeping, the agent gives the hit rates for two reranker settings.
Both numbers are accurate, but neither says how direct retrieval performed. Changing the wording or
moving the numbers to the top still leaves the question unanswered.

## Why

The agent has seen the entire investigation. The reader needs only the facts that let them interpret
the result or act on it, and may not know which evidence came from which run.

## Exceptions and boundaries

A narrow question may need only one sentence. Use this for reporting work and evidence already in
hand. For a new design question, use guidance for the decision itself. For wording that hides how a
component works, use `plain-language.delivery.explain-engineering-work-plainly`. Do not infer
missing measurements or present a test result as broader evidence than it is.

If the report already contains the answer and its basis but makes the reader scroll through the
investigation to find them, use `agentic-coding.delivery.lead-with-engineering-conclusion`.

## Example

If the same 50 queries were run both ways: “Reranking found at least one relevant result in the
first five on 31 of 50 queries, versus 22 of 50 for direct retrieval. This measures relevance on the
test set, not whether users solved their tasks.” If only the two reranker settings were tested, say
the comparison with direct retrieval is still unknown.

A handoff for the same trial might say, “The search team ran both reranker settings on the 50 saved
queries. The direct-search column is still empty. Monday's maintainer owns running direct search on
that set and counting queries with a relevant result in the first five. Once both columns use that
measure, the team can compare them.”
