---
anti_patterns:
  - description: The author copies the structure and level of detail of an existing Pack into a new domain without checking what its users actually need, leaving out task-specific knowledge while packaging generic instructions the model already knows.
    id: pack-creator.design.copy-pack-shape-without-task-evidence
    name: Existing Pack shape substituted for task evidence
    severity: warn
applies_when: defining or substantially revising a Pack and deciding what knowledge to include, how to organize it, and how to assess whether it helps its intended tasks
id: pack-creator.design.derive-pack-content-from-task-needs
severity: warn
stage: design
tech_stack:
  - lorelum-pack-authoring
title: Derive Pack Content from Task Needs
---

## Guidance

**Decision:** Derive a Pack's content, detail, and organization from representative user tasks and
missing decision-critical knowledge—never copy another Pack's layout or pick a preset Pack type. A
Pack adds value only when it supplies knowledge a capable model cannot reliably infer at the
decision moment.

- **Separate judgment from mechanical checks:** Put repeatable mechanical invariants (schema
  validity, broken links, path/secret hygiene, structural counts, format parity) into deterministic
  validators or CI gates; reserve Practices for judgment calls that actually change engineering
  decisions.
- **Focus on real task gaps:** Start from representative requests and authoritative sources; surface
  missing evidence rather than inventing facts or parameters. Use only the design dimensions that
  distinguish this task:
  - _Knowledge & provenance:_ distinguish stable principles, local constraints, procedures, and
    version-tied facts; keep changeable details traceable.
  - _Moment of use & coupling:_ keep decision-critical facts directly accessible on retrieval; split
    independently triggered choices and keep inseparable reasoning together, using linked resources
    only for supplemental detail.
  - _Error cost:_ match explanation, checks, boundaries, and examples to consequence rather than
    forcing uniform depth across every Practice.
- **Evaluate across separate claims:** Test with representative, neighboring, and out-of-scope
  tasks—keeping format validation, retrieval accuracy, and downstream behavioral impact distinct,
  and stating what remains untested. For contrasting examples, see
  [task-shaped Pack design examples](resource:references/task-shaped-pack-design.md).

## Exceptions and boundaries

**Limits:** An existing Pack may suggest useful questions or a reusable layout when task evidence
supports it, and simple decisions may need only concise guidance. Do not add runtime Pack-type
fields, enforce a fixed body template, or turn these considerations into a mandatory questionnaire.
Stop when every Practice carries task-grounded judgment that deterministic checks cannot replace.
