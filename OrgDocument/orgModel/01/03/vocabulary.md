<!-- Identifier: V-03 -->

# 03 - Domain Analysis Boundary — Vocabulary

Terms used in this folder. Terms shared across the stages (Developer, AI Assistant, Org Model and the other top-level artifacts) are also defined in [model 01's vocabulary](../vocabulary.md).

| Term | Definition | Synonyms | Notes |
|---|---|---|---|
| **Developer** | Runs the iteration project |  | Actor; see model 01 |
| **Domain Analysis** | The parent skill group (participant `DomainAnalysis` in 01), which passes the Developer's requests to this level |  | Actor; HV-2, DD-008 |
| **AI Assistant** | The role that runs the skills for the Developer |  | Boundary; DD-003 |
| **Concept Extraction** | Extracting domain concepts with `edps-domain-extractconcepts` |  | Control |
| **Entity Alignment** | Comparing concepts with the org model using `edps-domain-alignentities` |  | Control |
| **Concept Proposal** | Proposing missing concepts with `edps-domain-proposenewconcepts` |  | Control |
| **Requirements Set** | A project's requirements and goals |  | Class RequirementsSet; model 01 |
| **Org Model** | The organization's process models |  | Class OrgModel; model 01 |
| **Domain Concepts** | A project's extracted entities, concepts, terms and relationships |  | Class DomainConcepts; model 01 |
| **Domain Alignment** | How a project's concepts match the org model, with conflicts |  | Class DomainAlignment |
| **New Concept Proposal** | A concept the org model lacks, proposed with its reasons |  | Class NewConceptProposal |
| **Domain Area** | A group of related entities and concepts |  |  |
