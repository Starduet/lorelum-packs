# Product Experience Plan Template

Copy this starter into your active change workspace (for example `changes/<change>/product.md`, a single change Markdown file, or a PR planning section) before editing. Scale the sections to the change: use the **Full Plan** for new user-visible capabilities, or the **Compact Variant** at the bottom for contract-preserving internal refactors. No separate `proposal.md` is required—goal, scope, and non-goals live here. To browse the product-planning and closure Practices behind these sections, run `lore pack list product-first-spec` or query the specific decision with `lore query`.

---

## Full Plan (for user-visible or contract-changing work)

### 1. User goal and scope

State in 2–4 sentences who uses this, what problem it solves, and what stays out of scope.

### 2. End-to-end happy path

Walk the normal user, caller, or Agent journey from starting state to usable outcome:

1. **Starting environment:** <installed state, account/workspace state, config, or prerequisites>
2. **User, caller, or Agent action:** `<exact command, API request, or UI action>`
3. **What they observe:** <visible response, feedback, or observable side effect>
4. **Decision required (or why none is needed):** <explicit choice or automatic behavior>
5. **Usable end state:** <what works now and how the caller continues>

### 3. Concrete output examples

Show verbatim snippets rather than abstract summaries. Separate human-facing copy, Agent-visible output, and machine-readable payloads when they differ.

```text
<exact representative text or UI message>
```

```json
{
  "status": "<value>",
  "nextAction": "<value>"
}
```

### 4. Distinct supported user situations

Cover only situations that materially change what the user sees or decides (for example: first run vs repeat run, empty state vs match, different install or auth sources, or distinct supported platforms):

- **<Situation A>:** <starting condition -> visible behavior -> outcome>
- **<Situation B>:** <starting condition -> visible behavior -> outcome>

### 5. Realistic failures and recovery

List only failures users realistically encounter in normal supported environments. Exclude artificial test-sandbox restrictions or low-probability hypothetical faults.

| Failure situation | Visible outcome (message / status / exit code) | Existing data & working state | Single actionable next step |
| ----------------- | ---------------------------------------------- | ----------------------------- | --------------------------- |
| `<realistic failure 1>` | `<observable error>` | `<authoritative data & prior setup intact>` | `<one concrete command or action>` |
| `<realistic failure 2>` | `<observable error>` | `<authoritative data & prior setup intact>` | `<one concrete command or action>` |

### 6. Defaults, explicit consent, state ownership, and migration impact

- **Defaults and precedence:** <plain-language default behavior and what overrides what>
- **Explicit user consent:** <which user action or flag counts as consent; where no extra confirmation prompt is added>
- **State ownership:** <which layer owns each persisted artifact: user config, project workspace, local data directory, external package manager, or remote service>
- **Existing-user impact (if changing defaults or stored state):** <whether existing data/configs continue working unchanged or require an explicit migration step>

### 7. What stays unchanged and explicit non-goals

- **Unchanged contracts and behavior:** <existing commands, APIs, JSON response shapes, exit codes, UI flows, or saved data preserved as-is>
- **Deliberately out of scope:** <tempting adjacent capability or future enhancement explicitly deferred>

### 8. Real-path acceptance

Name the real supported installation or runtime environment where happy and key failure paths will run end to end before closing this change:

- [ ] Happy path verified on `<real supported build / install / staging environment>`
- [ ] Key realistic failure and recovery paths verified with authoritative user data intact
- [ ] Living capability specs updated, temporary change plan retired/isolated, and published user docs synced after implementation lands

---

## Compact Variant (for contract-preserving internal refactors)

Use this lean layout when an internal change alters lifecycle, performance, or cross-module boundaries without adding new user-facing controls:

### User impact
<How normal usage behaves, including any observable timing or loading-state change>

### Supported situations
- <Key existing workflow 1 that continues working unchanged>
- <Key existing workflow 2 that continues working unchanged>

### Failures and recovery
<How realistic errors still surface through existing error paths without extra retries or silent data loss>

### Unchanged contracts and non-goals
<Existing commands, APIs, schemas, persisted data formats preserved as-is; what this refactor deliberately does not change>
