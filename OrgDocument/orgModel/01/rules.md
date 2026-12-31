# 01 - EDPS Skill Development Process — Rules

The business rules and constraints that govern this model and every model below it. Sources are for tracing only: each statement is meant to be enough on its own.

**Generated**: 2026-12-30T00:00:00Z

## BR-001 A project record before analysis *(business rule, must)*
Every iteration project has a project record before any analysis starts.

**Applies to**: Project Initialization and Tracking, Requirements Processing (participants) · Project Record (entity)  
**Source**: `OrgDocument/projects/10 - Building Skills Iteration 7/artifacts/Analysis/target-structure.md`, Section 3, Process, step 1: "Owner requests an improvement; the Developer starts an iteration project (C1)"

## BR-002 Owner approves the plan and signs off *(business rule, must)*
The Project Owner approves the plan before tasks start, and signs off before release; in solo mode the Developer may record this approval for themself.

**Applies to**: Planning, Project Initialization and Tracking (participants) · Task Breakdown (entity)  
**Sources**:
- `OrgDocument/projects/10 - Building Skills Iteration 7/artifacts/Analysis/target-structure.md`, Section 3, Process, step 4: "Plan: tasks, estimates and schedule (C4); the owner approves the plan"
- `OrgDocument/projects/10 - Building Skills Iteration 7/artifacts/Analysis/target-structure.md`, Section 3, Process, step 7: "The owner reviews and signs off; the release is recorded (C1)"
- `.github/skills/edps-project-document-management/SKILL.md`, Workflow, collaboration mode: "`solo` allows documented assumptions and self-attestation"

## BR-003 Released only when its checks pass *(business rule, must)*
An AI agent skill is released only when its gate passes and the suite's checks pass.

**Applies to**: Compliance and Validation (participant) · AI Agent Skill (entity)  
**Sources**:
- `.github/skills/edps-workflow-orchestrator/SKILL.md`, What it does, item 4: "Run each skill's **completion gate** with `scripts/run_gate.py` before marking it complete"
- `.github/skills/edps-integration-testing/SKILL.md`, Running the suite

## BR-004 Work belongs to its iteration's project record *(entity constraint, must)*
Every requirement set, task breakdown and check belongs to the project record of the iteration that made it.

**Applies to**: Project Record, Requirements Set, Task Breakdown (entities)  
**Source**: `OrgDocument/projects/10 - Building Skills Iteration 7/artifacts/Analysis/target-structure.md`, Section 3, Model 01: process and top-level classes

## BR-005 Org model changed only by model integration *(business rule, must)*
Changes to the org model are made only through the Process, Change and Model Integration stage.

**Applies to**: Process, Change and Model Integration (participant) · Org Model (entity)  
**Source**: `.github/skills/edps-orgmodel-update/SKILL.md`, Intent: "This is the only skill that writes organizational model documents from project analysis."

## Changelog

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-30 | Migrated from the domain model's Business Rules section (BR-004 restated: the old wording was vague): add BR-001, add BR-002, add BR-003, add BR-004, add BR-005 |
