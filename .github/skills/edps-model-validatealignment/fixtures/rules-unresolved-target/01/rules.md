# 01 - Service Status API — Rules

The business rules and constraints that govern this model and every model below it. Sources are for tracing only: each statement is meant to be enough on its own.

**Generated**: 2026-12-30T00:00:00Z

## BR-001 Requests only for known customers *(entity constraint, must)*
A service request is recorded only for a customer the service already knows.

**Applies to**: Service Request, Customer, Invoice (entities) · UC-001 (use case) · OP-001 (operation)  
**Source**: PRJ-80 R-801, `OrgDocument/projects/80 - Service Status/artifacts/Analysis/requirements.md`

## BR-002 A request describes the problem *(entity constraint, must)*
A service request is not recorded without a description of the problem.

**Applies to**: Service Request (entity) · OP-001 (operation)  
**Source**: PRJ-80 R-801, `OrgDocument/projects/80 - Service Status/artifacts/Analysis/requirements.md`

## Changelog

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-30 | Rules from PRJ-80: add BR-001, add BR-002 |
