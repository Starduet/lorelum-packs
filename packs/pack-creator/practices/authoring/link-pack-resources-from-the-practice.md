---
anti_patterns:
  - description: Keeping detailed evidence, a template, or a helper script beside a Practice without telling a retrieved reader when it matters leaves the material undiscoverable; moving the decision-critical condition into that file makes the Practice incomplete when retrieved alone.
    id: pack-creator.authoring.unrouted-or-decision-hiding-resource
    name: Resource is either unrouted or hides the decision
    severity: warn
applies_when: an author has detailed reference material, a reusable asset, or a helper script to include with a Pack and must decide how a separately retrieved Practice should point to it without depending on directory browsing or hiding its immediate judgment
id: pack-creator.authoring.link-pack-resources-from-the-practice
severity: warn
stage: authoring
tech_stack:
  - lorelum-pack-authoring
title: Route Supplementary Material from the Practice
---

## Guidance

**Decision:** Keep every fact needed for the immediate decision inside the Practice, and link
supplementary same-Pack files in `references/`, `assets/`, or `scripts/` using a Pack-root-relative
`resource:` Markdown link that states when to use them. Because selective retrieval returns a single
Practice without a directory listing, explicit conditional routing makes extra material discoverable
without making the Practice incomplete on its own.

- **Keep immediate judgment in the Practice:** Never offload a decision-critical condition,
  threshold, or exception into a linked file; include reasons, boundaries, or stop points in the
  Practice whenever that decision needs them.
- **Route with exact `resource:` syntax and a usage trigger:** Use Pack-root-relative targets—e.g.
  `[matrix](resource:references/api-matrix.md)`—rather than sibling-relative paths, and state the
  condition for opening, copying, or running the file (such as reading a matrix after finding a
  public API change, copying a template after the review decision, or running a diagnostic with
  named inputs and expected output when authorized).
- **Consult the full resource contract when needed:** See the
  [resource authoring guide](resource:references/pack-resources.md) for resource layout rules and
  review prompts.

## Exceptions and boundaries

**Limits:** Not every Pack file needs a direct link—scripts may use unlinked helper files and
bundled asset sets can be copied together; never invent links just to mention every file. Use normal
web or Markdown relative links for external sources or general docs, and reserve `resource:` for
same-Pack files. A `resource:` link is neither a file-access allowlist nor execution authorization.
Stop when a cold reader can make the immediate decision from the Practice alone, tell whether the
linked resource applies, and resolve it from the Pack root without guessing directories.
