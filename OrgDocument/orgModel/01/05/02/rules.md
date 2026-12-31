# 02 - Use-Case and UI Models Boundary — Rules

The business rules and constraints that govern this model and every model below it. Sources are for tracing only: each statement is meant to be enough on its own.

**Generated**: 2026-12-30T00:00:00Z

## BR-030 Boundary type declared first *(business rule, must)*
A boundary's type must be declared before any use-case or UI model is made.

**Applies to**: Use-Case Modeling, UI Modeling (participants) · Model Folder (entity)  
**Sources**:
- `.github/skills/edps-usecase-generatemodel/SKILL.md`, Step 0, Verify the boundary is ready: "If it reads `unknown` or is absent entirely, **stop** and surface the clarification question from the contract (Section 2.1) rather than guessing or defaulting."
- `.github/skills/edps-model-validatealignment/references/cross-model-alignment-contract.md`, Section 2.1, Explicit Declaration, Never Inferred

## BR-031 UI models only for software boundaries *(entity constraint, must)*
Only a software boundary gets a UI model.

**Applies to**: UI Modeling (participant) · UI Model (entity)  
**Source**: `.github/skills/edps-model-validatealignment/references/cross-model-alignment-contract.md`, Section 2.2, UI Applicability Rule

## BR-032 Use cases trace to requirements *(entity constraint, should)*
Every use case should trace to at least one requirement.

**Applies to**: Use-Case Modeling (participant) · Use-Case Model (entity)  
**Source**: `.github/skills/edps-usecase-generatemodel/SKILL.md`, Step 2: "A use case with no supporting `requirement_refs` is a signal to reconsider whether it's actually needed"

## BR-033 UI entries use the boundary's or shared classes *(entity constraint, must)*
A UI model entry refers only to entities of its own boundary's domain model or classes shared with the whole process.

**Applies to**: UI Modeling (participant) · UI Model (entity)  
**Sources**:
- `.github/skills/edps-model-validatealignment/references/cross-model-alignment-contract.md`, Section 1.1, Scoped Entity Reference
- `.github/skills/edps-model-validatealignment/references/cross-model-alignment-contract.md`, Section 6, Compatibility Notes for edps-ui-generatemodel

## BR-034 Rounds end with an alignment check *(business rule, must)*
Every modeling round ends with an alignment check.

**Applies to**: Alignment Validation (participant) · Alignment Report (entity)  
**Source**: `.github/skills/edps-model-validatealignment/references/cross-model-alignment-contract.md`, Section 4.4, Non-Bypassable Alignment Completion

## Changelog

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-30 | Migrated from the domain model's Business Rules section (BR-032 made should; BR-033 restated to allow classes shared with the process): add BR-030, add BR-031, add BR-032, add BR-033, add BR-034 |
