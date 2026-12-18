# Behavioral Specification Template

Copy the relevant section below into your repository before editing. Derive every requirement from a concrete user expectation, realistic failure, or mandatory safety boundary—cut speculative clauses that serve no real product path, and keep internal classes, libraries, and implementation steps in optional technical design notes. To browse the spec-authoring and closure Practices behind these formats, run `lore pack list product-first-spec` or query the specific decision with `lore query`.

---

## Format A: Living Capability Spec (long-lived current truth)

Store in your repository's living specs directory (for example `specs/<capability>/spec.md` or `specs/<capability>.md`). Keep ONLY currently valid obligations under `## Requirements`—never leave `ADDED`, `MODIFIED`, or `REMOVED` history headers in a living spec.

```markdown
# <Capability Name> Specification

## Purpose

Explain in concrete terms what user or caller problem this capability solves and what external boundary it defends (at least one substantive paragraph, not a bare module label).

## Requirements

### Requirement: <Observable Capability Behavior>

The system SHALL <externally observable behavior under named conditions>. It SHALL NOT <forbidden externally observable outcome, data loss, or silent contract drift>.

#### Scenario: <Normal supported path>
- **WHEN** <observable user action, input, or external state>
- **THEN** <observable output, state transition, status code, or exit code>

#### Scenario: <Realistic failure path>
- **WHEN** <realistic failure condition in a normal supported environment>
- **THEN** <observable error outcome, preserved authoritative user data, and actionable recovery signal>
```

---

## Format B: Change-Scoped Spec Delta (temporary, while a change is active)

Attach inside your active change workspace (either alongside `product.md` or as a separate delta file) to review exact contract changes before merging them cleanly into Format A and retiring the temporary change plan.

```markdown
## Purpose *(include only when introducing a brand-new capability)*

Concrete explanation of the user or caller problem solved and external boundary defended.

## ADDED Requirements

### Requirement: <New Observable Behavior>

The system SHALL <externally observable behavior>.

#### Scenario: <Primary case>
- **WHEN** <observable trigger>
- **THEN** <observable result>

## MODIFIED Requirements

### Requirement: <Existing Requirement Name>

*(Restate the complete post-change normative requirement and all surviving plus updated scenarios so reviewers can verify the resulting contract without reconstructing diffs by hand.)*

#### Scenario: <Updated or surviving scenario>
- **WHEN** <observable trigger>
- **THEN** <observable result>

## REMOVED Requirements

### Requirement: <Retired Requirement Name>

**Reason:** <why this behavior is retired>
**Migration / Impact:** <what existing users, callers, or stored data do instead>
```
