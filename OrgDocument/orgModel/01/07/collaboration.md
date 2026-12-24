<!-- Identifier: C-07 -->

# 07 - Compliance and Validation Boundary — Level 1

**Parent Process**: [01 - EDPS Skill Development Process](../collaboration.md)
**Hierarchy Level**: 1
**Decomposed From**: `ComplianceValidation` (01 - EDPS Skill Development Process)
**Diagram Status**: Generated 2026-12-13 (PRJ-10 T05)
**Source Requirements**: PRJ-10 R-014 to R-019, R-025 to R-028; [target structure](../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md) section 4

## Participants

- **Developer** (actor): Runs the iteration project and asks for this work through Compliance and Validation.
- **Compliance and Validation** (actor): The parent skill group in [01](../collaboration.md). It passes the Developer's requests to the AI Assistant and the results back (edps-hierarchy-validation HV-2; PRJ-10 DD-008).
- **AI Assistant** (boundary): The role that runs the skills for the Developer (DD-003).
- **Hierarchy Validation Check** (control): `edps-hierarchy-validation`: checks types, cross-references and naming across levels.
- **Compliance Check** (control): `edps-compliance`: scores compliance in groups A, B and C.
- **Suite Testing** (control): `edps-integration-testing`: runs the suite's executable checks.
- **Org Model** (entity): The model tree being checked.
- **AI Agent Skill** (entity): The skills whose checks are run.
- **Hierarchy Validation Report** (entity): The HV, HX and HN results.
- **Compliance Report** (entity): `edps-compliance-report.json/.md`.
- **Integration Test Report** (entity): `integration-test-report.md` and `integration-test-results.json`.

## Interaction Diagram

```mermaid
sequenceDiagram
    %% Stereotypes: Developer=actor, ComplianceValidation=actor | AIAssistant=boundary | HierarchyValidationCheck=control, ComplianceCheck=control, SuiteTesting=control | OrgModel=entity, AIAgentSkill=entity, HierarchyValidationReport=entity, ComplianceReport=entity, IntegrationTestReport=entity
    participant Developer@{ "type": "actor", "label": "Developer" }
    participant ComplianceValidation@{ "type": "actor", "label": "Compliance and Validation" }

    box Compliance and Validation
        participant AIAssistant@{ "type": "boundary", "label": "AI Assistant" }
        participant HierarchyValidationCheck@{ "type": "control", "label": "Hierarchy Validation Check" }
        %% Disposition: HierarchyValidationCheck → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant ComplianceCheck@{ "type": "control", "label": "Compliance Check" }
        %% Disposition: ComplianceCheck → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant SuiteTesting@{ "type": "control", "label": "Suite Testing" }
        %% Disposition: SuiteTesting → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant OrgModel@{ "type": "entity", "label": "Org Model" }
        participant AIAgentSkill@{ "type": "entity", "label": "AI Agent Skill" }
        participant HierarchyValidationReport@{ "type": "entity", "label": "Hierarchy Validation Report" }
        participant ComplianceReport@{ "type": "entity", "label": "Compliance Report" }
        participant IntegrationTestReport@{ "type": "entity", "label": "Integration Test Report" }
    end

    Developer->>ComplianceValidation: Check the work
    ComplianceValidation->>AIAssistant: Check the work
    AIAssistant->>HierarchyValidationCheck: Validate the hierarchy
    HierarchyValidationCheck->>OrgModel: Read folders, diagrams and metadata
    HierarchyValidationCheck->>HierarchyValidationReport: Write HV, HX and HN results
    AIAssistant->>ComplianceCheck: Score EDPS compliance
    ComplianceCheck->>OrgModel: Read boundary results (group A, from 05/01)
    ComplianceCheck->>HierarchyValidationReport: Read the hierarchy result (group B)
    ComplianceCheck->>ComplianceReport: Write score, failures and remediation
    AIAssistant->>SuiteTesting: Run the suite
    SuiteTesting->>AIAgentSkill: Run each skill's checks
    SuiteTesting->>IntegrationTestReport: Write results
    AIAssistant-->>ComplianceValidation: Results, with each failure named
    ComplianceValidation-->>Developer: Results, with each failure named
```

## Key Interactions

- The Developer's requests reach this level through **Compliance and Validation**, the parent skill group, which hands them to the AI Assistant (HV-2).
- **Compliance Check** does not re-implement the boundary or hierarchy rules: group A uses the results of [05/01](../05/01/main.md)'s boundary validation and group B uses the Hierarchy Validation Report.
- If the hierarchy is INVALID, groups B and C are BLOCKED.
