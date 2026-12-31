# Task Breakdown Structure

## Project Overview
- **Project**: PRJ-16 Extract rules
- **Generated**: 2026-12-30
- **Tasks**: 14 (T01-T14), in 5 phases
- **Sources**: [requirements](requirements.md) R-001 to R-024, [goals](goals.md) SC-001 to SC-006
- **Estimates**: not yet; `edps-plan-estimateeffort` fills them

## Phase Breakdown

### Phase 1 - Design

Settle with the owner the rules format, where rules live, how they are cited and checked, and the context rule, with one model's rules worked through.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T01](../../tasks/T01-rules-design.md) | Design the rules format and its checks | design | P0 | — | R-001, R-002, R-003, R-004, R-005, R-007, R-018, R-019, R-024 |

### Phase 2 - Rules Format and Skill

Add rules to the alignment contract, build the extraction skill, and let edps-orgmodel-update apply accepted rules. Starts after Phase 1 - Design.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T02](../../tasks/T02-alignment-contract.md) | Add rules to the alignment contract | development | P0 | T01 | R-003, R-004, R-017, R-019 |
| [T03](../../tasks/T03-rules-skill.md) | Create the rules extraction skill | development | P0 | T02 | R-004, R-006, R-008, R-010, R-023 |
| [T04](../../tasks/T04-orgmodel-apply.md) | Apply accepted rules with edps-orgmodel-update | development | P0 | T03 | R-009, R-017, R-023 |

### Phase 3 - Citations and Checks

Check rules in the alignment round, let use-case scripts, API errors and lifecycle transitions cite them, and make source references trace-only. Starts after Phase 2 - Rules Format and Skill.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T05](../../tasks/T05-check-rules.md) | Check rules in the alignment round | development | P0 | T02 | R-005, R-006, R-012, R-019 |
| [T06](../../tasks/T06-cite-rules.md) | Cite rules from use-case scripts and API errors | development | P0 | T05 | R-011, R-012, R-022 |
| [T07](../../tasks/T07-lifecycle-citations.md) | Let lifecycle transitions cite rules | development | P2 | T05 | R-011, R-022 |
| [T08](../../tasks/T08-trace-only.md) | Make source references trace-only and state the context rule | development | P1 | T02 | R-002, R-007, R-013, R-014, R-020 |

### Phase 4 - Migration and Integration

Classify and migrate the orgModel's existing Business Rules sections, and catalogue the new skill with its gate. Starts after Phase 3 - Citations and Checks.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T09](../../tasks/T09-classify-rules.md) | Classify the orgModel's existing rules with the owner | research | P0 | T02 | R-001, R-006, R-015, R-018 |
| [T10](../../tasks/T10-migrate-rules.md) | Migrate the orgModel's rules | deployment | P0 | T04, T05, T09 | R-003, R-005, R-015, R-017, R-021 |
| [T11](../../tasks/T11-gate-and-catalogue.md) | Gate, catalogue and integration | integration | P1 | T03, T04 | R-016, R-023 |

### Phase 5 - Verify and Release

Test, review with the owner, document and close. Starts after Phase 4 - Migration and Integration.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T12](../../tasks/T12-tests.md) | Fixtures and tests across the skills | testing | P0 | T06, T07, T08, T10, T11 | R-012, R-016, R-024 |
| [T13](../../tasks/T13-owner-review.md) | Review the migrated rules with the owner | testing | P1 | T10 | R-007, R-021 |
| [T14](../../tasks/T14-docs-and-closeout.md) | Document rules and close the project | documentation | P0 | T12, T13 | R-016, R-023 |

## Dependency Analysis

**Provisional critical path**: T01 → T02 → T03 → T04 → T10 → T12 → T14

Parallel tracks: after the contract (T02), the skill and its writer (T03, T04), the checks and citations (T05, then T06 and T07), the trace-only references (T08) and the classification of the existing rules with the owner (T09) run in parallel; the migration (T10) joins them. `edps-plan-buildschedule` computes the real critical path once estimates exist.

### Requirement Coverage

| Requirement | Tasks |
|---|---|
| R-001 | T01, T09 |
| R-002 | T01, T08 |
| R-003 | T01, T02, T10 |
| R-004 | T01, T02, T03 |
| R-005 | T01, T05, T10 |
| R-006 | T03, T05, T09 |
| R-007 | T01, T08, T13 |
| R-008 | T03 |
| R-009 | T04 |
| R-010 | T03 |
| R-011 | T06, T07 |
| R-012 | T05, T06, T12 |
| R-013 | T08 |
| R-014 | T08 |
| R-015 | T09, T10 |
| R-016 | T11, T12, T14 |
| R-017 | T02, T04, T10 |
| R-018 | T01, T09 |
| R-019 | T01, T02, T05 |
| R-020 | T08 |
| R-021 | T10, T13 |
| R-022 | T06, T07 |
| R-023 | T03, T04, T11, T14 |
| R-024 | T01, T12 |

## Risk Assessment

| Task | Risk | Mitigation |
|---|---|---|
| T01 | The format grows into a rule language | Keep rules as plain statements (R-024); only the fields R-004 and R-019 name |
| T02 | Changing the contract breaks existing rounds | Additive only: a model with no rules changes nothing |
| T03 | Extraction picks up project-only constraints | Apply R-018's scope rule; project constraints stay in goals |
| T04 | Moving the section breaks the tools that use its heading | Keep the heading as the pointer, or update every user of it in the same task |
| T05 | The report format changes | Add findings only; keep the report shape |
| T06 | Citations change the models' shapes | Citations are optional fields and inline IDs (R-024) |
| T07 | Lifecycle tables become hard to read | Cite by ID only; the statement stays in rules.md |
| T08 | The check is too vague to automate | Check only what can be decided from the text; the rest is the owner review in T13 |
| T09 | Judgement on 63 statements takes the owner's time | Group by model and show only the doubtful ones in detail |
| T10 | Migration changes more than the rules | Diff the orgModel and keep changes to the rules and pointers |
| T11 | The description cap of 1,024 characters | Run the full suite, which checks it |
| T12 | Tests depend on this orgModel | Use the worked example and fixtures |
| T13 | Feedback reopens the design | Keep refinements within the design; larger changes become new tasks |
| T14 | Docs drift from the scripts | Run the documented commands as part of the check |
