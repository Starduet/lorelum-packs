---
anti_patterns:
  - description: Merging accidentally similar code blocks that evolve for different business reasons—or duplicating one shared business rule across entry points so policy changes drift out of sync.
    id: anti-slop.evolution.wrong-dry-or-policy-drift
    name: Premature DRY coupling or copy-paste policy drift
    severity: warn
applies_when: noticing two similar code blocks or formulas across modules and deciding whether to extract a shared rule or keep them separate based on whether they must change together
id: anti-slop.evolution.share-rules-that-change-together
severity: warn
stage: evolution
tech_stack:
  - software-engineering
title: Share Rules That Change Together, Separate Accidental Similarity
---

**Decision:** Unify two similar code blocks only when they express the exact same business decision
and must move in lockstep; keep them separate when their similarity is accidental and their reasons
to change can diverge independently.

- **Unify when one business rule governs both:** If web checkout and mobile checkout both enforce
  the same 7-day refund eligibility policy, share one authoritative rule so a future policy update
  cannot drift across platforms.
- **Keep separate when similarity is coincidental:** If a 7-day refund window and a 7-day free trial
  happen to use the same date arithmetic today, keep them separate—marketing changing the trial
  length must never risk breaking refund accounting or forcing branch flags into a shared helper.
- **Test with the lockstep question:** Ask "If policy A changes next quarter, MUST policy B change
  identically?" Share on a clear "yes"; duplicate intentionally on "no" or "maybe."

**Limits:** Distinct from `agentic-coding.implementation.inspect-and-reuse-existing-capability`
(checking whether a helper or library already exists before writing new code) and
`agentic-coding.implementation.place-shared-cross-boundary-rules-in-owning-component` (deciding
which component owns a cross-boundary rule); this Practice decides whether two similar pieces of
logic belong to one rule or two independent ones. Sharing pure, domain-neutral math or formatting
primitives (such as `addDays`) is safe when they carry zero business policy. Stop once shared
business decisions live in one place and accidentally similar domain rules remain decoupled.
