---
anti_patterns:
  - description: The author installs a still-changing repository Pack into a global Store, hand-creates a cache under .lorelum, or writes only a README and expects Lorelum to discover it without a Pack root and canonical Practice files.
    id: pack-creator.authoring.local-pack-without-source-contract
    name: Local Pack bypasses the source contract
    severity: warn
applies_when: an author has decided that guidance belongs to one repository and must create a queryable .lorelum Pack without requiring a global installation or committing derived index state
id: pack-creator.authoring.create-a-project-local-pack
severity: warn
stage: authoring
tech_stack:
  - lorelum-pack-authoring
title: Create a Project-Local Pack
---

## Guidance

**Decision:** Initialize a repository-owned Pack with `lore init` and canonical source files under
`.lorelum/packs/<pack-name>/`, keeping all derived index and cache state out of the repository.
Storing canonical source in the working tree lets branches, worktrees, and ordinary code reviews
manage the Pack without global Store installs or generated-file churn.

- **Create the layer and Pack root:** In the directory where the local layer should start, run
  `lore init` once (creates `.lorelum/config.yaml` if absent without overwriting an existing file),
  then add `.lorelum/packs/<pack-name>/pack.yaml` and canonical `practices/` Markdown files with
  required frontmatter. Git is not required.
- **Keep config minimal and repo cache-free:** Omit config fields to keep default inheritance; set
  `base: none` only when the directory must exclude the selected user Store. Never commit or place
  index, vector, model, or Backend artifacts under `.lorelum/`—Lorelum stores derived query state in
  the user cache and rebuilds it from source.
- **Verify locally without a model:** Run `lore format .lorelum/packs/<pack-name>` and
  `lore validate .lorelum/packs/<pack-name>`, inspect `lore context status` from the target
  directory, and confirm visibility via a `--mode keyword` query plus `lore get <practice-id>`. For
  a copyable starter tree and commands, see
  [the project-local Pack guide](resource:references/project-local-packs.md).

## Exceptions and boundaries

**Limits:** `lore init` creates only `.lorelum/config.yaml`, not a Pack skeleton or embedding model
setup. Use `--project-root` for targeted checks on another directory, while keeping normal work in
the edited directory. This Practice creates one local Pack root; parent/child overlay precedence and
Registry publication are separate decisions. Stop when the Pack validates, the target directory
discovers it, and only canonical source/config files exist under `.lorelum/`.
