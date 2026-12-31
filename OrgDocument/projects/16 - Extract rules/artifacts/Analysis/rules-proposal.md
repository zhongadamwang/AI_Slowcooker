# Rules Proposal — PRJ-16

**Generated**: 2026-12-30T00:00:00Z  
**Proposals**: 58 · **Not rules**: 5

Nothing here is in the orgModel until the owner accepts it and edps-orgmodel-update applies it.

## Model 01

### BR-001 A project record before analysis *(business rule, must)*
Every iteration project has a project record before any analysis starts.

**Applies to**: ProjectTracking, RequirementsProcessing (participants) · ProjectRecord (entity)  
**Source**: `OrgDocument/projects/10 - Building Skills Iteration 7/artifacts/Analysis/target-structure.md`, Section 3, Process, step 1: "Owner requests an improvement; the Developer starts an iteration project (C1)"
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-002 Owner approves the plan and signs off *(business rule, must)*
The Project Owner approves the plan before tasks start, and signs off before release; in solo mode the Developer may record this approval for themself.

**Applies to**: Planning, ProjectTracking (participants) · TaskBreakdown (entity)  
**Sources**:
- `OrgDocument/projects/10 - Building Skills Iteration 7/artifacts/Analysis/target-structure.md`, Section 3, Process, step 4: "Plan: tasks, estimates and schedule (C4); the owner approves the plan"
- `OrgDocument/projects/10 - Building Skills Iteration 7/artifacts/Analysis/target-structure.md`, Section 3, Process, step 7: "The owner reviews and signs off; the release is recorded (C1)"
- `.github/skills/edps-project-document-management/SKILL.md`, Workflow, collaboration mode: "`solo` allows documented assumptions and self-attestation"
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-003 Released only when its checks pass *(business rule, must)*
An AI agent skill is released only when its gate passes and the suite's checks pass.

**Applies to**: ComplianceValidation (participant) · AIAgentSkill (entity)  
**Sources**:
- `.github/skills/edps-workflow-orchestrator/SKILL.md`, What it does, item 4: "Run each skill's **completion gate** with `scripts/run_gate.py` before marking it complete"
- `.github/skills/edps-integration-testing/SKILL.md`, Running the suite
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-004 Work belongs to its iteration's project record *(entity constraint, must)*
Every requirement set, task breakdown and check belongs to the project record of the iteration that made it.

**Applies to**: ProjectRecord, RequirementsSet, TaskBreakdown (entities)  
**Source**: `OrgDocument/projects/10 - Building Skills Iteration 7/artifacts/Analysis/target-structure.md`, Section 3, Model 01: process and top-level classes
**Add**: Migrated from the domain model's Business Rules section; restated: the old wording ("traces back to the project record") was vague; owner decision 1 in the classification

### BR-005 Org model changed only by model integration *(business rule, must)*
Changes to the org model are made only through the Process, Change and Model Integration stage.

**Applies to**: ChangeIntegration (participant) · OrgModel (entity)  
**Source**: `.github/skills/edps-orgmodel-update/SKILL.md`, Intent: "This is the only skill that writes organizational model documents from project analysis."
**Add**: Migrated from the domain model's Business Rules section, as written

## Model 01/01

### BR-006 main.md in every folder and a registry row *(entity constraint, must)*
Every project has a main.md in every folder it creates, and a registry row in projects.md.

**Applies to**: ProjectSetup (participant) · ProjectRecord (entity)  
**Sources**:
- `.github/skills/edps-project-document-management/SKILL.md`, main.md Directory Documentation Rules: "every directory created or managed by this skill must contain a `main.md` that describes the directory and its contents"
- `.github/skills/edps-project-document-management/SKILL.md`, Project registry: "Add row to `OrgDocument/projects/projects.md`"
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-007 Complete only when criteria are met *(entity constraint, must)*
A task is marked complete only when its acceptance criteria are met.

