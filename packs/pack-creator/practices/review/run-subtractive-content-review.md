---
anti_patterns:
  - description: Merging or deleting Practices merely to reduce file count can erase different decision moments, while leaving concise but generic guidance that retrieves broadly and helps with neither decision.
    id: pack-creator.review.shorter-pack-as-better-pack
    name: Shorter Pack treated as a better Pack
    severity: warn
applies_when: a draft Pack has complete Practices, and the author must remove generic advice, repeated rules, artificial examples, or unnecessary ceremony without erasing distinctions that should retrieve separately
id: pack-creator.review.run-subtractive-content-review
severity: warn
stage: review
tech_stack:
  - lorelum-pack-authoring
title: Remove Content That Does Not Change a Decision
---

## Guidance

**Decision:** Before translation or release, cut every sentence, boilerplate section, and ceremony
that does not change a reader's decision while enforcing concrete context budgets—never merge or
delete Practices solely to shrink file count. Noise competes for retrieval attention and bloats
every prompt, whereas over-merging erases distinct decision moments and leaves generic advice that
helps neither query.

- **Delete non-decisive prose in isolation:** Read each Practice alone and remove any sentence whose
  deletion leaves the action, judgment, stop condition, exception, or causal reason
  unchanged—including generic engineering praise, decorative examples, repeated warnings, and tool
  ceremony.
- **Enforce concrete context and retrieval budgets:**
  - Keep `pack.yaml` `description` concise (<= 650 chars) as a routing trigger only, since it loads
    on every SessionStart.
  - Keep Practice bodies high-density (soft ceiling <= 3,200 UTF-8 bytes) so retrieved entries stay
    scannable without bloating context.
  - Bound multi-Practice workflows to a small retrieval budget and require each `lore get <id>` to
    run as its own standalone command (in parallel when supported, never chained with `;`, mixed
    with file dumps, or piped to truncation).
- **Promote mechanical checks to scripts/CI:** Move repeatable mechanical invariants—broken links,
  YAML syntax, README stage counts, local-path/secret hygiene, and baseline diffs—into deterministic
  scripts or CI gates instead of spending Practice prose on them.
- **Preserve distinct retrieval targets:** Compare neighbors before merging; keep both whenever a
  realistic query should select one and not the other, and sharpen that boundary in `applies_when`
  and Guidance.

## Exceptions and boundaries

**Limits:** Retain brief context needed by a cold reader to understand an action or exception, and
allow two standalone Practices to repeat a shared fact when each must work alone (without
duplicating the same decision). Subtractive review does not replace checking whether the Pack
targets the right domain decisions or running contrasting retrieval tests. Stop when every remaining
part changes a decision and each Practice answers a distinct retrieval need.
