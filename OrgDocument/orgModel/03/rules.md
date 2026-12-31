# 03 - Org Model Maintenance and Viewing — Rules

The business rules and constraints that govern this model and every model below it. Sources are for tracing only: each statement is meant to be enough on its own.

**Generated**: 2026-12-30T00:00:00Z

## BR-055 Only accepted changes applied *(business rule, must)*
Only accepted changes are applied to the org model.

**Applies to**: Org Model Update (participant) · Org Model (entity)  
**Source**: `.github/skills/edps-orgmodel-update/SKILL.md`, Intent: "apply a plan only once it is accepted (in `traditional` collaboration mode by the process owner; in `solo` mode by the developer, stated explicitly)"

## BR-056 Metadata refreshed after every change *(business rule, must)*
The metadata is refreshed after every change to the model documents, and before the map is built.

**Applies to**: Metadata Refresh, Map Build (participants) · Hierarchy Metadata (entity)  
**Sources**:
- `.github/skills/edps-orgmodel-update/SKILL.md`, EDPS-Hierarchy Guard, step 5: "**Refresh the hierarchy metadata**"
- `.github/skills/edps-org-model-map/SKILL.md`, Inputs: "Refresh them first when the orgModel has changed"

## BR-057 Rename by rebuilding the metadata *(entity constraint, must)*
A model's name comes from its main.md heading; to rename it, remove and rebuild its metadata file.

**Applies to**: Hierarchy Metadata (entity)  
**Sources**:
- `OrgDocument/projects/10 - Building Skills Iteration 7/artifacts/Analysis/target-structure.md`, Renaming Models 01 and 03: "`build_metadata.py` keeps a process's name and id from its existing `hierarchy-metadata.json` and does not re-read the `main.md` heading."
- `.github/skills/edps-hierarchy-management/SKILL.md`, Folder naming: "A model's name lives in the first heading of its `main.md` (`# [NN] - [Name]`)"

## BR-058 The map is rebuilt, not edited *(entity constraint, must)*
The map is rebuilt, never edited by hand.

**Applies to**: Map Build (participant) · Org Model Map Page (entity)  
**Source**: `.github/skills/edps-org-model-map/SKILL.md`, Build the page: "After any orgModel edit, this is the whole update step:"

## Changelog

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-30 | Migrated from the domain model's Business Rules section (BR-055 restated to stand on its own): add BR-055, add BR-056, add BR-057, add BR-058 |
