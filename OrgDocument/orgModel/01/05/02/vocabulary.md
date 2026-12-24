<!-- Identifier: V-05-02 -->

# 02 - Use-Case and UI Models Boundary — Vocabulary

Terms used in this folder. Terms shared across the stages (Developer, AI Assistant, Org Model and the other top-level artifacts) are also defined in [model 01's vocabulary](../../vocabulary.md).

| Term | Definition | Synonyms | Notes |
|---|---|---|---|
| **Developer** | Runs the iteration project |  | Actor; see model 01 |
| **Use-Case and UI Models** | The parent skill group (participant `UseCaseUIModeling` in 01/05), which passes the Developer's requests to this level |  | Actor; HV-2, DD-008 |
| **AI Assistant** | The role that runs the skills for the Developer |  | Boundary; DD-003 |
| **Use-Case Modeling** | Writing a boundary's use-case model with `edps-usecase-generatemodel` |  | Control |
| **UI Modeling** | Writing a software boundary's UI model with `edps-ui-generatemodel` |  | Control |
| **Alignment Validation** | Checking a boundary's models agree with `edps-model-validatealignment` |  | Control |
| **Model Folder** | A numbered folder holding one model |  | Class ModelFolder; 05/01 |
| **Requirements Set** | The project's requirements and goals |  | Class RequirementsSet; model 01 |
| **Use-Case Model** | A boundary's actors and use cases |  | Class UseCaseModel |
| **Use-Case Script** | The main and alternate flows of one use case |  | Class UseCaseScript |
| **Alignment Report** | The result of the alignment check |  | Class AlignmentReport |
| **Boundary Type** | Whether a boundary is software, non-software or unknown |  | Declared in main.md |
| **Cross-Model Alignment Contract** | The rules for how domain, use-case and UI models refer to each other |  | In `edps-model-validatealignment` |
| **UI Model** | A durable, evolving artifact mapping domain entities and their aggregations into UI-facing concepts | UIModel | Not a subtype of the generic `DomainModel` concept — a distinct, derived model that consumes a domain model as input (see `domain-alignment.md` REC-001) |
| **Base UI Model** | The single, role-agnostic UI Model per project that all derived models filter/adapt from | Root UI Model | Exactly one per project |
| **Derived UI Model** | A role/context-scoped UI Model (e.g., Admin, Customer) adapted from the base | Role-Based UI Model | Filtered/adapted view, never independently authored |
| **UI Model Entry** | A single aggregation record within a UI Model — one UI-facing concept and the domain entities it combines | Model Entry | The direct traceability target for Screens |
| **Aggregation** | The conceptual operation by which multiple domain entities combine into one UI-facing concept | Domain Aggregation | Core mechanism the UI Model exists to capture |
| **Co-Evolution** | The requirement that UI Model changes and domain model changes stay synchronized through coordination with `edps-domain-alignentities`/`edps-model-integration` | Synchronized Evolution | Prevents the UI Model from silently diverging from the domain model |
| **Regenerate-on-Change** | The policy that dependent Screens/derived models are regenerated (not merely flagged stale) when their upstream UI Model or base model changes | Auto-Regeneration Policy | Each regeneration appends a Changelog entry |

The terms from **Screen** onwards come from [model 02's vocabulary](../../../02/vocabulary.md), which stays their home (PRJ-10 DD-001).
