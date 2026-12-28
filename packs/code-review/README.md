# Code Review

`code-review@0.2.3` (unreleased candidate; latest Registry release `0.2.2`) contains twelve Practices covering the review entry point, backend/UI and large/mixed PR navigation, auth and tenant boundaries, contract compatibility and migrations (including additive-looking wire/enum/serialization breaks and strict external-consumer decoders), resource bounds/external calls/cache boundaries, control-flow and boundary-value regressions, maintainability and scope proportionality, task completion boundaries, changed tests, and logging. Findings require reachable scenarios, relevant contracts, and concrete consequences.

## Review entry point

The installed Catalog points to `lore get code-review.navigation.start-review` (in its own command, not combined with file dumps or diffs) whenever the task is to assess existing code changes: a first review, a focused review, or a re-review. Read it before searching for guidance on specific issues. It sets the read-only evidence bar, calibrates blocking versus non-blocking severity (including non-crashing silent failures and pre-existing debt/optional-auth boundaries), describes plain-language collaborative reporting, triages scale and scope cohesion (routing large cross-module, compaction-risk, or mixed/noisy PRs to `code-review.navigation.large-or-mixed-pr` without adding overhead to ordinary focused PRs), guides selective fetching of only the 1–3 follow-up `code-review` Practices where real risk sits (bounded up to 5 follow-up Practices after `start-review`, including `large-or-mixed-pr`, on large PRs spanning distinct high-risk domains or mechanisms; one standalone `lore get <id>` per call—in parallel when supported, never chained with `;`, mixed with file dumps, or truncated), and cues targeted `lore query` calls into installed domain Packs. For PR wording alone, use writing guidance; when asked for both, use the review entry for the code assessment.

When delegating, pass the requested review scope and the entry ID or the applicable guidance. The [workflow](resource:references/review-workflow.md) covers scope, repository evidence, and reviewer dispatch.

For an explicit request to consult domain guidance, the [delivery helper](resource:scripts/guidance.py) presents concise candidates and returns only the full Markdown body selected by the reviewer. It saves the complete records separately. The host does not invoke it for ordinary or repository-evidence-only review.

## Use

To install `code-review@0.2.2` from the official Registry alongside optional companion Packs:

```sh
lore pack install code-review@0.2.2
lore pack install backend-engineering@0.2.0
lore pack install frontend-engineering@0.1.0
```

To upgrade an existing installation from `0.2.1`:

```sh
lore pack update code-review
```

All twelve Practices work with `code-review` alone. Add companion Packs to the same Store when their domain is relevant (for example, `backend-engineering`, `frontend-engineering`, `react-web-craft`, `modern-web-guidance`, `agentic-coding`, and `plain-language`).

Use navigation and focused review Practices to trace distinct changed behavior paths, then run `lore query` phrased around the observed mechanism and engineering decision (not "code review") when a non-trivial runtime, framework, or design mechanism needs deeper domain guidance. Fetch relevant hits one `lore get` per command and verify each against the repository's actual contracts. Adding a domain Practice does not require editing CR navigation.

[Sources](./SOURCES.md) records the references and synthesis boundaries used to write the Practices.

## Release history

- `0.2.3` (unreleased candidate): aligns `start-review`, `README.md`, and `references/review-workflow.md` with standalone `lore get <id>` commands, removing `;`-chained `lore get` instructions (issue #73).
- `0.2.2`: published Registry release (`code-review-v0.2.2`).
