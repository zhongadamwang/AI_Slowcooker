# Target Model Structure — PRJ-10 T02

**Task**: [T02 - Design the Target Model Structure](../../tasks/T02-design-the-target-model-structure.md)  
**Date**: 2026-12-13  
**Status**: Approved by the owner at M1, 2026-12-13 ("Approve all four points")  
**Built from**: the [model inventory](model-inventory.md), the [accepted definition](../Source%20Materials/well-developed-orgmodel.md) and the skill catalogue in `.github/skills/README.md`  
**Requirements**: R-006, R-014 to R-020, R-046  
**Decisions**: [DD-001 to DD-005](design-decisions.md)

This is the one design that T03 to T08 follow. **Points for your review are marked ▶.**

## 1. Rules Every Model Follows

1. **Participants** are written as `participant Id@{ "type": "...", "label": "..." }`, the form model 01 uses today. The id is PascalCase and the label is in words.
2. **Actors** are roles: Developer, Project Owner and Requirement Source. **The AI Assistant** is the boundary through which the Developer reaches each process (DD-003). **GitHub** is an external-system boundary. No people's names and no product names as actors (D-5).
3. **Only the Developer sends into a box.** The Project Owner talks only to the Developer. This keeps one external actor per boundary (VR-1), and the first message lands on the AI Assistant boundary (VR-2). *Amended in T09 ([DD-008](design-decisions.md)): in a child diagram the parent skill group is the actor outside the box; the Developer asks it, and it sends into the box (HV-2).*
4. **Controls are skills, or groups of skills.** Entities are the artifacts the skills write or read, and each entity has a class with the same name as its participant id (DD-002).
5. **Shared artifact classes live in model 01's top domain model**, and each child defines only its own (DD-004).
6. **A model is decomposed when its main diagram has more than 7 control participants** (DD-005). Each decomposed control gets a `%% Decomposition: Id → NN/collaboration.md` comment.
7. **Every folder meets the per-folder definition of done** (R-021 to R-034), including a `test-cases/` folder with one file per case.

## 2. Resulting Tree

```text
orgModel/
├── 01  EDPS Skill Development Process              level 0
│   ├── 01  Project Initialization and Tracking     level 1
│   ├── 02  Requirements Processing                 level 1
│   ├── 03  Domain Analysis                         level 1
│   ├── 04  Planning                                level 1
│   ├── 05  Design and Visualization                level 1
│   │   ├── 01  Process Modeling and Hierarchy      level 2
│   │   ├── 02  Use-Case and UI Models              level 2
│   │   └── 03  UI Prototyping                      level 2
│   ├── 06  Process, Change and Model Integration   level 1
│   ├── 07  Compliance and Validation               level 1
│   └── 08  Orchestration and Meta                  level 1
├── 02  UI Prototype Skill Development Process      level 0: pointer to 01/05 (DD-001 keeps its domain model)
└── 03  Org Model Maintenance and Viewing           level 0
```

That makes 15 model folders: 01 and its 11 descendants, plus 02 and 03. The model tree has the root plus 3 levels, meeting the "at least 3 levels" target (R-039). The child order follows the work order of an iteration project and sets the folder numbers.

## 3. Model 01: EDPS Skill Development Process (Top Level)

**Subject**: how the organization builds, tests and releases its AI agent skills through iteration projects. Each iteration moves through the eight stages, each stage a child model.

### Process (`process.md`)

Based on the "AI Skills Development Pipeline" flowchart (inventory, diagram 3), recast as the iteration cycle:

1. Owner requests an improvement; the Developer starts an iteration project (C1)
2. Process the requirements and goals (C2)
3. Analyse domain concepts against the org model (C3)
4. Plan: tasks, estimates and schedule (C4); the owner approves the plan
5. For each task: design and model (C5), build or change the skill (C8), check it (C7), and record progress (C1)
6. Apply accepted changes to the org model (C6)
7. The owner reviews and signs off; the release is recorded (C1)
8. Feedback and change requests start the next iteration (C6 → step 1)

### Main collaboration diagram (draft)

