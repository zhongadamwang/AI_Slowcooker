<!-- Identifier: C-02 -->

# 02 - Requirements Processing Boundary — Level 1

**Parent Process**: [01 - EDPS Skill Development Process](../collaboration.md)
**Hierarchy Level**: 1
**Decomposed From**: `RequirementsProcessing` (01 - EDPS Skill Development Process)
**Diagram Status**: Generated 2026-12-13 (PRJ-10 T04)
**Source Requirements**: PRJ-10 R-014 to R-019, R-025 to R-028; [target structure](../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md) section 4

## Participants

- **Developer** (actor): Runs the iteration project and asks for this work through Requirements Processing.
- **Requirements Processing** (actor): The parent skill group in [01](../collaboration.md). It passes the Developer's requests to the AI Assistant and the results back (edps-hierarchy-validation HV-2; PRJ-10 DD-008).
- **Requirement Source** (actor): A stakeholder or document that supplies requirements, through the Developer.
- **AI Assistant** (boundary): The role that runs the skills for the Developer (DD-003).
- **Requirements Sanitize** (control): `edps-requirements-sanitize`.
- **Requirements Ingest** (control): `edps-requirements-ingest`.
- **Requirements Merge** (control): `edps-requirements-merge`.
- **Goals Extraction** (control): `edps-goals-extract`.
- **W5H Analysis Step** (control): `edps-process-w5h`.
- **Scope Minimization** (control): `edps-process-scopemin`.
- **Source Material** (entity): The original documents in `artifacts/Source Materials/`.
- **Sanitized Requirements** (entity): `sanitized-requirements.md` and its report.
- **Requirements Set** (entity): `requirements.json/.md` and `goals.json/.md`.
- **W5H Analysis** (entity): `w5h-analysis.json/.md`.
- **Scope Analysis** (entity): `scope-analysis.json/.md`.

## Interaction Diagram

```mermaid
sequenceDiagram
    %% Stereotypes: Developer=actor, RequirementSource=actor, RequirementsProcessing=actor | AIAssistant=boundary | Sanitize=control, Ingest=control, Merge=control, GoalsExtraction=control, W5HAnalysisStep=control, ScopeMinimization=control | SourceMaterial=entity, SanitizedRequirements=entity, RequirementsSet=entity, W5HAnalysis=entity, ScopeAnalysis=entity
    participant Developer@{ "type": "actor", "label": "Developer" }
    participant RequirementSource@{ "type": "actor", "label": "Requirement Source" }
    participant RequirementsProcessing@{ "type": "actor", "label": "Requirements Processing" }

    box Requirements Processing
        participant AIAssistant@{ "type": "boundary", "label": "AI Assistant" }
        participant Sanitize@{ "type": "control", "label": "Requirements Sanitize" }
        %% Disposition: Sanitize → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant Ingest@{ "type": "control", "label": "Requirements Ingest" }
        %% Disposition: Ingest → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant Merge@{ "type": "control", "label": "Requirements Merge" }
        %% Disposition: Merge → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant GoalsExtraction@{ "type": "control", "label": "Goals Extraction" }
        %% Disposition: GoalsExtraction → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant W5HAnalysisStep@{ "type": "control", "label": "W5H Analysis Step" }
        %% Disposition: W5HAnalysisStep → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant ScopeMinimization@{ "type": "control", "label": "Scope Minimization" }
        %% Disposition: ScopeMinimization → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant SourceMaterial@{ "type": "entity", "label": "Source Material" }
        participant SanitizedRequirements@{ "type": "entity", "label": "Sanitized Requirements" }
        participant RequirementsSet@{ "type": "entity", "label": "Requirements Set" }
        participant W5HAnalysis@{ "type": "entity", "label": "W5H Analysis" }
        participant ScopeAnalysis@{ "type": "entity", "label": "Scope Analysis" }
    end

    RequirementSource->>Developer: Supply documents and needs
    Developer->>RequirementsProcessing: Process the requirements
    RequirementsProcessing->>AIAssistant: Process the requirements
    opt Source mixes business needs with implementation detail
        AIAssistant->>Sanitize: Clean the source
        Sanitize->>SourceMaterial: Read the original
        Sanitize->>SanitizedRequirements: Write cleaned text and report
    end
    AIAssistant->>Ingest: Ingest the requirements
    Ingest->>SourceMaterial: Read each source in full
    Ingest->>RequirementsSet: Write numbered requirements
    opt Several overlapping sources
        AIAssistant->>Merge: Merge the sources
        Merge->>RequirementsSet: Write the unified set and conflicts
    end
    AIAssistant->>GoalsExtraction: Extract the goals
    GoalsExtraction->>RequirementsSet: Write goals, criteria and KPIs
    AIAssistant->>W5HAnalysisStep: Analyse Who, What, When, Where, Why, How
    W5HAnalysisStep->>W5HAnalysis: Write the analysis
    AIAssistant->>ScopeMinimization: Find the minimum viable scope
    ScopeMinimization->>ScopeAnalysis: Write features and MVP
    AIAssistant-->>RequirementsProcessing: Requirements and goals ready
    RequirementsProcessing-->>Developer: Requirements and goals ready
    Developer->>RequirementSource: Confirm open questions
```

## Key Interactions

- The Developer's requests reach this level through **Requirements Processing**, the parent skill group, which hands them to the AI Assistant (HV-2).
- **Ingest** assigns the permanent requirement ids; a re-ingest keeps them.
- **Sanitize** and **Merge** run only when the sources call for them.
- Open questions found by goals, W5H and scope go back to the Requirement Source through the Developer.
