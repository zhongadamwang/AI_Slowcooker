# CHG-001 — Entity Placement Rule Applied to the Skills and Model 01

**Date**: 2026-12-23
**Source**: [EDPS skills feedback: entity placement](../Source%20Materials/EDPS%20skills%20feedback%20entity%20placement.md) and its patch
**Status**: Applied; owner review open

## What Changed

1. **Skills.** The feedback's patch was applied unchanged. `hierarchy-management` gains [entity placement](../../../../../.github/skills/hierarchy-management/references/entity-placement.md), the rule's authority. `hierarchy-validation` replaces HE-3 Entity Carry-Down with HE-3 Single Home and adds HE-4 Justified Exposure and HE-5 Cross-Boundary Relationship. `edps-compliance` 1.3.0 and the gate accept the new rules.
2. **Model 01** (EDPS Skill Development Process) was moved to the rule. Models 02 and 03 already passed.

## Model 01 Decisions

| Class or relationship | Decision | Why |
|---|---|---|
| RequirementsSet, DomainConcepts, TaskBreakdown, ProjectRecord, OrgModel, AIAgentSkill | Home stays at the root | Each is used by two or more stages. The root collaboration now shows those reads, which the child diagrams already had (for example Planning reads RequirementsSet, Compliance and Validation runs AIAgentSkill) |
| CheckReport | Home moved to 07 | Only Compliance and Validation writes or reads it. Its root participant and message were replaced by the stage's reads of OrgModel and AIAgentSkill |
| ModelFolder, UIModel | Home is 05 | Used by both 05/01 or 05/02 and 05/03 |
| UIModelEntry | Home is 05/02 | Written there; 05/03 draws it by name only |
| UIPrototype | Home moved to 05/03, as the folder holding that stage's artifacts | Only UI Prototyping used it; its participant was removed from 05's collaboration |
| Copies of a class | Removed; attributes merged into the home | One definition per class (HE-3) |
| Relationships | Each stated once, in the lowest model containing both homes; the models they left keep a line under Relationships to Other Models | HE-5, and no duplicate relationships on the map |
| Classes shown above their home | Listed under Exposed from Sub-Domains with the reason | HE-4 |
| Carry-Down Exclusions tables | Removed | Replaced by the rule |

## Effects

- `check_decomposition_coverage.py` passes HC-1, HC-2 and HE-1 to HE-5 for processes 01, 02 and 03, in strict mode.
- The root domain model now shows 20 classes from the stages by name, because their relationships to the shared artifacts are stated there.
- The org model map has no duplicate relationships. CheckReport and UIPrototype are no longer collaboration participants, so the map shows them as related-class chips rather than entities.

## Open for the Owner

- Owners at the root stay the decomposed stage controls (for example RequirementsSet → RequirementsProcessing), which the map uses to place an entity under its stage. The rule says a home's owner should be a leaf control or an entity participant; the checker does not enforce this.
- The feedback's open points (documentation-automation Step 6, orgmodel-update, model-integration, hierarchy-management moving classes on decomposition) are not addressed.
