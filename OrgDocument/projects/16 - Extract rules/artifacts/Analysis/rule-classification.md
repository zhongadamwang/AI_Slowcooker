# Rule Classification — the orgModel's Existing Business Rules

**Project**: PRJ-16 Extract rules
**Task**: T09
**Date**: 2026-12-30
**Status**: Approved by the owner 2026-12-30, with all ten recommendations below accepted
**Scope**: the 63 numbered statements in the `## Business Rules` sections of 14 domain models
**Format**: [rules design](../Design/rules-design.md), contract Section 3.5

## Summary

| | Count |
|---|---|
| Statements | 63 |
| Kept as rules | 58 (BR-001 to BR-058, proposed) |
| — kept as written | 43 |
| — restated (wording changed to match the source, made usable on its own, or *must* changed to *should*) | 15 |
| Left out | 5 (2 duplicates, 2 design decisions, 1 covered by a parent rule) |
| Kinds | 30 business rules, 28 entity constraints, 0 external constraints |
| Sources found in a skill definition or a project document | 55 rules |
| Source unknown, in full or in part | 3 rules (BR-019, BR-037, BR-044) |
| Decisions for the owner (⚑) | 10, all decided as recommended |

**Where the rules came from.** PRJ-10 wrote these sections in 2026-12-13 from the skills' `SKILL.md` files and its own [target structure](../../../10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md); 02's six came from PRJ-06. So most sources are `document` sources pointing at a skill definition. T10 copies the exact quotes into `rules.json`.

**IDs.** Proposed in model order, so the owner can refer to them; T10 assigns them for good. Statements are shortened here only where marked "as written"; restated ones show the new wording.

Columns: **#** is the statement's number in its domain model today. **Decision**: Keep, Restate or Leave out. **Kind**: BR business rule, EC entity constraint; strength `must` unless marked *should*. **Applies to**: participants (P) and entities (E) of the model, by id.

## 01 — EDPS Skill Development Process (process root)

| # | ID | Decision | Statement | Kind | Applies to | Source |
|---|---|---|---|---|---|---|
| 1 | BR-001 | Keep | Every iteration project has a project record before any analysis starts. | BR | P ProjectTracking, RequirementsProcessing · E ProjectRecord | PRJ-10 target structure §3, Process step 1 |
| 2 | BR-002 | Keep | The Project Owner approves the plan before tasks start, and signs off before release; in solo mode the Developer may record this approval for themself. | BR | P Planning, ProjectTracking · E TaskBreakdown | PRJ-10 target structure §3, steps 4 and 7 ("the owner approves the plan"); `edps-project-document-management/SKILL.md` (solo self-attestation) |
| 3 | BR-003 | Keep | An AI agent skill is released only when its gate passes and the suite's checks pass. | BR | P ComplianceValidation · E AIAgentSkill | `edps-workflow-orchestrator/SKILL.md` (gate before complete); `edps-integration-testing/SKILL.md` |
| 4 | BR-004 | ⚑ Restate | Every requirement set, task breakdown and check belongs to the project record of the iteration that made it. | EC | E ProjectRecord, RequirementsSet, TaskBreakdown | PRJ-10 target structure §3; the old wording ("traces back to") was vague |
| 5 | BR-005 | Keep | Changes to the org model are made only through the Process, Change and Model Integration stage. | BR | P ChangeIntegration · E OrgModel | `edps-orgmodel-update/SKILL.md`, Sole Writer |

## 01/01 — Project Initialization and Tracking

| # | ID | Decision | Statement | Kind | Applies to | Source |
|---|---|---|---|---|---|---|
| 1 | BR-006 | Keep | Every project has a main.md in every folder it creates, and a registry row in projects.md. | EC | P ProjectSetup · E ProjectRecord | `edps-project-document-management/SKILL.md`, Outputs |
| 2 | BR-007 | Keep | A task is marked complete only when its acceptance criteria are met. | EC | P PlanningTracking · E TaskFile | `edps-project-planning-tracking/SKILL.md`: "Mark a task completed only when its acceptance criteria are met." |
| 3 | BR-008 | Restate | Every figure in a status report comes from a project document, which the report names; a figure no document records is left out, never estimated. | EC | P StatusReporting · E StatusReport | `edps-project-status-reporting/SKILL.md`: "Every figure comes from a project document; cite which one." (old: "comes from a plan-* output") |
| 4 | BR-009 | Keep | A project's collaboration mode is never inferred: missing means traditional. | EC | P ProjectSetup · E ProjectRecord | `edps-project-document-management/SKILL.md`, rule 8: "Never infer collaboration_mode" |
| 5 | BR-010 | Keep | GitHub credentials stay in the local credentials file and are never committed. | BR | P IssueCreateUpdate, IssueSync | `edps-github-issue-create-update/SKILL.md`, Inputs: "the real file is git-ignored" |

