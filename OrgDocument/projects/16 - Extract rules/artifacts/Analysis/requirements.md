# Requirements Analysis Report

**Project**: PRJ-16
**Source**: [rules-description.md](../Source%20Materials/rules-description.md), [open-question-answers.md](../Source%20Materials/open-question-answers.md)
**Generated**: 2026-12-30T00:00:00Z
**Total Requirements**: 24
**Status**: Approved by the owner 2026-12-30

R-001 to R-016 come from the owner's description and the brief they accepted; R-017 to R-024 from the owner's answers to OQ-1 to OQ-7 (2026-12-30). R-024 was inferred and is confirmed with the requirements.

## Requirements

| ID | Section | Text | Tags | Confidence |
|----|---------|------|------|------------|
| R-001 | Problem | Business rules and constraints are recognised in a project's analysis (sanitized requirements, requirement tags, goals, W5H) but have no defined home in the orgModel: the 14 `## Business Rules` sections of its domain models are written by hand, with no IDs, no source references and no checks. | assumption | high |
| R-002 | Problem | The orgModel's references to sources (project requirement IDs such as `PRJ-10 R-014`, links into project analysis files) do not carry what they refer to, so an agent must open project files to understand the model. | assumption | high |
| R-003 | Rules in the model | Business rules and constraints shall be saved in the orgModel, in each model folder beside its other models, in a defined format. | functional | high |
| R-004 | Rules in the model | Each rule shall have a stable ID, a statement in plain business language, a kind (business rule, entity constraint, regulatory or policy constraint) and what it applies to (entity, use case, API operation, lifecycle transition, or the process as a whole). | functional | high |
| R-005 | Rules in the model | A rule shall live in the lowest model it applies to, as an entity lives in its home; parent and child models shall refer to it, not copy it. | functional | high |
| R-006 | Tracing | Each rule shall keep a reference to its original source for tracing; when the source is not known, the rule shall say so. | functional | high |
| R-007 | Self-sufficiency | A rule's statement and what it applies to shall be enough to use it; the source reference shall serve tracing only. | functional | high |
| R-008 | Extraction | A skill shall extract rules and constraints from a project's requirements and sources, starting from the statements the analysis skills already classify as rules or constraints and the conditions stated inside requirements, each with its source reference. | functional | high |
| R-009 | Extraction | Extraction shall propose rules; edps-orgmodel-update shall stay the only writer to the orgModel and apply them only after the owner accepts them. | constraint | high |
| R-010 | Extraction | On revision, rule IDs shall stay stable, a removed rule's ID shall never be reused, and a changed rule shall be recorded in the changelog. | functional | high |
| R-011 | Use by other models | Other models shall be able to cite a rule by its ID instead of restating it. | functional | high |
| R-012 | Checks | The alignment round shall check rule references: a reference to a rule that does not exist shall be an error, and a rule that nothing applies to shall be a warning. | functional | high |
| R-013 | Self-sufficiency | The orgModel's references to sources shall be trace-only: no model content shall need a source or project analysis file to be understood. | functional | high |
| R-014 | Self-sufficiency | A stated context rule shall tell agents to work from the orgModel and to open project source materials and analysis only when tracing is explicitly allowed. | functional | high |
| R-015 | Migration | The existing `## Business Rules` sections shall be moved to the new format, with their sources traced where they can be; statements that are design decisions rather than business rules shall be reclassified or left out. | functional | high |
| R-016 | Skills | The new skill shall be organization-generic, catalogued in the workflow orchestrator with a completion gate, covered by tests and passing the integration suite. | constraint | high |
| R-017 | Where rules live | A model's rules shall be written as rules.md (for readers) and rules.json (for the checks) in the model folder beside domain-model.md; the domain model's `## Business Rules` section shall be replaced by a pointer to rules.md. | functional | high |
| R-018 | What counts | Rules and constraints on the organization's processes and data, including regulatory ones, shall be in scope; constraints of a project only (budget, deadline, mandated technology) shall stay in the project's goals. | constraint | high |
| R-019 | Tracing | A source reference shall give the project, the source document's path, the requirement ID or location in it, and optionally a short verbatim quote. | functional | high |
| R-020 | Self-sufficiency | For existing references, this project shall define and check that they are trace-only and state the context rule; it shall not rewrite the existing `**Source Requirements**` lines across the orgModel. | constraint | high |
| R-021 | Migration | All existing `## Business Rules` sections of this orgModel shall be migrated in this project; the migrated orgModel is the proof of the format. | functional | high |
| R-022 | Use by other models | Use-case scripts and API model errors shall cite rules by ID, checked as alignment errors; lifecycle transitions may cite rules, and a cited rule that does not exist shall be reported by the lifecycle check. | functional | high |
| R-023 | Skills | A new skill shall extract and revise rules; edps-orgmodel-update shall apply the accepted ones; edps-domain-extractconcepts shall stay as it is apart from handing rules on to the new skill. | functional | high |
| R-024 | Scope | Rules are statements, not executable logic: a rule engine, executable rule syntax and code generation from rules are out of scope; the shapes of the other models shall not change beyond optional rule references. | constraint | high |

## Current State

Measured on 2026-12-30 against this orgModel and the skills, for context; not requirements:

- 14 of the 15 `domain-model.md` files (all but the root) have a `## Business Rules` section: 63 numbered statements, without IDs or source references. No skill defines the section; `place_classes.py` and the lifecycle format only use its heading as a section marker. Some statements are process policies or design decisions rather than business rules.
- `edps-requirements-sanitize` keeps business rules in `sanitized-requirements.md`; `edps-requirements-ingest` tags only outside limits as `constraint`; `edps-goals-extract` lists constraints with `source_refs` in `goals.json`; `edps-process-w5h` puts business rules under "What"; `edps-domain-extractconcepts` has no rule field. All of these stay in the project.
- Use-case scripts state rule conditions in their Preconditions and Alternative paths; API model errors restate them; none refers to a rule.
- The orgModel cites sources as `**Source Requirements**: PRJ-10 R-014 to R-019` lines and links into project analysis files; `edps-orgmodel-update`'s HT-1 asks only that a reference name its project.

## Open Questions

All answered 2026-12-30 ([answers](../Source%20Materials/open-question-answers.md)).

| ID | Question | Answered by |
|---|---|---|
| OQ-1 | Where should rules live: separate rules.md/rules.json in each model folder, or a structured section inside domain-model.md? | R-017 |
| OQ-2 | What counts as a rule or constraint: the organization's process and data rules including regulatory ones, or also project-only constraints such as budget and deadline? | R-018 |
| OQ-3 | How detailed should a source reference be: project, document path, requirement ID and an optional quote, or the requirement ID only? | R-019 |
| OQ-4 | How far should trace-only references go: define and check them and state the context rule, or also rewrite the existing Source Requirements lines across the orgModel? | R-013, R-014, R-020 |
| OQ-5 | Should the existing Business Rules sections be migrated in this project, or only the format, skill and a worked example? | R-015, R-021 |
| OQ-6 | Which models cite rules: use-case scripts and API errors with checks, and lifecycle transitions optionally? | R-011, R-012, R-022 |
| OQ-7 | A new extraction skill with edps-orgmodel-update applying accepted rules, or an extension of edps-domain-extractconcepts? | R-008, R-009, R-016, R-023 |

## Glossary Suspects
- Business rule
- Constraint (entity, regulatory, policy)
- Rule kind
- Applies to (rule target)
- Rule home
- Source reference
- Trace-only reference
- Context rule
- Self-sufficient model
