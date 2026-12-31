# 04 - Planning Boundary — Rules

The business rules and constraints that govern this model and every model below it. Sources are for tracing only: each statement is meant to be enough on its own.

**Generated**: 2026-12-30T00:00:00Z

## BR-017 Every requirement covered by a task *(entity constraint, must)*
Every in-scope requirement is covered by at least one task.

**Applies to**: Task Derivation (participant) · Task Breakdown (entity)  
**Source**: `.github/skills/edps-plan-derivetasks/SKILL.md`, Workflow, coverage: "Every in-scope requirement is covered by at least one task's `source_requirements`"

## BR-018 Acceptance criteria are testable *(entity constraint, must)*
Every acceptance criterion is testable.

**Applies to**: Task Derivation (participant) · Task Breakdown (entity)  
**Source**: `.github/skills/edps-plan-derivetasks/SKILL.md`, Quality checks: "Every acceptance criterion is testable."

## BR-019 Estimates without history are labelled *(entity constraint, must)*
Estimates made without historical data are labelled as such and given a wider interval.

**Applies to**: Effort Estimation (participant) · Effort Estimate (entity)  
**Source**: Unknown: Searched edps-plan-estimateeffort/SKILL.md, which names historical data as an optional input but does not state this rule, and PRJ-10's target structure; first written in 01/04's domain model by PRJ-10. Kept as the planning practice it records (owner decision 4).

## BR-020 Dates follow from a start date *(entity constraint, must)*
Every date follows from a stated start date, or the calendar is marked uncommitted.

**Applies to**: Schedule Building (participant) · Project Schedule (entity)  
**Source**: `.github/skills/edps-plan-buildschedule/SKILL.md`, Inputs: "mark the calendar as uncommitted. Do not invent dates."

## Changelog

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-30 | Migrated from the domain model's Business Rules section (BR-019 kept with no source found): add BR-017, add BR-018, add BR-019, add BR-020 |
