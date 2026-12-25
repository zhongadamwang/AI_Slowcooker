# Disposition and Ownership Decisions

**Project**: PRJ-11 Building Skills Iteration 8
**Task**: [T12](../../tasks/T12-owner-decisions-on-dispositions-and-ownership.md)
**Status**: Decided by the owner, 2026-12-15 (all five as proposed; DD-006 to DD-009)
**Last Updated**: 2026-12-15
**Inputs**: [acceptance-before-remediation.md](../Testing/acceptance-before-remediation.md) (T11), the backfill preview, and each model's collaboration diagram

T13 applies the decisions below to the orgModel. A dry run of these decisions on a scratch copy of the orgModel passed HC-1, HC-2, HE-1, HE-2 and HE-3 in strict mode for 01, 02 and 03.

## Summary

| Decision | Decided |
|---|---|
| D1. Dispositions of the 46 undecided controls | `leaf-by-decision` for all 46, rationale "one skill; not decomposed further (PRJ-10 DD-005)" |
| D2. Owners of the 87 business classes | The control or entity whose scope holds each class (rules below); 14 judgement calls marked ◆ |
| D3. Carry-down exclusions | 2: UIPrototype in 01/05/03, OrgModel in 01/05/01 |
| D4. Controls decomposed in this project | None |
| D5. S10 gate open point | Make `boundary_folders_created` pass when no control is decomposed and HC-1 passes |

## D1. Dispositions

Every one of the 46 controls already has a `%% Not decomposed:` comment in its diagram, recorded in PRJ-10 (DD-005): each control is one skill, and a skill is the smallest unit the model needs (SKILL-REQ-001 decision 1: full decomposition is not the target). That is a decision not to decompose, so `leaf-by-decision` records it; the backfill preview's `planned` was only a placeholder. Choosing `planned` instead would show 46 placeholders on the map and leave EP-5 depth coverage at 11/57.

| Model | Controls | Disposition |
|---|---|---|
| 01/01 | ProjectSetup, PlanningTracking, StatusReporting, IssueCreateUpdate, IssueSync | leaf-by-decision |
| 01/02 | Sanitize, Ingest, Merge, GoalsExtraction, W5HAnalysisStep, ScopeMinimization | leaf-by-decision |
| 01/03 | ConceptExtraction, EntityAlignment, ConceptProposal | leaf-by-decision |
| 01/04 | TaskDerivation, EffortEstimation, ScheduleBuilding | leaf-by-decision |
| 01/05/01 | DiagramGeneration, HierarchyManagement, DocumentationAutomation, MigrationTools, OrgModelMapBuild | leaf-by-decision |
| 01/05/02 | UseCaseModeling, UIModeling, AlignmentValidation | leaf-by-decision |
| 01/05/03 | InventoryGeneration, LayoutGeneration, MockupGeneration, FlowGeneration, DocumentAssembly, FeedbackDiscussion | leaf-by-decision |
| 01/06 | ChangeRecording, ImpactAnalysis, ProcessMergePlanning, TopRequirementsUpdate, IntegrationPlanning, OrgModelUpdate | leaf-by-decision |
| 01/07 | HierarchyValidationCheck, ComplianceCheck, SuiteTesting | leaf-by-decision |
| 01/08 | SkillNavigation, WorkflowOrchestration, SkillCreation | leaf-by-decision |
| 03 | ModelUpdate, MetadataRefresh, MapBuild | leaf-by-decision |
| **Total** | **46** | |

## D2. Ownership