**Applies to**: PlanningTracking (participant) · TaskFile (entity)  
**Source**: `.github/skills/edps-project-planning-tracking/SKILL.md`, Tracking progress: "Mark a task completed only when its acceptance criteria are met."
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-008 Report figures come from project documents *(entity constraint, must)*
Every figure in a status report comes from a project document, which the report names; a figure no document records is left out, never estimated.

**Applies to**: StatusReporting (participant) · StatusReport (entity)  
**Source**: `.github/skills/edps-project-status-reporting/SKILL.md`, Rules: "Every figure comes from a project document; cite which one."
**Add**: Migrated from the domain model's Business Rules section; restated: the old wording said figures come "from a plan-* output"; the skill says from any project document, which the report names

### BR-009 Collaboration mode never inferred *(entity constraint, must)*
A project's collaboration mode is never inferred: missing means traditional.

**Applies to**: ProjectSetup (participant) · ProjectRecord (entity)  
**Source**: `.github/skills/edps-project-document-management/SKILL.md`, Rules, rule 8: "**Never infer `collaboration_mode`**: If `project-metadata.json` lacks the field, treat the project as `traditional`."
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-010 Credentials never committed *(business rule, must)*
GitHub credentials stay in the local credentials file and are never committed.

**Applies to**: IssueCreateUpdate, IssueSync (participants)  
**Source**: `.github/skills/edps-github-issue-create-update/SKILL.md`, Inputs, Credentials: "Never put a token in a task file, a command line that gets logged, or a commit."
**Add**: Migrated from the domain model's Business Rules section, as written

## Model 01/02

### BR-011 Requirement IDs are permanent *(entity constraint, must)*
Requirement IDs are permanent: a re-ingest keeps them, and a removed ID is never reused.

**Applies to**: Ingest (participant) · Requirement (entity)  
**Source**: `.github/skills/edps-requirements-ingest/SKILL.md`, Re-ingesting: "Never reuse the number of a removed requirement."
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-012 Nothing invented *(business rule, must)*
No requirement, target or KPI is invented; what the sources leave open becomes an open question.

**Applies to**: Ingest, GoalsExtraction (participants)  
**Source**: `.github/skills/edps-goals-extract/SKILL.md`, Rules: "Do not invent targets."
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-013 Goals cite requirements *(business rule, must)*
Every goal, criterion and KPI cites at least one requirement.

**Applies to**: GoalsExtraction (participant)  
**Source**: `.github/skills/edps-goals-extract/SKILL.md`, Output format: source_refs on every criterion, KPI and constraint
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-014 Sanitize mixed sources first *(business rule, should)*
A source that mixes business needs with implementation detail should be sanitized before ingestion.

**Applies to**: Sanitize, Ingest (participants) · SourceMaterial, SanitizedRequirements (entities)  
**Sources**:
- `.github/skills/edps-workflow-orchestrator/SKILL.md`, Skill Catalogue, S00 and S01: "optional pre-step before S01"
- `.github/skills/edps-workflow-orchestrator/SKILL.md`, Skill Catalogue, S01: "use S00 output when source is mixed-perspective"
**Add**: Migrated from the domain model's Business Rules section; restated: must became should; the orchestrator treats sanitizing as an optional pre-step (owner decision 2)

## Model 01/03

### BR-015 Concepts cite their requirements *(entity constraint, must)*
Every concept, entity and relationship cites the requirements it came from.

**Applies to**: ConceptExtraction (participant) · DomainConcepts (entity)  
**Source**: `.github/skills/edps-domain-extractconcepts/SKILL.md`, Description: "grouped by domain area and traced to requirement IDs"
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-016 Use the organization's term *(business rule, must)*
A concept that matches an existing one uses the organization's term.

**Applies to**: EntityAlignment (participant) · DomainAlignment (entity)  
**Source**: `.github/skills/edps-domain-alignentities/SKILL.md`, Description: "map each entity, operation, term, and relationship to an existing one where it matches"
**Add**: Migrated from the domain model's Business Rules section, as written

