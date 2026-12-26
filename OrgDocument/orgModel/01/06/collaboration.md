<!-- Identifier: C-06 -->

# 06 - Process, Change and Model Integration Boundary — Level 1

**Parent Process**: [01 - EDPS Skill Development Process](../collaboration.md)
**Hierarchy Level**: 1
**Decomposed From**: `ChangeIntegration` (01 - EDPS Skill Development Process)
**Diagram Status**: Generated 2026-12-13 (PRJ-10 T05)
**Source Requirements**: PRJ-10 R-014 to R-019, R-025 to R-028; [target structure](../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md) section 4

## Participants

- **Developer** (actor): Runs the iteration project and asks for this work through Process, Change and Model Integration.
- **Process, Change and Model Integration** (actor): The parent skill group in [01](../collaboration.md). It passes the Developer's requests to the AI Assistant and the results back (edps-hierarchy-validation HV-2; PRJ-10 DD-008).
- **Project Owner** (actor): Approves or rejects changes, through the Developer.
- **AI Assistant** (boundary): The role that runs the skills for the Developer (DD-003).
- **Change Recording** (control): `edps-change-management`: records and classifies a change.
- **Impact Analysis** (control): `edps-change-impact-analysis`: traces a change through the hierarchy.
- **Process Merge Planning** (control): `edps-process-merge`: plans where new processes fit.
- **Top Requirements Update** (control): `edps-process-findtopandupdate`: finds top-level requirements and proposes model updates.
- **Integration Planning** (control): `edps-model-integration`: plans how concepts integrate into the models.
- **Org Model Update** (control): `edps-orgmodel-update`: applies accepted changes to the model documents.
- **Domain Concepts** (entity): The project's concepts, alignment and proposals.
- **Change Record** (entity): A change document in `artifacts/Changes/`.
- **Impact Report** (entity): `change-impact-report.json/.md`.
- **Process Merge Plan** (entity): The edps-process-merge output.
- **Org Model Update Plan** (entity): `orgmodel-update-plan.md`.
- **Integration Plan** (entity): `model-integration.json/.md`.
- **Org Model** (entity): The organization's model documents.

## Interaction Diagram

```mermaid
sequenceDiagram
    %% Stereotypes: Developer=actor, ProjectOwner=actor, ChangeIntegration=actor | AIAssistant=boundary | ChangeRecording=control, ImpactAnalysis=control, ProcessMergePlanning=control, TopRequirementsUpdate=control, IntegrationPlanning=control, OrgModelUpdate=control | DomainConcepts=entity, ChangeRecord=entity, ImpactReport=entity, ProcessMergePlan=entity, OrgModelUpdatePlan=entity, IntegrationPlan=entity, OrgModel=entity
    participant Developer@{ "type": "actor", "label": "Developer" }
    participant ProjectOwner@{ "type": "actor", "label": "Project Owner" }
    participant ChangeIntegration@{ "type": "actor", "label": "Process, Change and Model Integration" }

    box Process, Change and Model Integration
        participant AIAssistant@{ "type": "boundary", "label": "AI Assistant" }
        participant ChangeRecording@{ "type": "control", "label": "Change Recording" }
        %% Disposition: ChangeRecording → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant ImpactAnalysis@{ "type": "control", "label": "Impact Analysis" }
        %% Disposition: ImpactAnalysis → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant ProcessMergePlanning@{ "type": "control", "label": "Process Merge Planning" }
        %% Disposition: ProcessMergePlanning → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant TopRequirementsUpdate@{ "type": "control", "label": "Top Requirements Update" }
        %% Disposition: TopRequirementsUpdate → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant IntegrationPlanning@{ "type": "control", "label": "Integration Planning" }
        %% Disposition: IntegrationPlanning → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant OrgModelUpdate@{ "type": "control", "label": "Org Model Update" }
        %% Disposition: OrgModelUpdate → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant DomainConcepts@{ "type": "entity", "label": "Domain Concepts" }
        participant ChangeRecord@{ "type": "entity", "label": "Change Record" }
        participant ImpactReport@{ "type": "entity", "label": "Impact Report" }
        participant ProcessMergePlan@{ "type": "entity", "label": "Process Merge Plan" }
        participant OrgModelUpdatePlan@{ "type": "entity", "label": "Org Model Update Plan" }
        participant IntegrationPlan@{ "type": "entity", "label": "Integration Plan" }
        participant OrgModel@{ "type": "entity", "label": "Org Model" }
    end

    Developer->>ChangeIntegration: Record a change
    ChangeIntegration->>AIAssistant: Record a change
    AIAssistant->>ChangeRecording: Classify and record it
    ChangeRecording->>ChangeRecord: Write the change record
    AIAssistant->>ImpactAnalysis: Trace the impact
    ImpactAnalysis->>OrgModel: Read the affected levels
    ImpactAnalysis->>ImpactReport: Write risk and affected artifacts
    AIAssistant-->>ChangeIntegration: Change and impact ready
    ChangeIntegration-->>Developer: Change and impact ready
    Developer->>ProjectOwner: Ask for a decision
    ProjectOwner-->>Developer: Accept or reject
    Developer->>ChangeIntegration: Record the decision
    ChangeIntegration->>AIAssistant: Record the decision
    AIAssistant->>ChangeRecording: Record the decision
    ChangeRecording->>ChangeRecord: Record the decision
    Developer->>ChangeIntegration: Integrate the accepted changes
    ChangeIntegration->>AIAssistant: Integrate the accepted changes
    AIAssistant->>ProcessMergePlanning: Plan where new processes fit
    ProcessMergePlanning->>DomainConcepts: Read new process entities
    ProcessMergePlanning->>ProcessMergePlan: Write the merge plan
    AIAssistant->>TopRequirementsUpdate: Find top-level requirements
    TopRequirementsUpdate->>OrgModelUpdatePlan: Write the update plan
    AIAssistant->>IntegrationPlanning: Plan concept integration
    IntegrationPlanning->>DomainConcepts: Read alignment and proposals
    IntegrationPlanning->>IntegrationPlan: Write the integration plan
    AIAssistant->>OrgModelUpdate: Apply the accepted plans
    OrgModelUpdate->>IntegrationPlan: Read accepted items
    OrgModelUpdate->>OrgModel: Update model documents
    OrgModelUpdate->>ChangeRecord: Mark implemented
    AIAssistant-->>ChangeIntegration: Org model updated
    ChangeIntegration-->>Developer: Org model updated
```

## Key Interactions

- The Developer's requests reach this level through **Process, Change and Model Integration**, the parent skill group, which hands them to the AI Assistant (HV-2).
- Nothing reaches the org model without the Project Owner's decision, relayed by the Developer.
- The four planning skills only write plans; **Org Model Update** is the only writer to `OrgDocument/orgModel`.
- **Impact Analysis** runs in what-if mode first; apply mode only repairs navigation links.
