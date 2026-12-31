# 07 - Compliance and Validation Boundary — Rules

The business rules and constraints that govern this model and every model below it. Sources are for tracing only: each statement is meant to be enough on its own.

**Generated**: 2026-12-30T00:00:00Z

## BR-045 Blocked when the hierarchy is invalid *(business rule, must)*
Groups B and C are BLOCKED when the hierarchy is INVALID.

**Applies to**: Compliance Check (participant) · Compliance Report (entity)  
**Source**: `.github/skills/edps-compliance/SKILL.md`, Pre-condition and status values: "edps-hierarchy-validation has not been run or did not achieve VALID/MOSTLY_VALID on the same target scope"

## BR-046 Auto-fix never repairs structure *(business rule, must)*
Auto-fix repairs only metadata and navigation links, never structural errors.

**Applies to**: Hierarchy Validation Check (participant) · Hierarchy Validation Report (entity)  
**Source**: `.github/skills/edps-hierarchy-validation/SKILL.md`, Step 6: "Fixes for structural ERROR-severity rules (HV-*, HN-1/2/3/5) are **not** auto-applied — they require human review."

## BR-047 Failures name their rule and fix *(entity constraint, must)*
Every failure in a check report names its rule and the skill that fixes it.

**Applies to**: Hierarchy Validation Report, Compliance Report (entities)  
**Sources**:
- `.github/skills/edps-compliance/SKILL.md`, Report, remediation guidance
- `.github/skills/edps-hierarchy-validation/SKILL.md`, Step 6: "Report them with explicit remediation instructions instead."

## BR-048 Boundary rules are not re-implemented *(business rule, must)*
The compliance check uses the boundary validation of the Process Modeling and Hierarchy model (01/05/01) and does not re-implement the boundary rules.

**Applies to**: Compliance Check (participant)  
**Source**: `.github/skills/edps-diagram-generatecollaboration/SKILL.md`, Overview: "Other skills (`edps-compliance`, `edps-hierarchy-management`, `edps-migration-tools`) apply these rules by reference; they do not restate them."

## Changelog

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-30 | Migrated from the domain model's Business Rules section (BR-047 and BR-048 restated to stand on their own): add BR-045, add BR-046, add BR-047, add BR-048 |
| 1.1 | 2026-12-30 | Owner review: revise BR-048 |