## Model 01/04

### BR-017 Every requirement covered by a task *(entity constraint, must)*
Every in-scope requirement is covered by at least one task.

**Applies to**: TaskDerivation (participant) · TaskBreakdown (entity)  
**Source**: `.github/skills/edps-plan-derivetasks/SKILL.md`, Workflow, coverage: "Every in-scope requirement is covered by at least one task's `source_requirements`"
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-018 Acceptance criteria are testable *(entity constraint, must)*
Every acceptance criterion is testable.

**Applies to**: TaskDerivation (participant) · TaskBreakdown (entity)  
**Source**: `.github/skills/edps-plan-derivetasks/SKILL.md`, Quality checks: "Every acceptance criterion is testable."
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-019 Estimates without history are labelled *(entity constraint, must)*
Estimates made without historical data are labelled as such and given a wider interval.

**Applies to**: EffortEstimation (participant) · EffortEstimate (entity)  
**Source**: Unknown: Searched edps-plan-estimateeffort/SKILL.md, which names historical data as an optional input but does not state this rule, and PRJ-10's target structure; first written in 01/04's domain model by PRJ-10. Kept as the planning practice it records (owner decision 4).
**Add**: Migrated from the domain model's Business Rules section, as written; no source found (owner decision 4)

### BR-020 Dates follow from a start date *(entity constraint, must)*
Every date follows from a stated start date, or the calendar is marked uncommitted.

**Applies to**: ScheduleBuilding (participant) · ProjectSchedule (entity)  
**Source**: `.github/skills/edps-plan-buildschedule/SKILL.md`, Inputs: "mark the calendar as uncommitted. Do not invent dates."
**Add**: Migrated from the domain model's Business Rules section, as written

## Model 01/05

### BR-021 Process models first *(business rule, must)*
Process models come before boundary models, and boundary models before prototypes.

**Applies to**: ProcessModeling, UseCaseUIModeling, UIPrototyping (participants)  
**Sources**:
- `.github/skills/edps-workflow-orchestrator/SKILL.md`, Skill Catalogue, S32: "S09, S10 *(boundary_type declared)*"
- `.github/skills/edps-workflow-orchestrator/SKILL.md`, Skill Catalogue, S33: "S40 *(UI Model)*, S01"
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-022 Only aligned software boundaries are prototyped *(business rule, must)*
Only a software boundary with an aligned UI model is prototyped.

**Applies to**: UIPrototyping (participant) · UIModel (entity)  
**Sources**:
- `.github/skills/edps-workflow-orchestrator/SKILL.md`, Skill Catalogue, S33: "S40 *(UI Model)*, S01"
- `.github/skills/edps-model-validatealignment/references/cross-model-alignment-contract.md`, Section 2.2, UI Applicability Rule
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-023 Map rebuilt after models change *(business rule, must)*
The org model map is rebuilt after models change.

**Applies to**: ProcessModeling (participant) · OrgModel (entity)  
**Source**: `.github/skills/edps-orgmodel-update/SKILL.md`, EDPS-Hierarchy Guard, step 5: "**Rebuild the model navigation pages** in the same step"
**Add**: Migrated from the domain model's Business Rules section, as written

## Model 01/05/01

### BR-024 Only controls are decomposed *(business rule, must)*
Only a control participant may be decomposed (VR-3).

**Applies to**: HierarchyManagement (participant) · CollaborationDiagram (entity)  
**Source**: `.github/skills/edps-diagram-generatecollaboration/SKILL.md`, Hierarchical collaboration diagrams: "only control-type participants may become sub-processes"
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-025 One actor sends into a boundary *(entity constraint, must)*
Exactly one external actor sends into a boundary (VR-1), and its first message lands on a boundary participant (VR-2).