```mermaid
sequenceDiagram
    %% Stereotypes: Developer=actor, ProjectOwner=actor | AIAssistant=boundary | ProjectTracking=control, RequirementsProcessing=control, DomainAnalysis=control, Planning=control, DesignVisualization=control, ChangeIntegration=control, ComplianceValidation=control, OrchestrationMeta=control | ProjectRecord=entity, RequirementsSet=entity, DomainConcepts=entity, TaskBreakdown=entity, OrgModel=entity, AIAgentSkill=entity, CheckReport=entity
    participant Developer@{ "type": "actor", "label": "Developer" }
    participant ProjectOwner@{ "type": "actor", "label": "Project Owner" }

    box EDPS Skill Development
        participant AIAssistant@{ "type": "boundary", "label": "AI Assistant" }
        participant ProjectTracking@{ "type": "control", "label": "Project Initialization and Tracking" }
        %% Decomposition: ProjectTracking → 01/collaboration.md
        participant RequirementsProcessing@{ "type": "control", "label": "Requirements Processing" }
        %% Decomposition: RequirementsProcessing → 02/collaboration.md
        participant DomainAnalysis@{ "type": "control", "label": "Domain Analysis" }
        %% Decomposition: DomainAnalysis → 03/collaboration.md
        participant Planning@{ "type": "control", "label": "Planning" }
        %% Decomposition: Planning → 04/collaboration.md
        participant DesignVisualization@{ "type": "control", "label": "Design and Visualization" }
        %% Decomposition: DesignVisualization → 05/collaboration.md
        participant ChangeIntegration@{ "type": "control", "label": "Process, Change and Model Integration" }
        %% Decomposition: ChangeIntegration → 06/collaboration.md
        participant ComplianceValidation@{ "type": "control", "label": "Compliance and Validation" }
        %% Decomposition: ComplianceValidation → 07/collaboration.md
        participant OrchestrationMeta@{ "type": "control", "label": "Orchestration and Meta" }
        %% Decomposition: OrchestrationMeta → 08/collaboration.md
        participant ProjectRecord@{ "type": "entity", "label": "Project Record" }
        participant RequirementsSet@{ "type": "entity", "label": "Requirements Set" }
        participant DomainConcepts@{ "type": "entity", "label": "Domain Concepts" }
        participant TaskBreakdown@{ "type": "entity", "label": "Task Breakdown" }
        participant OrgModel@{ "type": "entity", "label": "Org Model" }
        participant AIAgentSkill@{ "type": "entity", "label": "AI Agent Skill" }
        participant CheckReport@{ "type": "entity", "label": "Check Report" }
    end

    ProjectOwner->>Developer: Request a skill improvement
    Developer->>AIAssistant: Start an iteration project
    AIAssistant->>OrchestrationMeta: Recommend the skill sequence
    AIAssistant->>ProjectTracking: Create the project record
    ProjectTracking->>ProjectRecord: Write folders, plan and tracking
    AIAssistant->>RequirementsProcessing: Ingest the source material
    RequirementsProcessing->>RequirementsSet: Write requirements and goals
    AIAssistant->>DomainAnalysis: Extract and align domain concepts
    DomainAnalysis->>OrgModel: Read existing models
    DomainAnalysis->>DomainConcepts: Write concepts and alignment
    AIAssistant->>Planning: Derive, estimate and schedule tasks
    Planning->>TaskBreakdown: Write tasks, estimates and schedule
    AIAssistant-->>Developer: Plan ready
    Developer->>ProjectOwner: Ask for plan approval
    ProjectOwner-->>Developer: Plan approved
    loop Each task
        Developer->>AIAssistant: Work on the next task
        AIAssistant->>DesignVisualization: Model processes, use cases and UI
        DesignVisualization->>OrgModel: Draft diagrams and model folders
        AIAssistant->>OrchestrationMeta: Build or change the skill
        OrchestrationMeta->>AIAgentSkill: Write SKILL.md, scripts and gate
        AIAssistant->>ComplianceValidation: Run gates, tests and model checks
        ComplianceValidation->>CheckReport: Write results
        AIAssistant->>ProjectTracking: Record task progress
    end
    AIAssistant->>ChangeIntegration: Apply accepted changes
    ChangeIntegration->>OrgModel: Update model documents
    AIAssistant-->>Developer: Iteration ready for review
    Developer->>ProjectOwner: Ask for sign-off
```