## 01/02 — Requirements Processing

| # | ID | Decision | Statement | Kind | Applies to | Source |
|---|---|---|---|---|---|---|
| 1 | BR-011 | Keep | Requirement IDs are permanent: a re-ingest keeps them, and a removed ID is never reused. | EC | P Ingest · E Requirement | `edps-requirements-ingest/SKILL.md`: "Never reuse the number of a removed requirement." |
| 2 | BR-012 | Keep | No requirement, target or KPI is invented; what the sources leave open becomes an open question. | BR | P Ingest, GoalsExtraction | `edps-goals-extract/SKILL.md`: "Do not invent targets." |
| 3 | BR-013 | Keep | Every goal, criterion and KPI cites at least one requirement. | BR | P GoalsExtraction | `edps-goals-extract/SKILL.md` and its gate (source_refs) |
| 4 | BR-014 | ⚑ Keep, *should* | A source that mixes business needs with implementation detail should be sanitized before ingestion. | BR *should* | P Sanitize, Ingest · E SourceMaterial, SanitizedRequirements | `edps-workflow-orchestrator/SKILL.md`, S00: an optional pre-step, included when the source is not clean |

## 01/03 — Domain Analysis

| # | ID | Decision | Statement | Kind | Applies to | Source |
|---|---|---|---|---|---|---|
| 1 | BR-015 | Keep | Every concept, entity and relationship cites the requirements it came from. | EC | P ConceptExtraction · E DomainConcepts | `edps-domain-extractconcepts/SKILL.md`: "traced to requirement IDs" |
| 2 | — | ⚑ Leave out | This stage never edits the org model. | | | Covered by BR-005 in 01, which governs every model below it |
| 3 | BR-016 | Keep | A concept that matches an existing one uses the organization's term. | BR | P EntityAlignment · E DomainAlignment | `edps-domain-alignentities/SKILL.md`, description |

## 01/04 — Planning

| # | ID | Decision | Statement | Kind | Applies to | Source |
|---|---|---|---|---|---|---|
| 1 | BR-017 | Keep | Every in-scope requirement is covered by at least one task. | EC | P TaskDerivation · E TaskBreakdown | `edps-plan-derivetasks/SKILL.md`: "Every in-scope requirement is covered by at least one task" |
| 2 | BR-018 | Keep | Every acceptance criterion is testable. | EC | P TaskDerivation · E TaskBreakdown | `edps-plan-derivetasks/SKILL.md`, description ("testable acceptance criteria") |
| 3 | BR-019 | ⚑ Keep | Estimates made without historical data are labelled as such and given a wider interval. | EC | P EffortEstimation · E EffortEstimate | **Unknown**: `edps-plan-estimateeffort/SKILL.md` names historical data as optional input but does not state the rule |
| 4 | BR-020 | Keep | Every date follows from a stated start date, or the calendar is marked uncommitted. | EC | P ScheduleBuilding · E ProjectSchedule | `edps-plan-buildschedule/SKILL.md`: "mark the calendar as uncommitted. Do not invent dates." |

## 01/05 — Design and Visualization

| # | ID | Decision | Statement | Kind | Applies to | Source |
|---|---|---|---|---|---|---|
| 1 | BR-021 | Keep | Process models come before boundary models, and boundary models before prototypes. | BR | P ProcessModeling, UseCaseUIModeling, UIPrototyping | `edps-workflow-orchestrator/SKILL.md`, Skill Catalogue (S32 needs S09, S10; S33 needs S40) |
| 2 | BR-022 | Keep | Only a software boundary with an aligned UI model is prototyped. | BR | P UIPrototyping · E UIModel | Catalogue (S33 needs S40); alignment contract §2.2 |
| 3 | BR-023 | Keep | The org model map is rebuilt after models change. | BR | P ProcessModeling · E OrgModel | `edps-orgmodel-update/SKILL.md`, guard step 5 (rebuild the navigation pages) |