**Applies to**: DiagramGeneration (participant) · CollaborationDiagram (entity)  
**Source**: `.github/skills/edps-diagram-generatecollaboration/SKILL.md`, Boundary validation rules, VR-1 Single External Interface and VR-2 Boundary-First Reception
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-026 Participants share one concern *(entity constraint, should)*
A boundary's participants should share one concern (VR-4).

**Applies to**: DiagramGeneration (participant) · CollaborationDiagram (entity)  
**Source**: `.github/skills/edps-diagram-generatecollaboration/SKILL.md`, Boundary validation rules, VR-4 (a warning)
**Add**: Migrated from the domain model's Business Rules section, as written; should, because VR-4 is a warning

### BR-027 Folders named by number *(entity constraint, must)*
Folders are named by number only; a model's name comes from its main.md heading.

**Applies to**: HierarchyManagement (participant) · ModelFolder (entity)  
**Sources**:
- `.github/skills/edps-hierarchy-management/SKILL.md`, Folder naming: "Process folders (`orgModel/[NN]`) and sub-model folders (`[NN]`) are named by their two-digit number only"
- `.github/skills/edps-hierarchy-management/SKILL.md`, Folder naming: "A model's name lives in the first heading of its `main.md` (`# [NN] - [Name]`)"
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-028 Filled documents not overwritten *(business rule, must)*
A filled document is never overwritten by a stub generator without confirmation.

**Applies to**: DocumentationAutomation (participant) · ModelFolder (entity)  
**Source**: `.github/skills/edps-documentation-automation/SKILL.md`, 2b. Content Guard Pre-Check: "[filename] already contains generated content. Overwrite? (y/N)"
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-029 Metadata refreshed before the map *(business rule, must)*
The metadata is refreshed before the map is built.

**Applies to**: HierarchyManagement, OrgModelMapBuild (participants) · HierarchyMetadata, OrgModelMapPage (entities)  
**Source**: `.github/skills/edps-org-model-map/SKILL.md`, Inputs: "Refresh them first when the orgModel has changed"
**Add**: Migrated from the domain model's Business Rules section, as written

## Model 01/05/02

### BR-030 Boundary type declared first *(business rule, must)*
A boundary's type must be declared before any use-case or UI model is made.

**Applies to**: UseCaseModeling, UIModeling (participants) · ModelFolder (entity)  
**Sources**:
- `.github/skills/edps-usecase-generatemodel/SKILL.md`, Step 0, Verify the boundary is ready: "If it reads `unknown` or is absent entirely, **stop** and surface the clarification question from the contract (Section 2.1) rather than guessing or defaulting."
- `.github/skills/edps-model-validatealignment/references/cross-model-alignment-contract.md`, Section 2.1, Explicit Declaration, Never Inferred
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-031 UI models only for software boundaries *(entity constraint, must)*
Only a software boundary gets a UI model.

**Applies to**: UIModeling (participant) · UIModel (entity)  
**Source**: `.github/skills/edps-model-validatealignment/references/cross-model-alignment-contract.md`, Section 2.2, UI Applicability Rule
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-032 Use cases trace to requirements *(entity constraint, should)*
Every use case should trace to at least one requirement.

**Applies to**: UseCaseModeling (participant) · UseCaseModel (entity)  
**Source**: `.github/skills/edps-usecase-generatemodel/SKILL.md`, Step 2: "A use case with no supporting `requirement_refs` is a signal to reconsider whether it's actually needed"
**Add**: Migrated from the domain model's Business Rules section; restated: must became should; the skill calls a use case without requirements a signal to reconsider (owner decision 5)

### BR-033 UI entries use the boundary's or shared classes *(entity constraint, must)*
A UI model entry refers only to entities of its own boundary's domain model or classes shared with the whole process.

