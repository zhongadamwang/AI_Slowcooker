# 05 - Design and Visualization Boundary — Rules

The business rules and constraints that govern this model and every model below it. Sources are for tracing only: each statement is meant to be enough on its own.

**Generated**: 2026-12-30T00:00:00Z

## BR-021 Process models first *(business rule, must)*
Process models come before boundary models, and boundary models before prototypes.

**Applies to**: Process Modeling and Hierarchy, Use-Case and UI Models, UI Prototyping (participants)  
**Sources**:
- `.github/skills/edps-workflow-orchestrator/SKILL.md`, Skill Catalogue, S32: "S09, S10 *(boundary_type declared)*"
- `.github/skills/edps-workflow-orchestrator/SKILL.md`, Skill Catalogue, S33: "S40 *(UI Model)*, S01"

## BR-022 Only aligned software boundaries are prototyped *(business rule, must)*
Only a software boundary with an aligned UI model is prototyped.

**Applies to**: UI Prototyping (participant) · UI Model (entity)  
**Sources**:
- `.github/skills/edps-workflow-orchestrator/SKILL.md`, Skill Catalogue, S33: "S40 *(UI Model)*, S01"
- `.github/skills/edps-model-validatealignment/references/cross-model-alignment-contract.md`, Section 2.2, UI Applicability Rule

## BR-023 Map rebuilt after models change *(business rule, must)*
The org model map is rebuilt after models change.

**Applies to**: Process Modeling and Hierarchy (participant) · Org Model (entity)  
**Source**: `.github/skills/edps-orgmodel-update/SKILL.md`, EDPS-Hierarchy Guard, step 5: "**Rebuild the model navigation pages** in the same step"

## Changelog

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-30 | Migrated from the domain model's Business Rules section: add BR-021, add BR-022, add BR-023 |
