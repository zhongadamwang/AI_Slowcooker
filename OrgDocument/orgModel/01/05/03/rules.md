# 03 - UI Prototyping Boundary — Rules

The business rules and constraints that govern this model and every model below it. Sources are for tracing only: each statement is meant to be enough on its own.

**Generated**: 2026-12-30T00:00:00Z

## BR-035 Screens trace through the UI model *(entity constraint, must)*
A screen never refers to a domain entity directly; it traces to a UI model entry.

**Applies to**: Inventory Generation (participant) · Screen Inventory, UI Model (entities)  
**Sources**:
- `.github/skills/edps-model-validatealignment/references/cross-model-alignment-contract.md`, Purpose and Scope: "It **preserves** every screen's singular `ui_model_ref` (never a direct domain-entity reference)"
- `OrgDocument/orgModel/02/domain-model.md`, Business Rules, rule 1 "No Direct Domain Reference" (before this migration)

## BR-036 Mockups open without a build step *(entity constraint, must)*
Mockups are standalone HTML, CSS and JavaScript that open without a build step.

**Applies to**: Mockup Generation (participant) · Interactive Mockup (entity)  
**Source**: `.github/skills/edps-screen-generatemockup/SKILL.md`, Intent: "every generated mockup must open directly via `file://`, with zero build step, zero package manager, and zero local server"

## BR-037 Regenerate, don't flag *(business rule, must)*
When a UI model entry changes, the dependent screens are regenerated with a changelog entry, not just flagged.

**Applies to**: Inventory Generation, Layout Generation, Mockup Generation (participants) · UI Model (entity)  
**Sources**:
- PRJ-06 R-629a, `OrgDocument/projects/06 - Building UI Prototype skills/artifacts/Analysis/requirements.md`: "all screens/mockups whose UI Model entry changed must be **regenerated**, not merely flagged as stale"
- PRJ-06 D-11, `OrgDocument/projects/06 - Building UI Prototype skills/artifacts/Analysis/requirements.md`

## BR-038 Flows match the mockup *(entity constraint, must)*
The interaction flows and the mockup's real transitions must match.

**Applies to**: Flow Generation (participant) · Interaction Flow, Interactive Mockup (entities)  
**Source**: `.github/skills/edps-screen-generateflow/SKILL.md`, Verification: "must match a working link; local-state transitions must match exercised behavior."

## BR-039 Feedback recorded and routed *(business rule, must)*
All feedback is recorded and routed to change management; in solo mode it is marked role-played.

**Applies to**: Feedback Discussion (participant) · Feedback Item (entity)  
**Sources**:
- `.github/skills/edps-screen-discussfeedback/SKILL.md`, Purpose: "capture stakeholder feedback, and route it directly into `edps-change-management`'s existing change-document workflow"
- `.github/skills/edps-screen-discussfeedback/SKILL.md`, Intent: "the developer may role-play the relevant stakeholder perspective, with assumptions documented inline"

## Changelog

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-30 | Migrated from the domain model's Business Rules section: add BR-035, add BR-036, add BR-037, add BR-038, add BR-039 |
