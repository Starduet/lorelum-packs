---
anti_patterns:
  - description: Editing localized IDs, triggers, decisions, or release behavior independently to improve one language creates two competing Pack meanings that can drift and retrieve differently.
    id: pack-creator.localization.localized-runtime-fork
    name: Localized copy becomes a second runtime Pack
    severity: warn
applies_when: canonical Practices are being translated for human readers, and the author must make the localized text natural and reviewable while keeping one canonical runtime identity and decision meaning
id: pack-creator.localization.localize-for-human-review-without-forking-runtime
severity: warn
stage: localization
tech_stack:
  - lorelum-pack-authoring
title: Localize for Human Review without Forking Runtime Meaning
---

## Guidance

**Decision:** Translate each Practice into natural target-language prose for human review while
preserving the canonical Practice's exact decision meaning, boundaries, and single runtime
authority. Idiomatic translations help domain reviewers catch flaws, whereas adding locale-only
rules or defaults forks one Practice ID into competing behaviors with no single source of truth.

- **Translate the decision, not English word order:** Preserve Practice and anti-pattern identities,
  triggers, required actions, stop conditions, exceptions, causal reasons, and example relationships
  while replacing idioms or opaque terms with clear target-language wording.
- **Keep localization outside runtime inputs:** Follow the repository's `i18n/<locale>/` mirror
  layout without copying runtime YAML frontmatter, sync canonical source digests (`lore i18n sync`),
  and have a target-language reviewer verify readability and fidelity against the canonical English
  file.
- **Fix rules upstream:** Whenever localized review reveals a missing threshold, unclear boundary,
  or needed rule change, update the canonical English file first and re-sync—never patch only the
  translation.

## Exceptions and boundaries

**Limits:** Literal sentence-for-sentence alignment is unnecessary. A short non-canonical note may
explain a foreign term or regulation name for local reviewers only when explicitly marked
non-canonical and incapable of altering the decision. Any region- or market-specific rule that must
affect runtime behavior belongs in its own canonical Practice or Pack with an explicit trigger. Stop
when every localized companion is current, natural to review, and traceable to one canonical
revision.
