---
anti_patterns:
  - description: Preserving source jargon because it sounds authoritative, even though readers and translators cannot map the words to one observable action or object.
    id: pack-creator.authoring.abstract-language-as-precision
    name: Abstract language mistaken for precision
    severity: warn
applies_when: a Practice uses abstract nouns, compressed jargon, or coined terms where the author could name the actual person, artifact, action, or observable state
id: pack-creator.authoring.prefer-plain-language-and-concrete-referents
severity: warn
stage: authoring
tech_stack:
  - lorelum-pack-authoring
title: Use Plain Words for Concrete Things
---

## Guidance

**Decision:** Name the concrete actor, artifact, action, and observable result in plain words
instead of abstract nouns, compressed jargon, or coined category labels. Concrete referents make
guidance immediately actionable and prevent different readers or translations from acting on
conflicting interpretations of the same impressive phrase.

- **Lead with situation and action:** Start with what the reader recognizes and what to do to which
  file, data, or system—not a taxonomy or comparison to other Practices. Place cross-Practice
  distinctions after the core action and only where they change the choice.
- **Prefer plain sentences over coined labels:** Clarify necessary unfamiliar technical terms inline
  where they first appear and use them consistently; do not coin a term just to define it or add
  boilerplate intros and summaries.

## Exceptions and boundaries

**Limits:** Keep standard domain terms when practitioners use them consistently and the distinction
matters, and keep exact legal or regulatory phrasing while explaining the operational object or
action it governs. Never replace precise technical wording with a longer, vaguer paraphrase. Stop
when readers and translators can identify the situation, action, and expected result without
decoding abstract nouns.
