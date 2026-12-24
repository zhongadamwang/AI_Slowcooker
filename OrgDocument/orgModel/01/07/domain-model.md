<!-- Identifier: D-07 -->

# 07 - Compliance and Validation Boundary — Domain Model

**Hierarchy Level**: 1

OrgModel and AIAgentSkill are organization master data, defined in [the organization's domain model](../../domain-model.md) and referenced here by name. CheckReport is defined here, since only this stage writes it; the three reports here are kinds of CheckReport. They replace model 01's EDPSComplianceChecker and HierarchyValidator skill classes (DD-002); ComplianceGroup and ValidationGroup are kept.

## Domain Class Diagram

```mermaid
classDiagram
    class OrgModel:::entity
    class AIAgentSkill:::ai
    class CheckReport:::entity {
        +checkType: string
        +result: string
        +findings: list
        +target: string
        +checkedOn: date
    }
    class HierarchyValidationReport:::entity {
        +groups: ValidationGroup[]
        +errors: list
        +autoFixes: list
    }
    class ComplianceReport:::entity {
        +score: float
        +classification: string
        +groups: ComplianceGroup[]
        +remediation: list
    }
    class IntegrationTestReport:::entity {
        +passed: int
        +total: int
        +failures: list
    }
    class ValidationGroup:::enum {
        <<enumeration>>
        HV_TYPE_CONSISTENCY
        HX_CROSS_REFERENCE
        HN_NAMING_STRUCTURE
    }
    class ComplianceGroup:::enum {
        <<enumeration>>
        GROUP_A_BOUNDARY
        GROUP_B_HIERARCHY
        GROUP_C_EVOLUTIONARY
    }
    CheckReport --> AIAgentSkill : checks
    CheckReport --> OrgModel : checks
    HierarchyValidationReport --> OrgModel : checks
    ComplianceReport --> OrgModel : checks
    IntegrationTestReport --> AIAgentSkill : checks
    CheckReport <|-- HierarchyValidationReport
    CheckReport <|-- ComplianceReport
    CheckReport <|-- IntegrationTestReport
    ComplianceReport --> HierarchyValidationReport : uses
    HierarchyValidationReport --> ValidationGroup : grouped by
    ComplianceReport --> ComplianceGroup : grouped by

    classDef actor fill:#e1f5fe
    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

## Entities

| Class | What it is | Defined | Owner |
|---|---|---|---|
| CheckReport | The result of a gate, test or model check: gate output, `integration-test-report.*`, validation reports | here | ComplianceCheck |
| HierarchyValidationReport | Hierarchy check results | here | HierarchyValidationCheck |
| ComplianceReport | EDPS compliance score and failures | here | ComplianceCheck |
| IntegrationTestReport | Suite results | here | SuiteTesting |
| ValidationGroup | HV, HX, HN (kept from model 01) | here | HierarchyValidationReport |
| ComplianceGroup | Groups A, B, C (kept from model 01) | here | ComplianceReport |

## Relationships to Other Models

- ComplianceReport and HierarchyValidationReport **check** OrgModel ([the organization's domain model](../../domain-model.md)).
- Group A reads the boundary validation results written by [05/01](../05/01/main.md).

## Business Rules

1. Groups B and C are BLOCKED when the hierarchy is INVALID.
2. Auto-fix repairs only metadata and navigation links, never structural errors.
3. Every failure names its rule and the skill that fixes it.
4. The boundary rules are owned by 05/01; this stage only calls them.
