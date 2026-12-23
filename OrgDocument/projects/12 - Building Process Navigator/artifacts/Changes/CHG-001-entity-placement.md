# CHG-001 — Entity Placement Rule Applied to the Skills and Model 01

**Date**: 2026-12-23
**Source**: [EDPS skills feedback: entity placement](../Source%20Materials/EDPS%20skills%20feedback%20entity%20placement.md) and its patch
**Status**: Applied; owner decision on master data applied the same day

## What Changed

1. **Skills.** The feedback's patch was applied unchanged. `hierarchy-management` gains [entity placement](../../../../../.github/skills/hierarchy-management/references/entity-placement.md), the rule's authority. `hierarchy-validation` replaces HE-3 Entity Carry-Down with HE-3 Single Home and adds HE-4 Justified Exposure and HE-5 Cross-Boundary Relationship. `edps-compliance` 1.3.0 and the gate accept the new rules.
2. **Model 01** (EDPS Skill Development Process) was moved to the rule. Models 02 and 03 already passed.
3. **Organization master data** (owner decision, 2026-12-23). The root's shared classes are organization master data: they set up the fundamental concepts, the organization owns them, and any model at any level references them directly. The rule, `build_metadata.py` (`master_data` in `domain_classes`), `metadata_schema.py`, the HE checks and the map builder support this: `Organization` in the process root's Owner column marks master data, and a relationship to it is stated in the model of the class that uses it.

## Model 01 Decisions

| Class or relationship | Decision | Why |
|---|---|---|
| RequirementsSet, DomainConcepts, TaskBreakdown, ProjectRecord, OrgModel, AIAgentSkill, SkillCategory | Organization master data at the root, owned by the Organization | Owner decision. Each is used by two or more stages; the root collaboration now shows those reads, which the child diagrams already had |
| CheckReport | Home moved to 07 | Only Compliance and Validation writes or reads it. Its root participant and message were replaced by the stage's reads of OrgModel and AIAgentSkill |
| ModelFolder, UIModel | Home is 05 | Used by both 05/01 or 05/02 and 05/03 |
| UIModelEntry | Home is 05/02 | Written there; 05/03 draws it by name only |
| UIPrototype | Home moved to 05/03, as the folder holding that stage's artifacts | Only UI Prototyping used it; its participant was removed from 05's collaboration |
| Copies of a class | Removed; attributes merged into the home | One definition per class (HE-3) |
| Relationships | Each stated once: a relationship to master data in the model of the class that uses it; any other in the lowest model containing both homes, with a line under Relationships to Other Models in the models it left | HE-5, and no duplicate relationships on the map |
| Classes shown above their home | Listed under Exposed from Sub-Domains with the reason | HE-4 |
| Carry-Down Exclusions tables | Removed | Replaced by the rule |

## Effects

- `check_decomposition_coverage.py` passes HC-1, HC-2 and HE-1 to HE-5 for processes 01, 02 and 03, in strict mode.
- The root domain model holds only the seven master data classes and their relationships to each other.
- The org model map has no duplicate relationships. CheckReport and UIPrototype are no longer collaboration participants, so the map shows them as related-class chips rather than entities. Master data entities show the Organization as owner and are drawn in the root's boundary rather than beneath a stage's icon.

## Open for the Owner

- The feedback's open points and other issues are planned as Phase 0 tasks [T01 to T11](../../tasks/task-tracking.md), to be done before the navigator build. The owner confirmed decisions D1, D3 and D4 in the [project plan](../../project-plan.md) on 2026-12-23.