**Applies to**: UIModeling (participant) · UIModel (entity)  
**Sources**:
- `.github/skills/edps-model-validatealignment/references/cross-model-alignment-contract.md`, Section 1.1, Scoped Entity Reference
- `.github/skills/edps-model-validatealignment/references/cross-model-alignment-contract.md`, Section 6, Compatibility Notes for edps-ui-generatemodel
**Add**: Migrated from the domain model's Business Rules section; restated: the old wording forbade the classes shared with the whole process, which the contract allows (owner decision 6)

### BR-034 Rounds end with an alignment check *(business rule, must)*
Every modeling round ends with an alignment check.

**Applies to**: AlignmentValidation (participant) · AlignmentReport (entity)  
**Source**: `.github/skills/edps-model-validatealignment/references/cross-model-alignment-contract.md`, Section 4.4, Non-Bypassable Alignment Completion
**Add**: Migrated from the domain model's Business Rules section, as written

## Model 01/05/03

### BR-035 Screens trace through the UI model *(entity constraint, must)*
A screen never refers to a domain entity directly; it traces to a UI model entry.

**Applies to**: InventoryGeneration (participant) · ScreenInventory, UIModel (entities)  
**Sources**:
- `.github/skills/edps-model-validatealignment/references/cross-model-alignment-contract.md`, Purpose and Scope: "It **preserves** every screen's singular `ui_model_ref` (never a direct domain-entity reference)"
- `OrgDocument/orgModel/02/domain-model.md`, Business Rules, rule 1 "No Direct Domain Reference" (before this migration)
**Add**: Migrated from the domain model's Business Rules section, as written; 02's copy of this rule is left out (owner decision 7)

### BR-036 Mockups open without a build step *(entity constraint, must)*
Mockups are standalone HTML, CSS and JavaScript that open without a build step.

**Applies to**: MockupGeneration (participant) · InteractiveMockup (entity)  
**Source**: `.github/skills/edps-screen-generatemockup/SKILL.md`, Intent: "every generated mockup must open directly via `file://`, with zero build step, zero package manager, and zero local server"
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-037 Regenerate, don't flag *(business rule, must)*
When a UI model entry changes, the dependent screens are regenerated with a changelog entry, not just flagged.

**Applies to**: InventoryGeneration, LayoutGeneration, MockupGeneration (participants) · UIModel (entity)  
**Sources**:
- PRJ-06 R-629a, `OrgDocument/projects/06 - Building UI Prototype skills/artifacts/Analysis/requirements.md`: "all screens/mockups whose UI Model entry changed must be **regenerated**, not merely flagged as stale"
- PRJ-06 D-11, `OrgDocument/projects/06 - Building UI Prototype skills/artifacts/Analysis/requirements.md`
**Add**: Migrated from the domain model's Business Rules section, as written; 02's copy is left out (owner decision 7). The classification found no source in the skills; T10 found it in the UI prototype project's requirements

### BR-038 Flows match the mockup *(entity constraint, must)*
The interaction flows and the mockup's real transitions must match.

**Applies to**: FlowGeneration (participant) · InteractionFlow, InteractiveMockup (entities)  
**Source**: `.github/skills/edps-screen-generateflow/SKILL.md`, Verification: "must match a working link; local-state transitions must match exercised behavior."
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-039 Feedback recorded and routed *(business rule, must)*
All feedback is recorded and routed to change management; in solo mode it is marked role-played.

**Applies to**: FeedbackDiscussion (participant) · FeedbackItem (entity)  
**Sources**:
- `.github/skills/edps-screen-discussfeedback/SKILL.md`, Purpose: "capture stakeholder feedback, and route it directly into `edps-change-management`'s existing change-document workflow"
- `.github/skills/edps-screen-discussfeedback/SKILL.md`, Intent: "the developer may role-play the relevant stakeholder perspective, with assumptions documented inline"
**Add**: Migrated from the domain model's Business Rules section, as written

## Model 01/06

### BR-040 Only Org Model Update writes the orgModel *(business rule, must)*
Only the Org Model Update step writes to the orgModel; the other steps produce plans.