Rules (from documentation-automation's ownership rule):

1. A class written by one control of the model is owned by that control.
2. A class written by several controls is owned by the one whose scope holds it (◆).
3. A class only read in the model is owned by its own entity participant, unless that participant is re-declared from a model above: then the control that reads it owns it. hierarchy-validation counts a re-declared participant as the parent's, so it cannot own a class in the child (marked ↑).
4. A class that is not a participant is owned by the participant it is part of, or by the control that chooses it (◆).

Classes owned by a decomposed control in 01 and 01/05 are carried down to the child model (HE-3); with these owners every one is in its child model, except the two exclusions in D3.

### 01

| Class | Owner | Basis |
|---|---|---|
| AIAgentSkill | OrchestrationMeta | Write SKILL.md, scripts and gate |
| ProjectRecord | ProjectTracking | Write folders, plan and tracking |
| RequirementsSet | RequirementsProcessing | Write requirements and goals |
| DomainConcepts | DomainAnalysis | Write concepts and alignment |
| TaskBreakdown | Planning | Write tasks, estimates and schedule |
| OrgModel | DesignVisualization ◆ | Drafts the model folders and diagrams (01/05); ChangeIntegration only updates them |
| CheckReport | ComplianceValidation | Write results |
| SkillCategory | AIAgentSkill ◆ | Classifies a skill; part of AIAgentSkill |

### 01/01

| Class | Owner | Basis |
|---|---|---|
| ProjectRecord | ProjectSetup ◆ | Creates the folders, metadata and registry row; PlanningTracking adds plan and tracking to it |
| TaskBreakdown | PlanningTracking ↑ | Reads the tasks, estimates and schedule here; held by 01/04 |
| TaskFile | PlanningTracking ◆ | Keeps each task's status and criteria; the issue skills only add the issue number or sync status |
| StatusReport | StatusReporting | Write the report |
| GitHubIssue | GitHubIssue | Held by GitHub; written through the GitHub API boundary |
| SyncDirection | IssueSync ◆ | Chooses which way a sync goes |

### 01/02

| Class | Owner | Basis |
|---|---|---|
| SourceMaterial | SourceMaterial | Only read here; the original documents |
| SanitizedRequirements | Sanitize | Write cleaned text and report |
| RequirementsSet | Ingest ◆ | Writes the numbered requirements; Merge and GoalsExtraction add to them |
| Requirement | Ingest ↑ | Writes each numbered requirement |
| W5HAnalysis | W5HAnalysisStep | Write the analysis |
| ScopeAnalysis | ScopeMinimization | Write features and MVP |

### 01/03

| Class | Owner | Basis |
|---|---|---|
| RequirementsSet | ConceptExtraction ↑ | Reads the requirements and goals here; held by 01/02 |
| OrgModel | EntityAlignment ↑ | Reads the domain models and vocabularies |
| DomainConcepts | ConceptExtraction | Write entities, concepts, terms and relationships |
| DomainAlignment | EntityAlignment | Write matches and conflicts |
| NewConceptProposal | ConceptProposal | Write the proposals |

### 01/04

| Class | Owner | Basis |
|---|---|---|
| RequirementsSet | TaskDerivation ↑ | Reads requirements, goals and scope here; held by 01/02 |
| TaskBreakdown | TaskDerivation | Write tasks, criteria and dependencies |
| EffortEstimate | EffortEstimation | Write three-point estimates |
| ProjectSchedule | ScheduleBuilding | Write schedule, critical path and milestones |

### 01/05

| Class | Owner | Basis |
|---|---|---|
| RequirementsSet | UseCaseUIModeling ↑ | Reads the requirements here; held by 01/02 |
| DomainConcepts | ProcessModeling ↑ | Reads the concepts here; held by 01/03 |
| OrgModel | ProcessModeling ◆ | Refreshes its metadata and builds the map; 01/05/01 needs a carry-down exclusion, as it holds the tree's folders (ModelFolder) and metadata rather than the whole OrgModel |
| ModelFolder | ProcessModeling ◆ | Writes the model folders and diagrams; use-case modeling only adds files to them |
| UIModel | UseCaseUIModeling | Write UI models |
| UIPrototype | UIPrototyping ◆ | Writes screens, flows and design document; 01/05/03 needs a carry-down exclusion, as it splits UIPrototype into ScreenInventory, LayoutSpec, InteractiveMockup, InteractionFlow and DesignDocument |

### 01/05/01

| Class | Owner | Basis |
|---|---|---|
| DomainConcepts | DiagramGeneration ↑ | Reads the entities and relationships |
| CollaborationDiagram | DiagramGeneration | Write participants, boxes and messages |
| BoundaryValidationReport | DiagramGeneration | Write VR-1 to VR-4 results |
| ModelFolder | HierarchyManagement | Create the numbered folder and stubs |
| HierarchyMetadata | HierarchyManagement | Record the node and refresh the index |
| ProcessNode | HierarchyMetadata | One node of the metadata |
| MigrationReport | MigrationTools | Write the preview and report |
| OrgModelMapPage | OrgModelMapBuild | Write the page |
| ParticipantStereotype | CollaborationDiagram | The type of a participant in a diagram |

### 01/05/02

| Class | Owner | Basis |
|---|---|---|
| ModelFolder | UseCaseModeling ↑ | Reads the domain model, process and collaboration; held by 01/05/01 |
| RequirementsSet | UseCaseModeling ↑ | Reads the boundary's requirements |
| UseCaseModel | UseCaseModeling | Write actors and use cases |
| UseCaseScript | UseCaseModeling | Write one script per use case |
| UIModel | UIModeling | Write entries and aggregations |
| UIModelEntry | UIModeling ↑ | Writes the entries |
| Aggregation | UIModeling ↑ | Writes the aggregations |
| AlignmentReport | AlignmentValidation | Write the result |

### 01/05/03

| Class | Owner | Basis |
|---|---|---|
| UIModel | InventoryGeneration ↑ | Reads the UI model entries; held by 01/05/02 |
| UIModelEntry | InventoryGeneration ↑ | Reads the UI model entries |
| ScreenInventory | InventoryGeneration | Write the screens |
| Screen | ScreenInventory | One screen of the inventory |
| LayoutSpec | LayoutGeneration | Write HTML, CSS and rationale |
| InteractiveMockup | MockupGeneration | Write the page |
| InteractionFlow | FlowGeneration | Write the flows |
| DesignDocument | DocumentAssembly | Write the summary and guide |
| FeedbackItem | FeedbackDiscussion | Log each item with its screen |

### 01/06

| Class | Owner | Basis |
|---|---|---|
| DomainConcepts | ProcessMergePlanning ↑ | Reads the new process entities |
| OrgModel | OrgModelUpdate | Update model documents |
| ChangeRecord | ChangeRecording ◆ | Writes the change record; OrgModelUpdate only marks it applied |
| ImpactReport | ImpactAnalysis | Write risk and affected artifacts |
| ProcessMergePlan | ProcessMergePlanning | Write the merge plan |
| OrgModelUpdatePlan | TopRequirementsUpdate | Write the update plan |
| IntegrationPlan | IntegrationPlanning | Write the integration plan |
| RiskLevel | ImpactReport | The risk level an impact report gives |

### 01/07

| Class | Owner | Basis |
|---|---|---|
| OrgModel | HierarchyValidationCheck ↑ | Reads the folders, diagrams and metadata |
| AIAgentSkill | SuiteTesting ↑ | Runs each skill's checks; held by 01/08 |
| CheckReport | ComplianceCheck ◆ | The common shape of the three reports; edps-compliance's report gathers the other checks' results |
| HierarchyValidationReport | HierarchyValidationCheck | Write HV, HX and HN results |
| ComplianceReport | ComplianceCheck | Write score, failures and remediation |
| IntegrationTestReport | SuiteTesting | Write results |
| ValidationGroup | HierarchyValidationReport ◆ | Groups the rules of a hierarchy validation report |
| ComplianceGroup | ComplianceReport ◆ | Groups the rules of a compliance report |

### 01/08

| Class | Owner | Basis |
|---|---|---|
| SkillRegistry | SkillCreation | Add it to the catalogue |
| ProjectRecord | SkillNavigation ↑ | Reads the project's outputs; held by 01/01 |
| ProjectState | WorkflowOrchestration | Save progress |
| AIAgentSkill | SkillCreation | Write SKILL.md, scripts and gate |
| WorkflowArchetype | WorkflowOrchestration ◆ | Chooses the workflow |

### 03

| Class | Owner | Basis |
|---|---|---|
| ProjectAnalysis | ProjectAnalysis | Only read here; a project's accepted plans |
| OrgModel | ModelUpdate | Update process, collaboration, domain model, vocabulary and test cases |
| HierarchyMetadata | MetadataRefresh | Write per-process metadata |
| HierarchyIndex | MetadataRefresh | Write the index |
| OrgModelMapPage | MapBuild | Write the single-file page |

Total: 87 classes; 14 judgement calls (◆); 19 owned by a reading control because the class's participant is re-declared (↑). Model 02 has no collaboration diagram of its own, so its 12 classes have no participants to own them and are not in scope (HE-2 skips it).

## D3. Carry-Down Exclusions

| Child model | Class | Owner in the parent | Reason |
|---|---|---|---|
| 01/05/03 | UIPrototype | UIPrototyping (01/05) | Refined here into ScreenInventory, LayoutSpec, InteractiveMockup, InteractionFlow and DesignDocument |
| 01/05/01 | OrgModel | ProcessModeling (01/05) | This model holds the tree's folders (ModelFolder) and metadata (HierarchyMetadata), not the whole OrgModel |

## D4. Controls Decomposed in This Project

None. With D1, no control is `planned`, so there is nothing pending; the 11 existing decompositions stay as they are.

## D5. S10 Gate Open Point (from T09)

`hierarchy-management`'s S10 gate check `boundary_folders_created` needs at least one sub-model folder. A process whose controls are all leaf-by-decision or out-of-scope (model 03 after D1) can then never pass S10, which conflicts with decision 1 (full decomposition is not the target). Decision: the check passes when HC-1 passes and no control is decomposed, and still needs a folder for every decomposed control. Implemented in T13 with a test.