## 01/05/01 — Process Modeling and Hierarchy

| # | ID | Decision | Statement | Kind | Applies to | Source |
|---|---|---|---|---|---|---|
| 1 | BR-024 | Keep | Only a control participant may be decomposed (VR-3). | BR | P HierarchyManagement · E CollaborationDiagram | `edps-diagram-generatecollaboration/SKILL.md`: "only control-type participants may become sub-processes" |
| 2 | BR-025 | Keep | Exactly one external actor sends into a boundary (VR-1), and its first message lands on a boundary participant (VR-2). | EC | P DiagramGeneration · E CollaborationDiagram | `edps-diagram-generatecollaboration/SKILL.md`, boundary rules |
| 3 | BR-026 | Keep, *should* | A boundary's participants should share one concern (VR-4). | EC *should* | P DiagramGeneration · E CollaborationDiagram | Same; VR-4 is a warning |
| 4 | BR-027 | Keep | Folders are named by number only; a model's name comes from its main.md heading. | EC | P HierarchyManagement · E ModelFolder | `edps-hierarchy-management/SKILL.md`, Folder naming |
| 5 | BR-028 | Keep | A filled document is never overwritten by a stub generator without confirmation. | BR | P DocumentationAutomation · E ModelFolder | `edps-documentation-automation/SKILL.md`, §2b Content Guard |
| 6 | BR-029 | Keep | The metadata is refreshed before the map is built. | BR | P HierarchyManagement, OrgModelMapBuild · E HierarchyMetadata, OrgModelMapPage | `edps-org-model-map/SKILL.md`, Inputs (refresh first) |

## 01/05/02 — Use-Case and UI Modeling

| # | ID | Decision | Statement | Kind | Applies to | Source |
|---|---|---|---|---|---|---|
| 1 | BR-030 | Keep | A boundary's type must be declared before any use-case or UI model is made. | BR | P UseCaseModeling, UIModeling · E ModelFolder | `edps-usecase-generatemodel/SKILL.md`, Step 0; alignment contract §2.1 |
| 2 | BR-031 | Keep | Only a software boundary gets a UI model. | EC | P UIModeling · E UIModel | Alignment contract §2.2 |
| 3 | BR-032 | ⚑ Keep, *should* | Every use case should trace to at least one requirement. | EC *should* | P UseCaseModeling · E UseCaseModel | `edps-usecase-generatemodel/SKILL.md`, Step 2: a use case with no requirement "is a signal to reconsider" |
| 4 | BR-033 | ⚑ Restate | A UI model entry refers only to entities of its own boundary's domain model or classes shared with the whole process. | EC | P UIModeling · E UIModel | Alignment contract §1.1 and §6 (the old wording predates shared classes) |
| 5 | BR-034 | Keep | Every modeling round ends with an alignment check. | BR | P AlignmentValidation · E AlignmentReport | Alignment contract §4.4 |

## 01/05/03 — UI Prototyping

| # | ID | Decision | Statement | Kind | Applies to | Source |
|---|---|---|---|---|---|---|
| 1 | BR-035 | Keep | A screen never refers to a domain entity directly; it traces to a UI model entry. | EC | P InventoryGeneration · E ScreenInventory, UIModel | Alignment contract (Purpose: every screen keeps its single `ui_model_ref`); 02's rule 1 |
| 2 | BR-036 | Keep | Mockups are standalone HTML, CSS and JavaScript that open without a build step. | EC | P MockupGeneration · E InteractiveMockup | `edps-screen-generatemockup/SKILL.md`: "open directly via file://, with zero build steps" |
| 3 | BR-037 | Keep | When a UI model entry changes, the dependent screens are regenerated with a changelog entry, not just flagged. | BR | P InventoryGeneration, LayoutGeneration, MockupGeneration · E UIModel | **Unknown** in the skills; first written as 02's rule 3 "Regenerate, Don't Flag" (PRJ-06). *T10 found it: PRJ-06 R-629a and decision D-11* |
| 4 | BR-038 | Keep | The interaction flows and the mockup's real transitions must match. | EC | P FlowGeneration · E InteractionFlow, InteractiveMockup | `edps-screen-generateflow/SKILL.md`: "must match a working link" |
| 5 | BR-039 | Keep | All feedback is recorded and routed to change management; in solo mode it is marked role-played. | BR | P FeedbackDiscussion · E FeedbackItem | `edps-screen-discussfeedback/SKILL.md`, Intent |

