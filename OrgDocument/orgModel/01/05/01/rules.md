# 01 - Process Modeling and Hierarchy Boundary — Rules

The business rules and constraints that govern this model and every model below it. Sources are for tracing only: each statement is meant to be enough on its own.

**Generated**: 2026-12-30T00:00:00Z

## BR-024 Only controls are decomposed *(business rule, must)*
Only a control participant may be decomposed (VR-3).

**Applies to**: Hierarchy Management (participant) · Collaboration Diagram (entity)  
**Source**: `.github/skills/edps-diagram-generatecollaboration/SKILL.md`, Hierarchical collaboration diagrams: "only control-type participants may become sub-processes"

## BR-025 One actor sends into a boundary *(entity constraint, must)*
Exactly one external actor sends into a boundary (VR-1), and its first message lands on a boundary participant (VR-2).

**Applies to**: Diagram Generation (participant) · Collaboration Diagram (entity)  
**Source**: `.github/skills/edps-diagram-generatecollaboration/SKILL.md`, Boundary validation rules, VR-1 Single External Interface and VR-2 Boundary-First Reception

## BR-026 Participants share one concern *(entity constraint, should)*
A boundary's participants should share one concern (VR-4).

**Applies to**: Diagram Generation (participant) · Collaboration Diagram (entity)  
**Source**: `.github/skills/edps-diagram-generatecollaboration/SKILL.md`, Boundary validation rules, VR-4 (a warning)

## BR-027 Folders named by number *(entity constraint, must)*
Folders are named by number only; a model's name comes from its main.md heading.

**Applies to**: Hierarchy Management (participant) · Model Folder (entity)  
**Sources**:
- `.github/skills/edps-hierarchy-management/SKILL.md`, Folder naming: "Process folders (`orgModel/[NN]`) and sub-model folders (`[NN]`) are named by their two-digit number only"
- `.github/skills/edps-hierarchy-management/SKILL.md`, Folder naming: "A model's name lives in the first heading of its `main.md` (`# [NN] - [Name]`)"

## BR-028 Filled documents not overwritten *(business rule, must)*
A filled document is never overwritten by a stub generator without confirmation.

**Applies to**: Documentation Automation (participant) · Model Folder (entity)  
**Source**: `.github/skills/edps-documentation-automation/SKILL.md`, 2b. Content Guard Pre-Check: "[filename] already contains generated content. Overwrite? (y/N)"

## BR-029 Metadata refreshed before the map *(business rule, must)*
The metadata is refreshed before the map is built.

**Applies to**: Hierarchy Management, Org Model Map Build (participants) · Hierarchy Metadata, Org Model Map Page (entities)  
**Source**: `.github/skills/edps-org-model-map/SKILL.md`, Inputs: "Refresh them first when the orgModel has changed"

## Changelog

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-30 | Migrated from the domain model's Business Rules section: add BR-024, add BR-025, add BR-026, add BR-027, add BR-028, add BR-029 |