**Applies to**: OrgModelUpdate (participant) · OrgModel (entity)  
**Source**: `.github/skills/edps-orgmodel-update/SKILL.md`, Intent: "This is the only skill that writes organizational model documents from project analysis."
**Add**: Migrated from the domain model's Business Rules section; restated: made usable on its own, naming the step and what the other steps produce

### BR-041 No plan applied before acceptance *(business rule, must)*
No plan is applied to the orgModel before it is accepted: by the process owner, or in solo mode by the developer, stated explicitly.

**Applies to**: OrgModelUpdate (participant) · OrgModelUpdatePlan, IntegrationPlan, ProcessMergePlan (entities)  
**Source**: `.github/skills/edps-orgmodel-update/SKILL.md`, Intent: "apply a plan only once it is accepted (in `traditional` collaboration mode by the process owner; in `solo` mode by the developer, stated explicitly)"
**Add**: Migrated from the domain model's Business Rules section; restated: the old wording said "before the Project Owner accepts it"; the skill says the process owner, or the developer in solo mode

### BR-042 Impact analysis previews first *(business rule, must)*
Impact analysis first runs without changing anything; repairs are made only after the user confirms them.

**Applies to**: ImpactAnalysis (participant) · ImpactReport (entity)  
**Sources**:
- `.github/skills/edps-change-impact-analysis/SKILL.md`, Step 5, What-If vs Apply Mode: "Generate reports (Step 6) without modifying any files."
- `.github/skills/edps-change-impact-analysis/SKILL.md`, Step 5, Apply Mode: "Apply the following safe navigational fixes **only** after user confirmation."
**Add**: Migrated from the domain model's Business Rules section; restated: the old wording ("runs in what-if mode before any repair") was stronger than the skill: what-if is the default, and fixes wait for the user's confirmation

### BR-043 Critical risk reported as high with a flag *(entity constraint, must)*
A CRITICAL risk is reported as HIGH with the critical flag set.

**Applies to**: ImpactReport (entity)  
**Source**: `.github/skills/edps-change-impact-analysis/SKILL.md`, Risk levels table: "capped at High with `critical_flag: true` to preserve visibility"
**Add**: Migrated from the domain model's Business Rules section; restated: made usable on its own

### BR-044 Change records keep their IDs *(entity constraint, must)*
A change record keeps its ID, and a rejected change stays recorded.

**Applies to**: ChangeRecord (entity) · ChangeRecord: Proposed --> Rejected (transition)  
**Sources**:
- `.github/skills/edps-change-management/SKILL.md`, Change ID Management: "Verify ID uniqueness before document creation"
- Unknown: For the rejected change: searched edps-change-management/SKILL.md and PRJ-10's target structure; first written in 01/06's domain model by PRJ-10 (owner decision 9).
**Add**: Migrated from the domain model's Business Rules section, as written; half without a source (owner decision 9)

## Model 01/07

### BR-045 Blocked when the hierarchy is invalid *(business rule, must)*
Groups B and C are BLOCKED when the hierarchy is INVALID.

**Applies to**: ComplianceCheck (participant) · ComplianceReport (entity)  
**Source**: `.github/skills/edps-compliance/SKILL.md`, Pre-condition and status values: "edps-hierarchy-validation has not been run or did not achieve VALID/MOSTLY_VALID on the same target scope"
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-046 Auto-fix never repairs structure *(business rule, must)*
Auto-fix repairs only metadata and navigation links, never structural errors.

**Applies to**: HierarchyValidationCheck (participant) · HierarchyValidationReport (entity)  
**Source**: `.github/skills/edps-hierarchy-validation/SKILL.md`, Step 6: "Fixes for structural ERROR-severity rules (HV-*, HN-1/2/3/5) are **not** auto-applied — they require human review."
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-047 Failures name their rule and fix *(entity constraint, must)*
Every failure in a check report names its rule and the skill that fixes it.

