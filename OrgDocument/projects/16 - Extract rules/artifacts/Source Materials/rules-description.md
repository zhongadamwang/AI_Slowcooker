# Extract Rules — Owner's Description

**Project**: PRJ-16 Extract rules
**From**: Project owner, in conversation
**Date**: 2026-12-30
**Status**: Original source; kept unchanged. Requirements derived from it are in the Analysis folder.

## 1. Description (verbatim)

> Create new branch extract-rules for a new project "Extract rules"

> Review current modeling skills to verify where the business rules and constraints reside. I would like them to be saved in the orgModel along with other models together. The reference to the original sources needs to be kept for tracing purposes. The goal is to make the model information sufficient for the AI agent to use for further work, not bring in the source materials and initial analysis artifacts into context if not allowed. Review and understand my desire with current skills first, then brief the project requirements again. Don't scaffold the project before I approve it.

## 2. The review and brief the owner was given (2026-12-30)

**Where rules are today**

1. The analysis skills recognise rules, but only in project files: `edps-requirements-sanitize` keeps business rules in `sanitized-requirements.md`; `edps-requirements-ingest` has a `constraint` tag for outside limits only; `edps-goals-extract` lists constraints with `source_refs` in `goals.json`; `edps-process-w5h` puts business rules under "What"; `edps-domain-extractconcepts` uses rules as hints but `domain-concepts.json` has no rule field.
2. In the orgModel, domain models have a `## Business Rules` numbered list that no skill defines: no IDs, no source references, no checks; it mixes process policies and design decisions.
3. Use-case scripts restate rule conditions in Preconditions and Alternative paths; API model errors restate them; lifecycle transitions imply some. None refers to a rule.
4. The orgModel cites sources as project requirement IDs (`**Source Requirements**: PRJ-10 R-014 to R-019`) and links into project analysis; the reference does not carry its content, so an agent must open project files.

**Understanding of the owner's desire**: rules and constraints become a first-class part of the orgModel, stored with the model they govern, each usable on its own and each keeping a trace-only reference to its source; an agent works from the orgModel alone and opens sources only when tracing is allowed.

**Brief requirements**

- R-001 Each model folder can hold its business rules and constraints in a defined format.
- R-002 Each rule has a stable ID, a plain statement, a kind and what it applies to.
- R-003 A rule lives in the lowest model it applies to; others refer to it.
- R-004 Each rule carries a source reference; an unknown source is stated.
- R-005 The statement and target are enough to use the rule; the source is for tracing only.
- R-006 A skill extracts rules from a project's requirements and sources with their source references.
- R-007 Extraction proposes; `edps-orgmodel-update` stays the only orgModel writer, after the owner accepts.
- R-008 Rule IDs stay stable on revision; removed IDs are not reused; changes are logged.
- R-009 Use-case scripts, API errors and lifecycle transitions can cite rules by ID.
- R-010 The alignment round checks rule references (missing rule: error; unused rule: warning).
- R-011 The orgModel's source references become trace-only.
- R-012 A stated context rule: agents open sources and analysis only when tracing is allowed.
- R-013 The existing `## Business Rules` sections move to the new format; design decisions are reclassified or left out.
- R-014 The new skill is organization-generic, gated, catalogued, tested and passes the suite.

## 3. Intake decisions (2026-12-30)

- **Name**: "Extract rules", given by the owner.
- **Branch**: `extract-rules`, created from `main` at a66aec8 after PR #10 was merged.
- **Project structure**: flat (no orgModel process of its own), as for PRJ-13 to PRJ-15; the work changes the skills and migrates the orgModel's rules.
- **Collaboration mode**: solo, as for PRJ-13 to PRJ-15.
