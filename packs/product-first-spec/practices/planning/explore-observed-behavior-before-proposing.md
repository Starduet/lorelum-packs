---
anti_patterns:
  - description: Trusting stale `openspec/` proposals over real code, trying to browse or document an entire messy repository before framing one change, asking users facts verifiable on disk, or treating clarifying answers as permission to edit code wastes turns and anchors plans on fiction.
    id: product-first-spec.planning.speculative-interview-or-premature-edits
    name: Stale-doc trust, unfocused archaeology, or premature edits during exploration
    severity: warn
applies_when: exploring an open-ended feature idea, diagnosing a messy or undocumented legacy workflow, reconciling conflicting repo docs and code, or clarifying requirements with a user before opening a Behavior Brief or editing code
id: product-first-spec.planning.explore-observed-behavior-before-proposing
severity: warn
stage: planning
tech_stack:
  - spec-driven-development
title: Trace One Real Call Chain and Tag Observed Reality Before Proposing
---

**Decision:** Ground discovery in real code and runtime behavior over stale docs, trace one complete
entry-point chain in messy repositories, tag facts into four explicit states, resolve blocking
product questions in dependency order, and keep exploration strictly separate from code or file
writes.

- **Code and runtime beat stale proposals:** Inspect the actual entry point, relevant source, tests,
  schemas, and active config first. Treat historical archives, old `openspec/changes/` folders, and
  unverified design docs as non-authoritative background—if docs and code disagree, record the
  conflict rather than trusting the more detailed document.
- **Trace one complete chain in messy repos:** When a codebase is large or undocumented, follow one
  concrete user/API/CLI call chain end to end (entry → core logic → persistence/side effects →
  visible output) instead of scanning the whole repo or attempting to backfill full capability specs
  for untouched legacy modules.
- **Separate four evidence states explicitly:**
  - _Observed:_ Current external behavior, callers, and legacy quirks confirmed from code, tests, or
    live runs.
  - _Required:_ User outcome, active compatibility contract, or acceptance obligation this phase
    must meet.
  - _Proposed:_ New or changed external behavior recommended for this change.
  - _Deferred:_ Unproven ideas or adjacent work outside this phase.
- **Clarify in dependency order without editing:** Never ask facts verifiable on disk. Resolve user
  outcome, external compatibility, and hard constraints before internal abstractions, offering a
  grounded recommendation with trade-offs when evidence supports one. Answering a clarifying
  question during discovery is **not** permission to edit code or scaffold files—confirm scope
  first.

**Limits:** When the user gives an explicit, unambiguous implementation task inside an existing
contract, skip exploratory interviews—verify the affected call chain and execute directly. Read-only
inspection and search never require confirmation; hold back only code or persistent file writes
during exploration.
