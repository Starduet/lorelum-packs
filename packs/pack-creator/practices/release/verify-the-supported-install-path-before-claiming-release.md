---
anti_patterns:
  - description: Treating a valid local directory, green schema check, or documented install command as proof of release skips the remote Registry and materialization path that users actually depend on.
    id: pack-creator.release.local-validation-as-release-proof
    name: Local validation reported as a published release
    severity: warn
applies_when: a versioned Pack is about to be described as published or installable, and the maintainer must verify the actual Registry, release ref, source materialization, decoding, and installation path users are expected to run
id: pack-creator.release.verify-the-supported-install-path-before-claiming-release
severity: warn
stage: release
tech_stack:
  - lorelum-pack-authoring
title: Verify the Supported Install Path before Claiming Release
---

## Guidance

**Decision:** Exercise the exact Registry-to-LocalStore install path into an isolated Store and read
back the installed Pack before calling any version published or installable. Registry resolution,
immutable refs, remote fetching, decoding, and Store materialization can each fail even when the
local Pack directory passes every validator.

- **Run the real user install path in isolation:** Resolve the exact version and immutable ref
  through the target Registry into a clean Store, confirm only supported Pack files materialize,
  pass decoding and validation, and read back the Pack identity plus expected Practice IDs. Record
  the resolved commit, version, command/API path, environment, and result.
- **Block release claims on any mismatch:** Refuse to declare the release installable if the ref is
  missing or movable, remote bytes differ from the reviewed commit, expected files are omitted,
  decoding fails, or installed identity is wrong.
- **Spot-check materialized resources:** When the Pack ships resources, retrieve one Practice
  linking a representative file, resolve it from the returned Pack root, and record target bytes or
  digest (proving artifact preservation only—not script execution or retrieval quality).

## Exceptions and boundaries

**Limits:** Verify private or offline Registries in their documented environment without exposing
credentials. Before a release ref exists, describe a candidate only as locally valid with that
limitation explicit. Passing installation proves installability only—never Practice clarity,
retrieval accuracy, coverage, or Agent behavioral improvement. Stop after one representative
supported install succeeds for the exact release plus any platform checks required by release
policy.