### Top-level classes (shared, DD-004)

| Class | What it is | Used by |
|---|---|---|
| AIAgentSkill | A skill: SKILL.md, scripts, gate and references (kept from today's model, without "extends Skill") | C7, C8 |
| ProjectRecord | A project folder: plan, task files, tracking, metadata | C1, C4 |
| RequirementsSet | `requirements.json/.md` and `goals.json/.md` | C2, C3, C4 |
| DomainConcepts | `domain-concepts` and `domain-alignment` outputs | C3, C5, C6 |
| TaskBreakdown | `task-breakdown`, estimates and schedule | C4, C1 |
| OrgModel | The `OrgDocument/orgModel` tree (kept) | C3, C5, C6, model 03 |
| CheckReport | A gate, test or model-check result | C7 |
| SkillCategory (enum) | The catalogue stages (kept, values replaced) | all |

Plus ProjectOwner (actor class, kept). AutomationLevel is dropped, because nothing uses it.

## 4. The Eight Children of Model 01

▶ **Boundary type: proposed `software` for every child**, and for the three children of 05. Each child is a group of AI agent skills (SKILL.md files, scripts and gates) that the organization builds and runs. Per the alignment contract (section 2.2), `software` allows but does not require UI. No screens are expected, because the skills are used through conversation. **Confirm or change at M1.**

| # | Child | Skills (controls) | Entities (artifacts) | Controls | Children? |
|---|---|---|---|---|---|
| 01 | Project Initialization and Tracking | project-document-management, project-planning-tracking, project-status-reporting, github-issue-create-update, github-issue-sync-status | ProjectRecord\*, TaskFile, StatusReport, GitHubIssue (in a GitHub external-system box) | 5 | No |
| 02 | Requirements Processing | requirements-sanitize, requirements-ingest, requirements-merge, goals-extract, process-w5h, process-scopemin | SourceMaterial, RequirementsSet\*, W5HAnalysis, ScopeAnalysis | 6 | No |
| 03 | Domain Analysis | domain-extractconcepts, domain-alignentities, domain-proposenewconcepts | DomainConcepts\*, DomainAlignment, ConceptProposal; reads OrgModel\* | 3 | No |
| 04 | Planning | plan-derivetasks, plan-estimateeffort, plan-buildschedule | TaskBreakdown\*, EffortEstimate, ProjectSchedule; reads RequirementsSet\* | 3 | No |
| 05 | Design and Visualization | 15 skills, in three groups | (in its children) | 15 → 3 | **Yes: 3** |
| 06 | Process, Change and Model Integration | process-merge, process-findtopandupdate, change-management, change-impact-analysis, model-integration, orgmodel-update | ChangeRecord, ImpactReport, IntegrationPlan, OrgModel\* | 6 | No |
| 07 | Compliance and Validation | hierarchy-validation, edps-compliance, integration-testing | HierarchyValidationReport, ComplianceReport, IntegrationTestReport, CheckReport\* | 3 | No |
| 08 | Orchestration and Meta | edps-workflow-orchestrator, edps-skill-navigator, skill-creator | WorkflowState, SkillRegistry, AIAgentSkill\* | 3 | No |

\* = a class defined at the top level (DD-004).

The Requirement Source actor appears only in 02, and talks to the Developer. The Project Owner appears in 06 (change approval) and talks to the Developer.

### Children of 05 Design and Visualization (level 2)

| # | Child | Skills (controls) | Entities | Controls | Children? |
|---|---|---|---|---|---|
| 05/01 | Process Modeling and Hierarchy | diagram-generatecollaboration, hierarchy-management, documentation-automation, migration-tools, org-model-map | CollaborationDiagram, BoundaryValidationReport, HierarchyMetadata (kept), ProcessNode (kept), OrgModelMapPage | 5 | No |
| 05/02 | Use-Case and UI Models | usecase-generatemodel, ui-generatemodel, model-validatealignment | UseCaseModel, UIModel, AlignmentReport | 3 | No |
| 05/03 | UI Prototyping | screen-generateinventory, screen-generatelayout, screen-generatemockup, screen-generateflow, screen-assembledocument, screen-discussfeedback | ScreenInventory, LayoutSpec, InteractiveMockup, InteractionFlow, DesignDocument, FeedbackItem | 6 | No |

▶ **UI model classes and DD-001.** UIModel and the six 05/03 entities are defined in `orgModel/02/domain-model.md`, which is not an ancestor of 05/02 or 05/03. The map looks for a class only in the entity's own model and its ancestors, so these entities would show "no class" warnings. **Proposal:** 05/02 and 05/03 each list these classes with a one-line summary and the note "Defined in orgModel/02/domain-model.md (authoritative; read by skills)", and with no properties of their own. That satisfies the map without a second definition to keep in step. The alternative, a full copy, risks drift.

## 5. Model 02: Pointer

| File | Becomes |
|---|---|
| `main.md` | Short pointer: a short note that UI prototype skill development is modeled in 01/05 Design and Visualization (linking to `../01/05/main.md`), and that this folder keeps the UI model classes the skills read (DD-001) |
| `process.md`, `collaboration.md`, `test-case-list.md` | One-line pointers to 01/05/03 |
| `domain-model.md`, `vocabulary.md` | Unchanged (DD-001) |

T07 checks early that `build_metadata.py` and `hierarchy-validation` accept a pointer folder (task risk).

## 6. Model 03: Org Model Maintenance and Viewing

**Subject**: after a project, how the org model is updated, its metadata refreshed, and the result viewed on the map.

```mermaid
sequenceDiagram
    %% Stereotypes: Developer=actor | AIAssistant=boundary | ModelUpdate=control, MetadataRefresh=control, MapBuild=control | ProjectAnalysis=entity, OrgModel=entity, HierarchyMetadata=entity, HierarchyIndex=entity, OrgModelMapPage=entity
    participant Developer@{ "type": "actor", "label": "Developer" }

    box Org Model Maintenance
        participant AIAssistant@{ "type": "boundary", "label": "AI Assistant" }
        participant ModelUpdate@{ "type": "control", "label": "Org Model Update" }
        participant MetadataRefresh@{ "type": "control", "label": "Metadata Refresh" }
        participant MapBuild@{ "type": "control", "label": "Map Build" }
        participant ProjectAnalysis@{ "type": "entity", "label": "Project Analysis" }
        participant OrgModel@{ "type": "entity", "label": "Org Model" }
        participant HierarchyMetadata@{ "type": "entity", "label": "Hierarchy Metadata" }
        participant HierarchyIndex@{ "type": "entity", "label": "Hierarchy Index" }
        participant OrgModelMapPage@{ "type": "entity", "label": "Org Model Map Page" }
    end

    Developer->>AIAssistant: Update the org model from a project
    AIAssistant->>ModelUpdate: Apply accepted changes
    ModelUpdate->>ProjectAnalysis: Read domain alignment and integration plans
    ModelUpdate->>OrgModel: Update process, collaboration, domain model, vocabulary and test cases
    AIAssistant->>MetadataRefresh: Refresh the hierarchy metadata
    MetadataRefresh->>OrgModel: Read every model folder
    MetadataRefresh->>HierarchyMetadata: Write per-model metadata
    MetadataRefresh->>HierarchyIndex: Write the index
    AIAssistant->>MapBuild: Rebuild the map
    MapBuild->>HierarchyIndex: Read models and names
    MapBuild->>OrgModelMapPage: Write the single-file page
    AIAssistant-->>Developer: Page ready, with any warnings
    Developer->>OrgModelMapPage: Explore the updated model
```

Three controls, so one level (R-020). The controls are the same skills modeled in 01/06 (orgmodel-update) and 01/05/01 (hierarchy-management, org-model-map). Model 03 shows the maintenance cycle and links to those children for detail. It does not repeat their internals (inventory, finding F-6).

Classes: OrgModel and HierarchyMetadata are defined in model 01, which is not an ancestor of 03. So model 03 defines its own five classes in the same summary-and-pointer style as section 4, with OrgModel and HierarchyMetadata pointing to their model 01 definitions. ▶ The same choice as for the UI classes.

## Renaming Models 01 and 03

`build_metadata.py` keeps a process's name and id from its existing `hierarchy-metadata.json` and does not re-read the `main.md` heading. To rename a model (01 to "EDPS Skill Development Process", 03 to "Org Model Maintenance and Viewing"), T03 and T08 change the heading, delete that process's `hierarchy-metadata.json`, and run `build_metadata.py --index` to recreate it. This was tested on a scratch copy: model 03 got id `org-model-maintenance-and-viewing`.

Recreating the file drops the two hand-set `domain_class` mappings in model 01 (Report → Assessment, MetadataStore → HierarchyMetadata). Both participants go away under this design, and DD-002 makes such mappings unnecessary.

## 7. Relationships Across Models (R-040)

Each child's domain model relates its own artifacts to the artifacts it reads from other stages. The map then shows lines that join models:

| From (child) | Relationship | To (where defined) |
|---|---|---|
| 02 W5HAnalysis, ScopeAnalysis | analyse | RequirementsSet (top) |
| 03 DomainAlignment | compares with | OrgModel (top) |
| 04 EffortEstimate | estimates | TaskBreakdown (top) |
| 01 TaskFile | is generated from | TaskBreakdown (top) |
| 05/01 HierarchyMetadata | describes | OrgModel (top) |
| 05/02 UIModel | aggregates | DomainConcepts (top) |
| 05/03 ScreenInventory | is derived from | UIModel (05/02) |
| 06 IntegrationPlan | integrates | DomainConcepts (top) |
| 07 ComplianceReport | is a | CheckReport (top) |
| 08 SkillRegistry | lists | AIAgentSkill (top) |

That gives at least 10 cross-model relationships. The definition sets no number, so this stays an open question for you to judge at M6.

## 8. Test Cases

| Model | Cases carried over (inventory section 6) | New cases needed for |
|---|---|---|
| 01 top | none | each of the 8 process steps |
| 01/01 | tc-github-001 to 006 | the project record, planning-tracking and status-report steps |
| 01/02 | tc-merge-001 to 004 | sanitize, ingest, goals, W5H and scope steps |
| 01/03 | none | each step |
| 01/04 | none | each step |
| 01/05/01 | tc-diagram-001 to 008, tc-bv-001 to 014, tc-hierarchy-001 to 008, tc-docauto-001 to 004 | migration and map steps |
| 01/05/02, 01/05/03 | none | each step |
| 01/06 | tc-impact-001 to 003 | merge, top-requirements, change, integration and update steps |
| 01/07 | tc-compliance-001 to 006, tc-hv-001 to 004 | integration-testing steps |
| 01/08 | none | each step |
| 03 | none | each step |

Each case gets a file `test-cases/tc-[identifier]-[NNN].md`, and kept cases keep their ids.

## 9. Checks Against T02's Acceptance Criteria

- [x] Model 01's top diagram is drafted with exactly eight control participants, one per child (section 3)
- [x] Each child has a proposed boundary type with a reason (section 4, ▶ for review)
- [x] The depth rule is applied to each child: only 05 is decomposed, into 3 (section 4, DD-005)
- [x] Model 03's actors, boundary, controls and entities are drafted (section 6)
- [x] No participant names a person; external systems are boundaries (section 1, DD-003)

The two draft diagrams were checked on a scratch copy of the orgModel. `build_metadata.py --index` parsed both with no errors, and HX-6 (box boundaries) passes for model 01. `build_map_data.py` built 12 models on 3 levels, with the expected warnings for the classes not yet written (ProjectRecord, RequirementsSet, DomainConcepts, TaskBreakdown, CheckReport, and model 03's five). AIAgentSkill and OrgModel already match existing classes.

## For the M1 Review (▶)

1. **The tree** (section 2): eight children of 01 in this order, and three children under 05.
2. **Boundary type**: `software` for all 11 decomposed models.
3. **Classes defined elsewhere**: a summary class with a pointer, rather than a full copy, for the UI classes in 05/02 and 05/03 and for model 03's classes.
4. **DD-002 to DD-005**: artifacts as entities, AI Assistant as the entry boundary, shared classes at the top, more than 7 controls means decompose.
