# Behavior Brief Starter

Use this as a flexible starting outline—not a mandatory form—inside a PR description, a conversation alignment block, or one temporary Markdown file. Structure serves judgment: answer the core questions in 15–35 lines for focused/legacy changes, and add the optional expansion sections only for 0->1 capabilities or multi-situation changes. Delete temporary brief files once the change ships (Git and PR history keep provenance).

---

## Focused / Brownfield Brief (default for existing codebases)

### 1. Goal & Observed Baseline
- **Observed (from real entry-point trace; write `none — new 0->1 capability` for greenfield features):** <current external behavior, relevant callers, and legacy quirks confirmed from code/tests/runs>
- **Required:** <user outcome, existing compatibility contract, or acceptance obligation this change must satisfy>
- **Proposed:** <the specific external behavior change>

### 2. Concrete Before -> After Example (or Proposed Input -> Output for 0->1)
Show verbatim inputs, copy, status/exit codes, or JSON payloads rather than vague adjectives:

```text
Before (Observed; omit for 0->1): <exact command/request -> exact output/state>
After (Proposed):                 <exact command/request -> exact output/state>
```

### 3. Frozen Legacy Boundaries, Impact Rules & Deferred Work
- **Must stay unchanged:** <existing commands, endpoints, response shapes, persisted layouts, or legacy quirks deliberately untouched>
- **Defaults / consent / ownership / migration (include one-line answers whenever this change touches any of them, even in a focused brief):** <override precedence, authorizing action without redundant prompts, state owner, and whether existing users keep working unchanged or need migration>
- **Deferred (with reopening evidence):** <adjacent feature or speculative safeguard parked for later -> what observed evidence or real caller need would reopen it>

### 4. Realistic Failures & Recovery
Cover only failures users actually hit in normal supported environments:

| Failure situation | Visible outcome (error / status / exit code) | Existing data & working state | Single actionable next step |
| --- | --- | --- | --- |
| `<realistic failure 1>` | `<observable error>` | `<authoritative data & prior setup intact>` | `<one concrete command or action>` |
| `<optional auxiliary failure>` | `<isolated warning or skip>` | `<primary workflow still succeeds>` | `<none needed or one optional step>` |

### 5. Realest Reachable Verification
- **Run end to end on:** <real compiled binary / real HTTP or CLI entry point with minimal external boundary double>
- **Unverified boundary (if any):** <platform or external dependency deferred to CI or staging>

---

## Optional Expansions (only when multiple distinct situations or formal contract clauses are needed)

### Distinct Supported Situations
- **<Situation A>:** <starting state -> caller action -> observable result -> usable end state>
- **<Situation B>:** <starting state -> caller action -> observable result -> usable end state>

### Decidable Scenarios (for formal or multi-case contracts; concrete Before -> After examples suffice for focused briefs)
- **Requirement:** The system SHALL <externally observable obligation> and SHALL NOT <forbidden observable outcome>.
  - **WHEN** <observable trigger or state> -> **THEN** <observable output, status/exit code, or preserved state>
