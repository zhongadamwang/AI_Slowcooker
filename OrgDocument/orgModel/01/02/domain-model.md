<!-- Identifier: D-02 -->

# 02 - Requirements Processing Boundary — Domain Model

**Hierarchy Level**: 1

RequirementsSet is a summary of the class in [model 01](../domain-model.md). The other classes are this stage's artifacts; they replace model 01's RequirementsMerger class and its unnamed Analysis Artifacts participant (PRJ-10 DD-002).

## Domain Class Diagram

```mermaid
classDiagram
    class SourceMaterial:::entity {
        +fileName: string
        +format: string
        +receivedOn: date
    }
    class SanitizedRequirements:::entity {
        +text: path
        +report: path
        +removedItems: list
    }
    class RequirementsSet:::entity {
        +requirements: list
        +goals: list
        +glossarySuspects: list
    }
    class Requirement:::entity {
        +id: string
        +text: string
        +sourceFile: string
        +locationHint: string
        +tags: list
        +confidence: float
    }
    class W5HAnalysis:::entity {
        +who: list
        +what: list
        +when: list
        +where: list
        +why: list
        +how: list
        +gaps: list
    }
    class ScopeAnalysis:::entity {
        +features: list
        +mvpFeatures: list
        +deferred: list
    }
    SanitizedRequirements --> SourceMaterial : cleaned from
    RequirementsSet "1" *-- "1..*" Requirement : holds
    Requirement --> SourceMaterial : traced to
    W5HAnalysis --> RequirementsSet : analyses
    ScopeAnalysis --> RequirementsSet : analyses

    classDef actor fill:#e1f5fe
    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

## Entities

| Class | What it is | Defined | Owner |
|---|---|---|---|
| SourceMaterial | An original document | here | SourceMaterial |
| SanitizedRequirements | A cleaned source and its report | here | Sanitize |
| RequirementsSet | Requirements and goals (summary) | [model 01](../domain-model.md) | Ingest |
| Requirement | One atomic requirement | here | Ingest |
| W5HAnalysis | The six-dimension analysis | here | W5HAnalysisStep |
| ScopeAnalysis | Features and the MVP | here | ScopeMinimization |

## Relationships to Other Models

- W5HAnalysis and ScopeAnalysis **analyse** RequirementsSet ([model 01](../domain-model.md)).
- [03 Domain Analysis](../03/main.md) and [04 Planning](../04/main.md) read RequirementsSet.

## Business Rules

1. Requirement ids are permanent: a re-ingest keeps them, and a removed id is never reused.
2. No requirement, target or KPI is invented; what the sources leave open becomes an open question.
3. Every goal, criterion and KPI cites at least one requirement.
4. A source that mixes business needs with implementation detail is sanitized before ingestion.
