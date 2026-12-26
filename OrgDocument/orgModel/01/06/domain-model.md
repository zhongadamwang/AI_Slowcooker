<!-- Identifier: D-06 -->

# 06 - Process, Change and Model Integration Boundary — Domain Model

**Hierarchy Level**: 1

DomainConcepts and OrgModel are organization master data, defined in [the organization's domain model](../../domain-model.md) and referenced here by name. ChangeRecord replaces model 01's ChangeManagementProcess and ImpactReport its ChangeImpactAnalyzer skill class (DD-002); RiskLevel is kept.

## Domain Class Diagram

```mermaid
classDiagram
    class DomainConcepts:::entity
    class OrgModel:::entity
    class ChangeRecord:::entity {
        +changeId: string
        +changeType: string
        +status: string
        +affectedRequirements: list
        +decision: string
    }
    class ImpactReport:::entity {
        +mode: string
        +riskLevel: RiskLevel
        +normalizedRiskLevel: string
        +criticalFlag: bool
        +affectedArtifacts: list
    }
    class ProcessMergePlan:::entity {
        +newProcesses: list
        +placements: list
        +overlaps: list
    }
    class OrgModelUpdatePlan:::entity {
        +topRequirements: list
        +documentChanges: list
    }
    class IntegrationPlan:::entity {
        +items: list
        +conflicts: list
        +accepted: list
    }
    class RiskLevel:::enum {
        <<enumeration>>
        NONE
        LOW
        MEDIUM
        HIGH
        CRITICAL
    }
    ImpactReport --> OrgModel : traces through
    ProcessMergePlan --> DomainConcepts : places
    IntegrationPlan --> DomainConcepts : integrates
    IntegrationPlan --> OrgModel : targets
    OrgModelUpdatePlan --> OrgModel : changes
    ImpactReport --> ChangeRecord : assesses
    ImpactReport --> RiskLevel : rated

    classDef actor fill:#e1f5fe
    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

## Entities

| Class | What it is | Defined | Owner |
|---|---|---|---|
| ChangeRecord | A recorded change | here | ChangeRecording |
| ImpactReport | A change's traced impact | here | ImpactAnalysis |
| ProcessMergePlan | Where new processes fit | here | ProcessMergePlanning |
| OrgModelUpdatePlan | Model changes for top requirements | here | TopRequirementsUpdate |
| IntegrationPlan | Where concepts go in the models | here | IntegrationPlanning |
| RiskLevel | Impact severity (kept from model 01) | here | ImpactReport |

## Lifecycles

### ChangeRecord

```mermaid
stateDiagram-v2
    [*] --> Proposed : Write the change record
    Proposed --> Approved : Record the decision
    Proposed --> Rejected : Record the decision
    Approved --> Implemented : Mark implemented
    Implemented --> Verified : (the updated model is checked)
    Verified --> [*]
    Rejected --> [*]
```

## Relationships to Other Models

- IntegrationPlan **integrates** DomainConcepts ([the organization's domain model](../../domain-model.md)), which [03 Domain Analysis](../03/main.md) writes.
- ImpactReport and IntegrationPlan **target** OrgModel ([the organization's domain model](../../domain-model.md)).
- Feedback items from [05/03](../05/03/main.md) become ChangeRecords here.

## Business Rules

1. Only `edps-orgmodel-update` writes to `OrgDocument/orgModel`; the other skills plan.
2. No change is applied before the Project Owner accepts it.
3. Impact analysis runs in what-if mode before any repair.
4. A CRITICAL risk sets the critical flag and is reported as HIGH for edps-change-management.
5. Every change record keeps its id; a rejected change stays recorded.