## 01/06 — Process, Change and Model Integration

As worked in the [design](../Design/rules-design.md) Section 9.

| # | ID | Decision | Statement | Kind | Applies to | Source |
|---|---|---|---|---|---|---|
| 1 | BR-040 | Restate | Only the Org Model Update step writes to the orgModel; the other steps produce plans. | BR | P OrgModelUpdate · E OrgModel | `edps-orgmodel-update/SKILL.md`, Sole Writer |
| 2 | BR-041 | Restate | No plan is applied to the orgModel before it is accepted: by the process owner, or in solo mode by the developer, stated explicitly. | BR | P OrgModelUpdate · E OrgModelUpdatePlan, IntegrationPlan, ProcessMergePlan | Same (old: "before the Project Owner accepts it") |
| 3 | BR-042 | Restate | Impact analysis first runs without changing anything; repairs are made only after the user confirms them. | BR | P ImpactAnalysis · E ImpactReport | `edps-change-impact-analysis/SKILL.md`, Step 5 (old: "runs in what-if mode before any repair") |
| 4 | BR-043 | Restate | A CRITICAL risk is reported as HIGH with the critical flag set. | EC | E ImpactReport | `edps-change-impact-analysis/SKILL.md`, risk table |
| 5 | BR-044 | ⚑ Keep | A change record keeps its ID, and a rejected change stays recorded. | EC | E ChangeRecord · transition ChangeRecord: Proposed --> Rejected | `edps-change-management/SKILL.md`, Change ID Management (the ID); **unknown** for the rejected change |

## 01/07 — Compliance and Validation

| # | ID | Decision | Statement | Kind | Applies to | Source |
|---|---|---|---|---|---|---|
| 1 | BR-045 | Keep | Groups B and C are BLOCKED when the hierarchy is INVALID. | BR | P ComplianceCheck · E ComplianceReport | `edps-compliance/SKILL.md`: BLOCKED when hierarchy validation did not reach VALID or MOSTLY_VALID |
| 2 | BR-046 | Keep | Auto-fix repairs only metadata and navigation links, never structural errors. | BR | P HierarchyValidationCheck · E HierarchyValidationReport | `edps-hierarchy-validation/SKILL.md`, Step 6: "Fixes for structural ERROR-severity rules … are not auto-applied — they require human review." |
| 3 | BR-047 | Restate | Every failure in a check report names its rule and the skill that fixes it. | EC | E HierarchyValidationReport, ComplianceReport | `edps-compliance/SKILL.md`, remediation table |
| 4 | BR-048 | Restate | The compliance check uses the boundary validation of model 05/01 and does not re-implement the boundary rules. | BR | P ComplianceCheck | `edps-diagram-generatecollaboration/SKILL.md`: "single owner of … VR-1 to VR-4" |

## 01/08 — Orchestration and Meta

| # | ID | Decision | Statement | Kind | Applies to | Source |
|---|---|---|---|---|---|---|
| 1 | BR-049 | ⚑ Restate | A skill is marked complete only when its completion gate passes; the skills that need it wait. | BR | P WorkflowOrchestration · E ProjectState | `edps-workflow-orchestrator/SKILL.md`: "run each skill's completion gate before marking it complete" (old: "stops at the first gate that fails") |
| 2 | BR-050 | Keep | Every skill has a completion gate and is listed in the catalogue. | EC | P SkillCreation · E AIAgentSkill, SkillRegistry | `edps-workflow-orchestrator/SKILL.md`, Skill Catalogue |
| 3 | BR-051 | Keep | A resumed workflow never re-runs a completed skill. | BR | P WorkflowOrchestration · E ProjectState | `edps-workflow-orchestrator/SKILL.md`, DAG Prerequisite Engine |
| 4 | BR-052 | Keep | Recommendations say why, citing what the project already has. | BR | P SkillNavigation | `edps-skill-navigator/SKILL.md`, Workflow ("why it fits") |

