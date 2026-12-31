# 02 - UI Prototype Skill Development Process — Rules

The business rules and constraints that govern this model and every model below it. Sources are for tracing only: each statement is meant to be enough on its own.

**Generated**: 2026-12-30T00:00:00Z

## BR-053 One base UI model *(entity constraint, must)*
Every project has exactly one base UI model; derived models are filtered or adapted views of it, never written on their own.

**Applies to**: UIModel (entity)  
**Sources**:
- PRJ-06 R-630, `OrgDocument/projects/06 - Building UI Prototype skills/artifacts/Analysis/requirements.md`: "Every project must have exactly one **base UI Model**"
- PRJ-06 R-631, `OrgDocument/projects/06 - Building UI Prototype skills/artifacts/Analysis/requirements.md`: "each one a filtered/adapted view of the base UI Model (R-630) rather than an independently authored model"
- `.github/skills/edps-ui-generatemodel/SKILL.md`, Rules: "Keep exactly one `base` UIModel per boundary."

## BR-054 Strict conformance once a design is imported *(entity constraint, must)*
A component inventory evolves freely until a design specification is imported; from then on it must reuse exactly what the specification shows.

**Applies to**: ComponentInventory, DesignSpecification (entities)  
**Sources**:
- PRJ-06 R-604, `OrgDocument/projects/06 - Building UI Prototype skills/artifacts/Analysis/requirements.md`: "When an import **is** present, component conventions instead follow R-616's strict-conformance rule"
- PRJ-06 D-8, `OrgDocument/projects/06 - Building UI Prototype skills/artifacts/Analysis/requirements.md`

## Changelog

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-30 | Migrated from the domain model's Business Rules section (BR-053 and BR-054 restated in plain words; four statements left out: two repeat rules of 01/05/03 and two were design decisions): add BR-053, add BR-054 |
