# 08 - Orchestration and Meta Boundary — Rules

The business rules and constraints that govern this model and every model below it. Sources are for tracing only: each statement is meant to be enough on its own.

**Generated**: 2026-12-30T00:00:00Z

## BR-049 Complete only when the gate passes *(business rule, must)*
A skill is marked complete only when its completion gate passes; the skills that need it wait.

**Applies to**: Workflow Orchestration (participant) · Project State (entity)  
**Sources**:
- `.github/skills/edps-workflow-orchestrator/SKILL.md`, What it does, item 4: "Run each skill's **completion gate** with `scripts/run_gate.py` before marking it complete"
- `.github/skills/edps-workflow-orchestrator/SKILL.md`, DAG Prerequisite Engine, states: "One or more prerequisites are not yet `completed`"

## BR-050 Every skill has a gate and a catalogue row *(entity constraint, must)*
Every skill has a completion gate and is listed in the catalogue.

**Applies to**: Skill Creation (participant) · AI Agent Skill, Skill Registry (entities)  
**Source**: `.github/skills/edps-workflow-orchestrator/SKILL.md`, Skill Catalogue: "This catalogue is the source of truth for skill IDs (each skill's `gate.json` `skill_id` must match it)"

## BR-051 Completed skills not re-run *(business rule, must)*
A resumed workflow never re-runs a completed skill.

**Applies to**: Workflow Orchestration (participant) · Project State (entity)  
**Source**: `.github/skills/edps-workflow-orchestrator/SKILL.md`, DAG Prerequisite Engine, resolution algorithm: "if skill.state in [completed, skipped]:"

## BR-052 Recommendations say why *(business rule, must)*
Recommendations say why, citing what the project already has.

**Applies to**: Skill Navigation (participant)  
**Source**: `.github/skills/edps-skill-navigator/SKILL.md`, Workflow: "the target skill and why it fits"

## Changelog

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-30 | Migrated from the domain model's Business Rules section (BR-049 restated to match the orchestrator): add BR-049, add BR-050, add BR-051, add BR-052 |
