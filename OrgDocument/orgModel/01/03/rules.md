# 03 - Domain Analysis Boundary — Rules

The business rules and constraints that govern this model and every model below it. Sources are for tracing only: each statement is meant to be enough on its own.

**Generated**: 2026-12-30T00:00:00Z

## BR-015 Concepts cite their requirements *(entity constraint, must)*
Every concept, entity and relationship cites the requirements it came from.

**Applies to**: Concept Extraction (participant) · Domain Concepts (entity)  
**Source**: `.github/skills/edps-domain-extractconcepts/SKILL.md`, Description: "grouped by domain area and traced to requirement IDs"

## BR-016 Use the organization's term *(business rule, must)*
A concept that matches an existing one uses the organization's term.

**Applies to**: Entity Alignment (participant) · Domain Alignment (entity)  
**Source**: `.github/skills/edps-domain-alignentities/SKILL.md`, Description: "map each entity, operation, term, and relationship to an existing one where it matches"

## Changelog

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-30 | Migrated from the domain model's Business Rules section (the statement that this stage never edits the org model is left out: BR-005 in 01 governs it): add BR-015, add BR-016 |
