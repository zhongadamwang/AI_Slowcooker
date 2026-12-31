# 02 - Requirements Processing Boundary — Rules

The business rules and constraints that govern this model and every model below it. Sources are for tracing only: each statement is meant to be enough on its own.

**Generated**: 2026-12-30T00:00:00Z

## BR-011 Requirement IDs are permanent *(entity constraint, must)*
Requirement IDs are permanent: a re-ingest keeps them, and a removed ID is never reused.

**Applies to**: Requirements Ingest (participant) · Requirement (entity)  
**Source**: `.github/skills/edps-requirements-ingest/SKILL.md`, Re-ingesting: "Never reuse the number of a removed requirement."

## BR-012 Nothing invented *(business rule, must)*
No requirement, target or KPI is invented; what the sources leave open becomes an open question.

**Applies to**: Requirements Ingest, Goals Extraction (participants)  
**Source**: `.github/skills/edps-goals-extract/SKILL.md`, Rules: "Do not invent targets."

## BR-013 Goals cite requirements *(business rule, must)*
Every goal, criterion and KPI cites at least one requirement.

**Applies to**: Goals Extraction (participant)  
**Source**: `.github/skills/edps-goals-extract/SKILL.md`, Output format: source_refs on every criterion, KPI and constraint

## BR-014 Sanitize mixed sources first *(business rule, should)*
A source that mixes business needs with implementation detail should be sanitized before ingestion.

**Applies to**: Requirements Sanitize, Requirements Ingest (participants) · Source Material, Sanitized Requirements (entities)  
**Sources**:
- `.github/skills/edps-workflow-orchestrator/SKILL.md`, Skill Catalogue, S00 and S01: "optional pre-step before S01"
- `.github/skills/edps-workflow-orchestrator/SKILL.md`, Skill Catalogue, S01: "use S00 output when source is mixed-perspective"

## Changelog

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-30 | Migrated from the domain model's Business Rules section (BR-014 made should: sanitizing is an optional step): add BR-011, add BR-012, add BR-013, add BR-014 |