## 02 — UI Prototype Skill Development (pointer model; its domain model stays the authority for the UI classes)

02 has no participants: its collaboration file is a pointer. Its rules can apply only to its classes.

| # | ID | Decision | Statement | Kind | Applies to | Source |
|---|---|---|---|---|---|---|
| 1 | — | ⚑ Leave out | No Direct Domain Reference | | | Duplicate of BR-035 in 01/05/03, where the screens are made |
| 2 | BR-053 | Restate | Every project has exactly one base UI model; derived models are filtered or adapted views of it, never written on their own. | EC | E UIModel | 02's domain model (PRJ-06); `edps-ui-generatemodel/SKILL.md` |
| 3 | — | ⚑ Leave out | Regenerate, Don't Flag | | | Duplicate of BR-037 in 01/05/03 |
| 4 | BR-054 | Restate | A component inventory evolves freely until a design specification is imported; from then on it must reuse exactly what the specification shows. | EC | E ComponentInventory, DesignSpecification | 02's domain model (PRJ-06); `edps-screen-generatelayout/SKILL.md` (strict conformance) |
| 5 | — | ⚑ Leave out | No Target Framework Assumption | | | A design decision about how the model was built; mockups' portability is BR-036 |
| 6 | — | ⚑ Leave out | Gate/Mode Reuse | | | A design decision about how the model was built, not a rule of the process |

## 03 — Org Model Maintenance and Viewing

| # | ID | Decision | Statement | Kind | Applies to | Source |
|---|---|---|---|---|---|---|
| 1 | BR-055 | Restate | Only accepted changes are applied to the org model. | BR | P ModelUpdate · E OrgModel | `edps-orgmodel-update/SKILL.md`, Sole Writer |
| 2 | BR-056 | Keep | The metadata is refreshed after every change to the model documents, and before the map is built. | BR | P MetadataRefresh, MapBuild · E HierarchyMetadata | `edps-orgmodel-update/SKILL.md`, guard step 5 |
| 3 | BR-057 | Keep | A model's name comes from its main.md heading; to rename it, remove and rebuild its metadata file. | EC | E HierarchyMetadata | `edps-hierarchy-management/SKILL.md`, Folder naming |
| 4 | BR-058 | Keep | The map is rebuilt, never edited by hand. | EC | P MapBuild · E OrgModelMapPage | `edps-org-model-map/SKILL.md`; the index's "do not edit by hand" |

## Decisions for the Owner (⚑)

The owner accepted every recommendation on 2026-12-30.

| | Rule | Question | Recommended |
|---|---|---|---|
| 1 | BR-004 (01 #4) | "Every requirement, task and check traces back to the project record" is vague. | **Restate** as above; or leave it out |
| 2 | BR-014 (01/02 #4) | The orchestrator treats sanitizing as an optional pre-step. | **should**, not must |
| 3 | 01/03 #2 | "This stage never edits the org model" follows from BR-005 in the process root. | **Leave out**; BR-005 governs 01/03 |
| 4 | BR-019 (01/04 #3) | No skill states it. | **Keep** with an unknown source, as the planning practice it records; or leave out |
| 5 | BR-032 (01/05/02 #3) | The skill calls a use case without requirements "a signal to reconsider". | **should**, not must |
| 6 | BR-033 (01/05/02 #4) | The old wording forbids the shared classes the contract now allows. | **Restate** as above |
| 7 | 02 #1, #3 | Same rules as 01/05/03 #1 and #3, in another process, so 01/05/03 cannot cite them. | **Keep them in 01/05/03 only**, where the screens are made; leave 02's out |
| 8 | 02 #5, #6 | Design decisions about how 02's model was built. | **Leave out** |
| 9 | BR-044, BR-037 | Half of BR-044 and all of BR-037 have no source in the skills. | **Keep**, with the search recorded as an unknown source |
| 10 | BR-049 (01/08 #1) | "Stops at the first gate that fails" is stronger than the orchestrator, which marks a skill complete only when its gate passes and blocks what depends on it. | **Restate** as above |

