# Task Breakdown Structure

## Project Overview
- **Project**: PRJ-14 Add state machine
- **Generated**: 2026-12-25
- **Tasks**: 12 (T01-T12), in 5 phases
- **Sources**: [requirements](requirements.md) R-001 to R-021, [goals](goals.md) SC-001 to SC-006
- **Estimates**: not yet; `edps-plan-estimateeffort` fills them

## Phase Breakdown

### Phase 1 - Design

Settle with the owner how a lifecycle is written, linked to messages and checked, with worked examples.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T01](../../tasks/T01-lifecycle-design.md) | Design the lifecycle notation and the checks | design | P0 | — | R-001, R-005, R-006, R-007, R-008, R-009, R-010, R-015, R-016, R-021 |

### Phase 2 - The Lifecycle Skill

Build the new skill: read and check lifecycles, compare them with the messages, find the entities that need one, and propose drafts. Starts after Phase 1 - Design.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T02](../../tasks/T02-read-and-check.md) | Read and check lifecycles | development | P0 | T01 | R-003, R-007, R-018, R-020, R-021 |
| [T03](../../tasks/T03-message-checks.md) | Compare lifecycles with the messages | development | P0 | T02 | R-008, R-010, R-011, R-012, R-013, R-014 |
| [T04](../../tasks/T04-which-entities.md) | Find the entities that need a lifecycle | development | P1 | T02 | R-015, R-016 |
| [T05](../../tasks/T05-propose-lifecycles.md) | Propose draft lifecycles | development | P1 | T03, T04 | R-017, R-021 |

### Phase 3 - Integration

Keep lifecycles when the existing skills rewrite a model, and catalogue the new skill with its gate. Starts after Phase 2 - The Lifecycle Skill.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T06](../../tasks/T06-keep-lifecycles.md) | Existing skills keep lifecycles and run the check | integration | P1 | T02 | R-019, R-021 |
| [T07](../../tasks/T07-gate-and-catalogue.md) | Gate, catalogue and suite for the new skill | integration | P1 | T03, T04, T05 | R-020 |

### Phase 4 - This Organization's Lifecycles

Confirm with the owner which of this organization's entities need a lifecycle, then write and check them. Starts after Phase 3 - Integration.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T08](../../tasks/T08-confirm-entities.md) | Confirm which of this organization's entities need a lifecycle | deployment | P0 | T04 | R-004, R-016 |
| [T09](../../tasks/T09-write-lifecycles.md) | Write and check this organization's lifecycles | deployment | P0 | T05, T06, T08 | R-002, R-004, R-008, R-009, R-011, R-012 |

### Phase 5 - Verify and Release

Test, review with the owner, document and close. Starts after Phase 4 - This Organization's Lifecycles.

| Task | Title | Category | Priority | Depends on | Requirements |
|---|---|---|---|---|---|
| [T10](../../tasks/T10-tests.md) | Tests across the skills | testing | P0 | T06, T07, T09 | R-013, R-018, R-019, R-020 |
| [T11](../../tasks/T11-owner-review.md) | Review the lifecycles with the owner | testing | P1 | T09 | R-001, R-002, R-009 |
| [T12](../../tasks/T12-docs-and-closeout.md) | Document the lifecycles and close the project | documentation | P0 | T07, T10, T11 | R-003, R-020 |

## Dependency Analysis

**Provisional critical path**: T01 → T02 → T03 → T05 → T09 → T11 → T12

Parallel tracks: after the reader and checker (T02), the message checks (T03), the entity list (T04) and the existing skills (T06) run in parallel; confirming this organization's list (T08) needs only T04; the gate (T07) follows the skill's commands. `edps-plan-buildschedule` computes the real critical path once estimates exist.

### Requirement Coverage

| Requirement | Tasks |
|---|---|
| R-001 | T01, T11 |
| R-002 | T09, T11 |
| R-003 | T02, T12 |
| R-004 | T08, T09 |
| R-005 | T01 |
| R-006 | T01 |
| R-007 | T01, T02 |
| R-008 | T01, T03, T09 |
| R-009 | T01, T09, T11 |
| R-010 | T01, T03 |
| R-011 | T03, T09 |
| R-012 | T03, T09 |
| R-013 | T03, T10 |
| R-014 | T03 |
| R-015 | T01, T04 |
| R-016 | T01, T04, T08 |
| R-017 | T05 |
| R-018 | T02, T10 |
| R-019 | T06, T10 |
| R-020 | T02, T07, T10, T12 |
| R-021 | T01, T02, T05, T06 |

## Risk Assessment

| Task | Risk | Mitigation |
|---|---|---|
| T01 | Lifecycles drawn for the example become the design for all entities | Keep the examples as examples; the rules decide, and T09 writes the rest |
| T02 | Mermaid's state diagram syntax is broad | Support the subset the design names and report anything else as unreadable, never silently drop it |
| T03 | Message text changes and breaks the links | The warning names the message and the closest transition, so fixing it is quick |
| T04 | The rule lists almost every entity, since most are written by some message | Show the reason per entity so the owner can rule out many at once |
| T05 | Drafts look final and are accepted without thought | Mark drafts as proposed; the owner reviews each in T09 |
| T06 | A skill rewrites the whole domain-model.md | Test with a fixture that has a lifecycle, in each writing skill |
| T07 | The description cap of 1,024 characters | Run the full suite, which checks it |
| T08 | Too many entities to review one by one | Group them by model and reason |
| T09 | Lifecycles expose messages that are inconsistent today | Record each as a finding; fix the model only with the owner's agreement |
| T10 | Tests depend on this orgModel | Use fixtures; check the real orgModel only when present |
| T11 | Feedback reopens the design | Keep refinements within the design; larger changes become new tasks |
| T12 | Docs drift from the scripts | Run the documented commands as part of the check |
