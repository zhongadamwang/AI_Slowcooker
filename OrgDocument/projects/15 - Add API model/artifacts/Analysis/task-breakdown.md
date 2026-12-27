# Task Breakdown Structure

## Project Overview
- **Project**: PRJ-15 Add API model
- **Generated**: 2026-12-26
- **Tasks**: 12 (T01-T12), in 5 phases
- **Sources**: [requirements](requirements.md) R-001 to R-020, [goals](goals.md) SC-001 to SC-006
- **Estimates**: not yet; `edps-plan-estimateeffort` fills them

## Phase Breakdown

### Phase 1 - Design

Settle with the owner the API model's shape, which boundaries need one, and how it is checked, with a worked operation.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T01](../../tasks/T01-api-model-design.md) | Design the API model and its checks | design | P0 | — | R-001, R-002, R-003, R-004, R-005, R-007, R-013, R-014, R-015, R-016 |

### Phase 2 - The API Model Skill

Add the API model to the alignment contract and build the new skill that generates it. Starts after Phase 1 - Design.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T02](../../tasks/T02-alignment-contract.md) | Add the API model to the alignment contract | development | P0 | T01 | R-012, R-014, R-017 |
| [T03](../../tasks/T03-api-skill.md) | Create the edps-api-generatemodel skill | development | P0 | T02 | R-003, R-004, R-010, R-014, R-019 |

### Phase 3 - Alignment Checks

Check API models in the alignment round: references, collaboration messages, and missing models. Starts after Phase 2 - The API Model Skill.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T04](../../tasks/T04-validate-references.md) | Check API model references in the alignment round | development | P0 | T02 | R-009, R-017 |
| [T05](../../tasks/T05-match-messages.md) | Match operations to collaboration messages | development | P0 | T04 | R-008, R-017 |
| [T06](../../tasks/T06-missing-api-model.md) | Report a missing API model | development | P1 | T04 | R-007, R-018 |

### Phase 4 - Worked Example and Integration

Prove it on the generic worked example and fixtures, and catalogue the new skill with its gate. Starts after Phase 3 - Alignment Checks.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T07](../../tasks/T07-worked-example.md) | Add an API-only boundary to the worked example | deployment | P0 | T03 | R-005, R-006, R-020 |
| [T08](../../tasks/T08-fixtures.md) | Alignment fixtures for the API model | testing | P0 | T05, T06, T07 | R-008, R-009, R-018, R-020 |
| [T09](../../tasks/T09-gate-and-catalogue.md) | Gate, catalogue and integration | integration | P1 | T03, T04 | R-011, R-012 |

### Phase 5 - Verify and Release

Test, review with the owner, document and close. Starts after Phase 4 - Worked Example and Integration.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T10](../../tasks/T10-tests.md) | Tests across the skills | testing | P0 | T08, T09 | R-012, R-013, R-020 |
| [T11](../../tasks/T11-owner-review.md) | Review the worked API model with the owner | testing | P1 | T07 | R-001, R-002 |
| [T12](../../tasks/T12-docs-and-closeout.md) | Document the API model and close the project | documentation | P0 | T09, T10, T11 | R-010, R-011 |

## Dependency Analysis

**Provisional critical path**: T01 → T02 → T04 → T05 → T08 → T10 → T12

Parallel tracks: after the contract (T02), the new skill (T03) and the alignment checks (T04, then T05 and T06) run in parallel; the worked example (T07) needs only the skill; the fixtures (T08) join the two tracks. `edps-plan-buildschedule` computes the real critical path once estimates exist.

### Requirement Coverage

| Requirement | Tasks |
|---|---|
| R-001 | T01, T11 |
| R-002 | T01, T11 |
| R-003 | T01, T03 |
| R-004 | T01, T03 |
| R-005 | T01, T07 |
| R-006 | T07 |
| R-007 | T01, T06 |
| R-008 | T05, T08 |
| R-009 | T04, T08 |
| R-010 | T03, T12 |
| R-011 | T09, T12 |
| R-012 | T02, T09, T10 |
| R-013 | T01, T10 |
| R-014 | T01, T02, T03 |
| R-015 | T01 |
| R-016 | T01 |
| R-017 | T02, T04, T05 |
| R-018 | T06, T08 |
| R-019 | T03 |
| R-020 | T07, T08, T10 |

## Risk Assessment

| Task | Risk | Mitigation |
|---|---|---|
| T01 | The API model grows into a full API contract | Keep to R-004's detail; authentication, versioning and OpenAPI stay out (R-016) |
| T02 | Changing the contract breaks existing rounds | Additive only: an absent API model where none is needed changes nothing |
| T03 | The skill and the UI skill drift apart in style | Follow edps-ui-generatemodel's structure and conventions |
| T04 | The validator's report format changes | Add findings only; keep the report shape |
| T05 | Message wording changes and breaks matches | Findings name the message and the operation, so fixing either is quick |
| T06 | Existing fixtures with external-system actors start failing | Review each with the design; update fixtures deliberately |
| T07 | The example becomes too big to read | One small boundary with a few operations |
| T08 | Fixtures duplicate the worked example | Derive the negative fixtures from the valid one, changing one thing each |
| T09 | The description cap of 1,024 characters | Run the full suite, which checks it |
| T10 | Tests depend on this orgModel | Use the worked example and fixtures |
| T11 | Feedback reopens the design | Keep refinements within the design; larger changes become new tasks |
| T12 | Docs drift from the scripts | Run the documented commands as part of the check |
