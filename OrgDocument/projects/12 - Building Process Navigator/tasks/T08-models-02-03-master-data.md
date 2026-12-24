# T08: Review orgModel 02 and 03 for master data

**Task ID**: T08  
**Phase**: Phase 0 - Entity Placement Fixes  
**Priority**: P2-Medium  
**Estimated Effort**: 0.5 day  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-23  
**Last Updated**: 2026-12-23

## Description

Models 02 and 03 pass HE-3 to HE-5 but mark no master data. Their shared classes may need the `Organization` owner.

## Objectives

- Each shared root class of 02 and 03 is either master data or has a recorded reason not to be

## Detailed Requirements

- **FR-08.1**: List each root class used by more than one stage, propose master data, owner confirms
- **FR-08.2**: Apply with T02's script and refresh the map

## Acceptance Criteria

- [x] 02 and 03 pass HC and HE in strict mode after the change
- [x] Owner confirmation recorded in CHG-001 or a new change record

## Dependencies

- T02

## Result

Owner decision, 2026-12-23: organization master data spans all processes at any level, and the classes a process root defines span all its sub-processes at any level. Owner choices: organization master data lives in a new organization domain model, `OrgDocument/orgModel/domain-model.md`; the classes shared by processes 01 and 03 become organization master data; a class defined in two processes is an HE-3 error.

Done: the nine classes (AIAgentSkill, DomainConcepts, HierarchyMetadata, OrgModel, OrgModelMapPage, ProjectRecord, RequirementsSet, SkillCategory, TaskBreakdown) moved to the organization's domain model with `place_classes.py --master`; processes 01 and 03 reference them by name. Relationships to process root classes now stay in the model that uses them. The skills (rule, checker, metadata, placement script, map, alignment validator, and the writing skills' text) follow both rules.

Owner decision on the nine UI prototype classes defined in both process 02 and 01/05 (Aggregation, UIModelEntry, ScreenInventory, Screen, LayoutSpec, InteractiveMockup, InteractionFlow, DesignDocument, FeedbackItem): process 02 keeps them, and 01/05's copies are retired. 01/05 drops their rows, attributes and the relationships among them, and draws by name only the six that 01/05/03's collaboration uses as participants (plus ScreenInventory and UIModelEntry in 05, for their relationships to UIModel). HE-3 now has no errors anywhere; process 01 keeps eight HE-3 warnings, one per name-only reference to a class process 02 defines, because the rule shares classes between processes only as organization master data.
