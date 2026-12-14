<!-- Identifier: C-03 -->

# 03 - Domain Analysis Boundary — Level 1

**Parent Process**: [01 - EDPS Skill Development Process](../collaboration.md)
**Hierarchy Level**: 1
**Decomposed From**: `DomainAnalysis` (01 - EDPS Skill Development Process)
**Diagram Status**: Generated 2026-12-13 (PRJ-10 T04)
**Source Requirements**: PRJ-10 R-014 to R-019, R-025 to R-028; [target structure](../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md) section 4

## Participants

- **Developer** (actor): Runs the iteration project and asks the AI Assistant for this work.
- **AI Assistant** (boundary): The role that runs the skills for the Developer (DD-003).
- **Concept Extraction** (control): `domain-extractconcepts`.
- **Entity Alignment** (control): `domain-alignentities`.
- **Concept Proposal** (control): `domain-proposenewconcepts`.
- **Requirements Set** (entity): The project's requirements and goals.
- **Org Model** (entity): The organization's models, read for comparison.
- **Domain Concepts** (entity): `domain-concepts.json/.md`.
- **Domain Alignment** (entity): `domain-alignment.json/.md`.
- **New Concept Proposal** (entity): `domain-newconcepts.json/.md`.

## Interaction Diagram

```mermaid
sequenceDiagram
    %% Stereotypes: Developer=actor | AIAssistant=boundary | ConceptExtraction=control, EntityAlignment=control, ConceptProposal=control | RequirementsSet=entity, OrgModel=entity, DomainConcepts=entity, DomainAlignment=entity, NewConceptProposal=entity
    %% Not decomposed: ConceptExtraction, EntityAlignment, ConceptProposal (each is one skill; PRJ-10 DD-005)
    participant Developer@{ "type": "actor", "label": "Developer" }

    box Domain Analysis
        participant AIAssistant@{ "type": "boundary", "label": "AI Assistant" }
        participant ConceptExtraction@{ "type": "control", "label": "Concept Extraction" }
        participant EntityAlignment@{ "type": "control", "label": "Entity Alignment" }
        participant ConceptProposal@{ "type": "control", "label": "Concept Proposal" }
        participant RequirementsSet@{ "type": "entity", "label": "Requirements Set" }
        participant OrgModel@{ "type": "entity", "label": "Org Model" }
        participant DomainConcepts@{ "type": "entity", "label": "Domain Concepts" }
        participant DomainAlignment@{ "type": "entity", "label": "Domain Alignment" }
        participant NewConceptProposal@{ "type": "entity", "label": "New Concept Proposal" }
    end

    Developer->>AIAssistant: Analyse the domain
    AIAssistant->>ConceptExtraction: Extract the concepts
    ConceptExtraction->>RequirementsSet: Read requirements and goals
    ConceptExtraction->>DomainConcepts: Write entities, concepts, terms and relationships
    AIAssistant->>EntityAlignment: Align with the org model
    EntityAlignment->>DomainConcepts: Read the concepts
    EntityAlignment->>OrgModel: Read domain models and vocabularies
    EntityAlignment->>DomainAlignment: Write matches and conflicts
    AIAssistant->>ConceptProposal: Propose missing concepts
    ConceptProposal->>DomainAlignment: Read the gaps
    ConceptProposal->>NewConceptProposal: Write the proposals
    AIAssistant-->>Developer: Concepts, alignment and proposals ready
```

## Key Interactions

- The three skills run in order; each reads the one before.
- **Entity Alignment** only reads the org model; accepted changes are applied later by [06](../06/main.md).
