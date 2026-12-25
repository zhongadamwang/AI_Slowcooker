<!-- Identifier: D-03 -->

# 03 - Domain Analysis Boundary — Domain Model

**Hierarchy Level**: 1

RequirementsSet, OrgModel and DomainConcepts are organization master data, defined in [the organization's domain model](../../domain-model.md) and referenced here by name. Model 01 had no content for this stage before PRJ-10.

## Domain Class Diagram

```mermaid
classDiagram
    class RequirementsSet:::entity
    class OrgModel:::entity
    class DomainConcepts:::entity
    class DomainAlignment:::entity {
        +entityAlignments: list
        +terminologyAlignments: list
        +conflicts: list
        +recommendations: list
    }
    class NewConceptProposal:::entity {
        +proposals: list
        +coveredRequirements: list
        +placement: string
    }
    DomainAlignment --> DomainConcepts : aligns
    DomainAlignment --> OrgModel : compares with
    NewConceptProposal --> DomainAlignment : fills gaps of

    classDef actor fill:#e1f5fe
    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

## Entities

| Class | What it is | Defined | Owner |
|---|---|---|---|
| DomainAlignment | Matches and conflicts with the org model | here | EntityAlignment |
| NewConceptProposal | Proposed missing concepts | here | ConceptProposal |

## Relationships to Other Models

- DomainConcepts **is extracted from** RequirementsSet ([the organization's domain model](../../domain-model.md)).
- DomainAlignment **compares with** OrgModel ([the organization's domain model](../../domain-model.md)).
- [06](../06/main.md)'s integration plan reads DomainAlignment and NewConceptProposal.

## Business Rules

1. Every concept, entity and relationship cites the requirements it came from.
2. This stage never edits the org model.
3. A concept that matches an existing one uses the organization's term.
