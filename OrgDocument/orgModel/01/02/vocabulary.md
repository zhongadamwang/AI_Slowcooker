<!-- Identifier: V-02 -->

# 02 - Requirements Processing Boundary — Vocabulary

Terms used in this folder. Terms shared across the stages (Developer, AI Assistant, Org Model and the other top-level artifacts) are also defined in [model 01's vocabulary](../vocabulary.md).

| Term | Definition | Synonyms | Notes |
|---|---|---|---|
| **Developer** | Runs the iteration project |  | Actor; see model 01 |
| **Requirements Processing** | The parent skill group (participant `RequirementsProcessing` in 01), which passes the Developer's requests to this level |  | Actor; HV-2, DD-008 |
| **AI Assistant** | The role that runs the skills for the Developer |  | Boundary; DD-003 |
| **Requirement Source** | A stakeholder or document that supplies requirements | Stakeholder | Actor |
| **Requirements Sanitize** | Cleaning a source of non-business detail with `edps-requirements-sanitize` |  | Control |
| **Requirements Ingest** | Turning sources into numbered requirements with `edps-requirements-ingest` |  | Control |
| **Requirements Merge** | Combining overlapping requirement sources with `edps-requirements-merge` |  | Control |
| **Goals Extraction** | Extracting goals and success criteria with `edps-goals-extract` |  | Control |
| **W5H Analysis Step** | Running `edps-process-w5h` |  | Control |
| **Scope Minimization** | Finding the minimum viable scope with `edps-process-scopemin` |  | Control |
| **Source Material** | An original requirements document |  | Class SourceMaterial |
| **Sanitized Requirements** | A source with non-business detail removed, and its report |  | Class SanitizedRequirements |
| **Requirements Set** | A project's requirements and goals |  | Class RequirementsSet; model 01 |
| **Requirement** | One atomic, traceable statement of need with an R- id |  | Class Requirement |
| **W5H Analysis** | Analysis of requirements by Who, What, When, Where, Why and How |  | Class W5HAnalysis |
| **Scope Analysis** | The features of a requirements set and its minimum viable scope | MVP analysis | Class ScopeAnalysis |
| **Incremental Requirement Updates** | Adding new source material to an existing requirements set without changing its ids | Re-ingest |  |
