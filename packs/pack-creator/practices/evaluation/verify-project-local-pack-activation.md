---
anti_patterns:
  - description: The author validates a Pack directory in isolation and assumes it wins in the intended child directory, or uses one semantic result as proof while never checking the current context, same-ID winner, Store escape hatch, or generated-file boundary.
    id: pack-creator.evaluation.isolated-pack-pass-as-context-proof
    name: Isolated Pack pass reported as context activation
    severity: warn
applies_when: a repository-local Pack or child overlay has been authored, and the maintainer must verify that the intended working directory resolves the current Practices, inheritance, and fallback behavior without treating index state as source evidence
id: pack-creator.evaluation.verify-project-local-pack-activation
severity: warn
stage: evaluation
tech_stack:
  - lorelum-pack-authoring
title: Verify a Project-Local Pack in Its Real Context
---

## Guidance

**Decision:** After validating a local Pack root, verify activation from the real parent and child
working directories using `lore context status`, keyword queries, and `lore get`—never infer active
precedence from isolated `lore validate` or stale semantic-index results. Directory discovery,
parent-child folding, same-ID winners, and repo cache hygiene can fail independently of Pack syntax.

- **Validate source first:** Run `lore format` and `lore validate` on each Pack root to establish
  clean structure and strict diagnostics.
- **Verify active context without a model:** From the real target working directory, run
  `lore context status` to confirm layer state and warnings, then run a natural `--mode keyword`
  query plus `lore get <practice-id>` to confirm the active canonical Practice content.
- **Check overlay inheritance and Store escape hatch:** For a child overlay, verify both a same-ID
  Practice (child wins) and a parent-only Practice (remains inherited). When Store fallback is part
  of the contract, run a focused `--no-project` check to confirm Store-only isolation.
- **Audit `.lorelum/` cleanliness:** Confirm `.lorelum/` contains only authored config and canonical
  Pack sources—no derived cache, vector, model, or operation files.

## Exceptions and boundaries

**Limits:** Automated tests running from another working directory may pass `--project-root`
pointing directly to the directory containing `.lorelum`. A semantic smoke test may follow keyword
checks, but missing models or unbuilt indexes are lifecycle states rather than source-loading
failures. Omit `--no-project` when Store fallback is outside the local Pack's contract. Stop once
structure passes and target-directory activation is verified, without claiming semantic ranking or
Registry installability.
