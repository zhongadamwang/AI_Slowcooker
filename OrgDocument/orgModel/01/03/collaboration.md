<!-- Identifier: C-03 -->

# 03 - Domain Analysis Boundary — Level 1

**Parent Process**: [01 - EDPS Skill Development Process](../collaboration.md)
**Hierarchy Level**: 1
**Decomposed From**: `DomainAnalysis` (01 - EDPS Skill Development Process)
**Diagram Status**: Generated 2026-12-13 (PRJ-10 T04)
**Source Requirements**: PRJ-10 R-014 to R-019, R-025 to R-028; [target structure](../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md) section 4

## Participants

- **Developer** (actor): Runs the iteration project and asks for this work through Domain Analysis.
- **Domain Analysis** (actor): The parent skill group in [01](../collaboration.md). It passes the Developer's requests to the AI Assistant and the results back (edps-hierarchy-validation HV-2; PRJ-10 DD-008).
- **AI Assistant** (boundary): The role that runs the skills for the Developer (DD-003).
- **Concept Extraction** (control): `edps-domain-extractconcepts`.
- **Entity Alignment** (control): `edps-domain-alignentities`.
- **Concept Proposal** (control): `edps-domain-proposenewconcepts`.
- **Requirements Set** (entity): The project's requirements and goals.
- **Org Model** (entity): The organization's models, read for comparison.
- **Domain Concepts** (entity): `domain-concepts.json/.md`.
- **Domain Alignment** (entity): `domain-alignment.json/.md`.
- **New Concept Proposal** (entity): `domain-newconcepts.json/.md`.

## Interaction Diagram

```mermaid
sequenceDiagram
    %% Stereotypes: Developer=actor, DomainAnalysis=actor | AIAssistant=boundary | ConceptExtraction=control, EntityAlignment=control, ConceptProposal=control | RequirementsSet=entity, OrgModel=entity, DomainConcepts=entity, DomainAlignment=entity, NewConceptProposal=entity
    participant Developer@{ "type": "actor", "label": "Developer" }
    participant DomainAnalysis@{ "type": "actor", "label": "Domain Analysis" }

    box Domain Analysis
        participant AIAssistant@{ "type": "boundary", "label": "AI Assistant" }
        participant ConceptExtraction@{ "type": "control", "label": "Concept Extraction" }
        %% Disposition: ConceptExtraction → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant EntityAlignment@{ "type": "control", "label": "Entity Alignment" }
        %% Disposition: EntityAlignment → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant ConceptProposal@{ "type": "control", "label": "Concept Proposal" }
        %% Disposition: ConceptProposal → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant RequirementsSet@{ "type": "entity", "label": "Requirements Set" }
        participant OrgModel@{ "type": "entity", "label": "Org Model" }
        participant DomainConcepts@{ "type": "entity", "label": "Domain Concepts" }
        participant DomainAlignment@{ "type": "entity", "label": "Domain Alignment" }
        participant NewConceptProposal@{ "type": "entity", "label": "New Concept Proposal" }
    end

    Developer->>DomainAnalysis: Analyse the domain
    DomainAnalysis->>AIAssistant: Analyse the domain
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
    AIAssistant-->>DomainAnalysis: Concepts, alignment and proposals ready
    DomainAnalysis-->>Developer: Concepts, alignment and proposals ready
```

## Key Interactions

- The Developer's requests reach this level through **Domain Analysis**, the parent skill group, which hands them to the AI Assistant (HV-2).
- The three skills run in order; each reads the one before.
- **Entity Alignment** only reads the org model; accepted changes are applied later by [06](../06/main.md).
