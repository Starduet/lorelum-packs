---
anti_patterns:
  - description: The author sees that a Pack has a valid pack.yaml and treats the project directory as a publishing target, adding a Registry release or installing it into a user Store even though the guidance is only meant to travel with one repository.
    id: pack-creator.discovery.local-pack-published-too-early
    name: Repository-local Pack treated as a Registry release
    severity: warn
applies_when: a team wants Practices to affect one source tree, and the author must decide whether they belong in that directory's .lorelum layer or in a versioned Registry release
id: pack-creator.discovery.choose-project-local-or-registry-release
severity: warn
stage: discovery
tech_stack:
  - lorelum-pack-authoring
title: Choose a Project Layer or a Registry Release
---

## Guidance

**Decision:** Keep guidance owned by one source tree in a project-local
`.lorelum/packs/<pack-name>/` layer; reserve versioned Registry releases for reviewed, immutable
Packs installed into unrelated repositories. Project layers stay immediately queryable with the code
without polluting a user's Store or committing index state, while Registry releases solve
reproducible cross-repo distribution.

- **Use a project-local Pack for single-tree authority:** Place guidance whose terms, files, or
  review ownership evolve with one source tree under `.lorelum/packs/<pack-name>/` where it should
  start applying. Treat it as source content—do not run `lore pack install`, publish a Registry
  entry, or commit index/cache artifacts to make it queryable.
- **Use a Registry release for independent distribution:** When unrelated repositories must install
  the same reviewed artifact, prepare a version, immutable ref, Registry entry, and
  supported-install evidence. Promote a local Pack by copying reviewed canonical files into a fresh
  release candidate rather than treating a mutable working tree as a Registry artifact.
- **Document audience and ownership:** State in the README or contribution guide who uses the Pack
  and how it is maintained. For starter layout and commands, see
  [the project-local Pack guide](resource:references/project-local-packs.md).

## Exceptions and boundaries

**Limits:** A repository may hold a public Pack release candidate, yet its local behavior and
Registry publication remain separate facts. Local Packs work in ordinary directories without Git. Do
not use a local layer to silently override an organization-wide Registry release meant to stay
authoritative. Stop once readers can tell whether editing repository files changes the active rules
and whether Registry publication is intentionally out of scope.