**Applies to**: HierarchyValidationReport, ComplianceReport (entities)  
**Sources**:
- `.github/skills/edps-compliance/SKILL.md`, Report, remediation guidance
- `.github/skills/edps-hierarchy-validation/SKILL.md`, Step 6: "Report them with explicit remediation instructions instead."
**Add**: Migrated from the domain model's Business Rules section; restated: made usable on its own, for both reports

### BR-048 Boundary rules are not re-implemented *(business rule, must)*
The compliance check uses the boundary validation of model 05/01 and does not re-implement the boundary rules.

**Applies to**: ComplianceCheck (participant)  
**Source**: `.github/skills/edps-diagram-generatecollaboration/SKILL.md`, Overview: "Other skills (`edps-compliance`, `edps-hierarchy-management`, `edps-migration-tools`) apply these rules by reference; they do not restate them."
**Add**: Migrated from the domain model's Business Rules section; restated: made usable on its own, naming the model that owns the boundary rules

## Model 01/08

### BR-049 Complete only when the gate passes *(business rule, must)*
A skill is marked complete only when its completion gate passes; the skills that need it wait.

**Applies to**: WorkflowOrchestration (participant) · ProjectState (entity)  
**Sources**:
- `.github/skills/edps-workflow-orchestrator/SKILL.md`, What it does, item 4: "Run each skill's **completion gate** with `scripts/run_gate.py` before marking it complete"
- `.github/skills/edps-workflow-orchestrator/SKILL.md`, DAG Prerequisite Engine, states: "One or more prerequisites are not yet `completed`"
**Add**: Migrated from the domain model's Business Rules section; restated: the old wording ("stops at the first gate that fails") was stronger than the orchestrator (owner decision 10)

### BR-050 Every skill has a gate and a catalogue row *(entity constraint, must)*
Every skill has a completion gate and is listed in the catalogue.

**Applies to**: SkillCreation (participant) · AIAgentSkill, SkillRegistry (entities)  
**Source**: `.github/skills/edps-workflow-orchestrator/SKILL.md`, Skill Catalogue: "This catalogue is the source of truth for skill IDs (each skill's `gate.json` `skill_id` must match it)"
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-051 Completed skills not re-run *(business rule, must)*
A resumed workflow never re-runs a completed skill.

**Applies to**: WorkflowOrchestration (participant) · ProjectState (entity)  
**Source**: `.github/skills/edps-workflow-orchestrator/SKILL.md`, DAG Prerequisite Engine, resolution algorithm: "if skill.state in [completed, skipped]:"
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-052 Recommendations say why *(business rule, must)*
Recommendations say why, citing what the project already has.

**Applies to**: SkillNavigation (participant)  
**Source**: `.github/skills/edps-skill-navigator/SKILL.md`, Workflow: "the target skill and why it fits"
**Add**: Migrated from the domain model's Business Rules section, as written

## Model 02

### BR-053 One base UI model *(entity constraint, must)*
Every project has exactly one base UI model; derived models are filtered or adapted views of it, never written on their own.

**Applies to**: UIModel (entity)  
**Sources**:
- PRJ-06 R-630, `OrgDocument/projects/06 - Building UI Prototype skills/artifacts/Analysis/requirements.md`: "Every project must have exactly one **base UI Model**"
- PRJ-06 R-631, `OrgDocument/projects/06 - Building UI Prototype skills/artifacts/Analysis/requirements.md`: "each one a filtered/adapted view of the base UI Model (R-630) rather than an independently authored model"
- `.github/skills/edps-ui-generatemodel/SKILL.md`, Rules: "Keep exactly one `base` UIModel per boundary."
**Add**: Migrated from the domain model's Business Rules section; restated: plain wording for "Single Base Model"

### BR-054 Strict conformance once a design is imported *(entity constraint, must)*
A component inventory evolves freely until a design specification is imported; from then on it must reuse exactly what the specification shows.

**Applies to**: ComponentInventory, DesignSpecification (entities)  
**Sources**:
- PRJ-06 R-604, `OrgDocument/projects/06 - Building UI Prototype skills/artifacts/Analysis/requirements.md`: "When an import **is** present, component conventions instead follow R-616's strict-conformance rule"
- PRJ-06 D-8, `OrgDocument/projects/06 - Building UI Prototype skills/artifacts/Analysis/requirements.md`
**Add**: Migrated from the domain model's Business Rules section; restated: plain wording for "Conditional Conformance"

## Model 03

### BR-055 Only accepted changes applied *(business rule, must)*
Only accepted changes are applied to the org model.

**Applies to**: ModelUpdate (participant) · OrgModel (entity)  
**Source**: `.github/skills/edps-orgmodel-update/SKILL.md`, Intent: "apply a plan only once it is accepted (in `traditional` collaboration mode by the process owner; in `solo` mode by the developer, stated explicitly)"
**Add**: Migrated from the domain model's Business Rules section; restated: made usable on its own, naming the org model

### BR-056 Metadata refreshed after every change *(business rule, must)*
The metadata is refreshed after every change to the model documents, and before the map is built.

**Applies to**: MetadataRefresh, MapBuild (participants) · HierarchyMetadata (entity)  
**Sources**:
- `.github/skills/edps-orgmodel-update/SKILL.md`, EDPS-Hierarchy Guard, step 5: "**Refresh the hierarchy metadata**"
- `.github/skills/edps-org-model-map/SKILL.md`, Inputs: "Refresh them first when the orgModel has changed"
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-057 Rename by rebuilding the metadata *(entity constraint, must)*
A model's name comes from its main.md heading; to rename it, remove and rebuild its metadata file.

**Applies to**: HierarchyMetadata (entity)  
**Sources**:
- `OrgDocument/projects/10 - Building Skills Iteration 7/artifacts/Analysis/target-structure.md`, Renaming Models 01 and 03: "`build_metadata.py` keeps a process's name and id from its existing `hierarchy-metadata.json` and does not re-read the `main.md` heading."
- `.github/skills/edps-hierarchy-management/SKILL.md`, Folder naming: "A model's name lives in the first heading of its `main.md` (`# [NN] - [Name]`)"
**Add**: Migrated from the domain model's Business Rules section, as written

### BR-058 The map is rebuilt, not edited *(entity constraint, must)*
The map is rebuilt, never edited by hand.

**Applies to**: MapBuild (participant) · OrgModelMapPage (entity)  
**Source**: `.github/skills/edps-org-model-map/SKILL.md`, Build the page: "After any orgModel edit, this is the whole update step:"
**Add**: Migrated from the domain model's Business Rules section, as written

## Not Rules

| Statement | Why not | Source |
|---|---|---|
| 01/03 #2: This stage never edits the org model. | Covered by BR-005 in 01, which governs every model below it (owner decision 3) | `OrgDocument/projects/16 - Extract rules/artifacts/Analysis/rule-classification.md`, the statement's model |
| 02 #1: No Direct Domain Reference | Duplicate of BR-035 in 01/05/03, where the screens are made (owner decision 7) | `OrgDocument/projects/16 - Extract rules/artifacts/Analysis/rule-classification.md`, the statement's model |
| 02 #3: Regenerate, Don't Flag | Duplicate of BR-037 in 01/05/03 (owner decision 7) | `OrgDocument/projects/16 - Extract rules/artifacts/Analysis/rule-classification.md`, the statement's model |
| 02 #5: No Target Framework Assumption | A design decision about how 02's model was built; mockups' portability is BR-036 (owner decision 8) | `OrgDocument/projects/16 - Extract rules/artifacts/Analysis/rule-classification.md`, the statement's model |
| 02 #6: Gate/Mode Reuse | A design decision about how 02's model was built, not a rule of the process (owner decision 8) | `OrgDocument/projects/16 - Extract rules/artifacts/Analysis/rule-classification.md`, the statement's model |
