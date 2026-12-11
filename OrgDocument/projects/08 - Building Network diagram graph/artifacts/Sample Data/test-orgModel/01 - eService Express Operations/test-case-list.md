<!-- Identifier: TCL-01 -->
<!-- Last Updated: 2026-11-19 -->

# Test Case List: eService Express Operations

## Test Coverage Overview

Process-level test references for the outbound first-release recipe exchange from eService Express to SCMDC and the HMI. All cases are **planned and not executed**. Expected results come from the answered integration decision questionnaire (Q1–Q9) and the PRJ-01 requirements. Individual test-case files are not yet created in [test-cases/](test-cases/main.md).

## Test Cases

| TC ID | Test Category | Title | Priority | Source Requirement |
|-------|---------------|-------|----------|-------------------|
| tc-01-001 | Functional | Supervisor reviews imported procedure and recipe against the job program before confirmation | High | R-001, R-061 |
| tc-01-002 | Functional | Recipe is unavailable to SCMDC until the supervisor confirms | High | R-002, R-003 |
| tc-01-003 | Functional | Lock uses the latest confirmed revision, and later program revisions are not synchronized | High | R-039, R-054 |
| tc-01-004 | Functional | A change after confirmation and before lock requires reconfirmation | High | R-027 |
| tc-01-005 | Functional | Procedure order and original step numbers, including gaps after filtering, are preserved | High | R-005 |
| tc-01-006 | Functional | Units are identified by unit number, up to three units per ticket | High | R-007, R-008, R-009, R-063 |
| tc-01-007 | Functional | Stage-type IDs follow the confirmed mapping | Medium | R-022 |
| tc-01-008 | Functional | Recipe data fields and per-stage, per-unit target volumes are included | High | R-013, R-014, R-015, R-016, R-017, R-018, R-019, R-020, R-062 |
| tc-01-009 | Functional | Non-displacement volume is split evenly, displacement starts at zero, and mismatched totals warn | Medium | R-045, R-046 |
| tc-01-010 | Functional | Pressure values and job-maximum calculation | High | R-010, R-011 |
| tc-01-011 | Exception | Pressure validation: warning, bypass, and blocking cases | High | R-060, R-061 |
| tc-01-012 | Exception | Over-capacity job requires explicit acceptance of partial transfer | High | R-006, R-043, R-044 |
| tc-01-013 | Integration | Package delivery carries expected counts and a completion marker | High | R-052 |
| tc-01-014 | Exception | Interrupted transfer is not shown as complete and the supervisor can retry manually | High | R-052 |
| tc-01-015 | Integration | Reconnect compares program revisions and downloads only when they differ | Medium | R-040 |
| tc-01-016 | Functional | HMI displays the confirmed recipe and allows only permitted pre-pump edits | High | R-004, R-024 |
| tc-01-017 | Functional | Stage-level origin and changed fields are recorded before lock | Medium | R-023 |
| tc-01-018 | Functional | Synchronization time is UTC ISO 8601 | Medium | R-029 |
| tc-01-019 | Integration | eService WITS configuration is sent as JSON unit, index, and selection values | High | R-031, R-058 |
| tc-01-020 | Compliance | Release 1 is outbound only: no return path, actuals, or history | Medium | R-021, R-025, R-026, R-028 |
| tc-01-021 | Performance | 3 units × 30 steps per unit fits the 40 KB recipe receive cache | High | R-006, R-007, R-038, R-044 |
| tc-01-022 | Performance | SCMDC queries eService every 10 s and delivery completes within 15 s of confirmation | High | R-047, R-048 |
| tc-01-023 | Performance | Exchange does not interrupt HMI operation or the PLC update cadence | High | R-037, R-057 |
| tc-01-024 | Functional | Reconnected unit's assignment is restored automatically and the supervisor reviews its targets | High | R-009, R-063 |

## Acceptance Criteria

- **tc-01-001 to tc-01-004**: The supervisor can compare the imported job to the program. No recipe reaches SCMDC before confirmation. The lock uses the latest confirmed revision. A change after confirmation and before lock forces reconfirmation.
- **tc-01-005 to tc-01-009**: HMI order and step numbers match the confirmed package, including original numbers after filtering. Unit number is the identifier, and a connected PLC-detected unit is added to the unit selection by eServiceExpress. Stage-type IDs: low-pressure test 1; high-pressure test 2; Preflush 3 (variants 12–21); Spacer 4; Cement Lead 1–4 5–8; Tail 9; Plug 10; Displacement 11 (variants 22–25). Even allocation uses 0.1 m3 with the remainder on the last unit. Displacement targets start at zero.
- **tc-01-010 and tc-01-011**: Job maximum = high-test pressure / 1.11 to 0.01 MPa, rounded down. Missing low-test warns and may be bypassed. Missing high-test or job-maximum blocks and requires engineering contact. Zero or negative values block. Low-test outside 5–8 MPa warns without blocking. High-test and the job-specific value must be within 8–15 MPa inclusive. No other invalid cases were identified.
- **tc-01-012**: More than 30 steps per unit raises a warning. Only supported steps transfer, and only after explicit supervisor acceptance. No silent truncation.
- **tc-01-013 to tc-01-015**: Receipt can be verified against the expected counts and the completion marker. An incomplete package is never presented as complete. The supervisor compares the HMI job with the confirmed package and retries manually. No eService acknowledgement is required.
- **tc-01-016 to tc-01-018**: Only permitted pre-pump fields can be edited on the HMI. Origin is a stage-level flag plus the changed-field list, stored in eService before lock. Synchronization time carries a trailing Z and at least one-second precision.
- **tc-01-019 and tc-01-020**: JSON values use pressure selectors 7, 14 and 21, Unit 3 indices 18–21, and stage-total/rate selector 22. eService applies no extra validation, because the UI offers only valid indices. Downstream WITS behavior is outside this test scope. Release 1 contains no HMI-to-eService return, actuals, history, or delivery status.
- **tc-01-021 to tc-01-023**: The 40 KB recipe receive cache, 10 s query cycle, and 15 s limit from eService confirmation through SCMDC to the HMI are accepted targets and are **not yet measured**. HMI operation is not interrupted. An HMI alert and an explicit update button avoid concurrency.
- **tc-01-024**: When an assigned unit reconnects, its unit assignment is restored without supervisor action, and its targets are presented to the supervisor for review (REQ-CHG-001). The review mechanism is not specified, so the pass condition for the review step is provisional.

## Test Categories

- **Functional**: Core recipe review, confirmation, lock, and package content.
- **Integration**: Delivery, reconnect behavior, and WITS configuration exchange.
- **Exception**: Pressure validation, capacity overflow, and interrupted transfer.
- **Performance**: Capacity, query cadence, delivery time, and non-interference with HMI operation.
- **Compliance**: First-release scope boundary.

## Not Yet Testable

These items have no agreed acceptance criteria, so no test case is defined for them:

- **Manual fallback (R-053)**: prerequisites, safe transition, and responsible roles are not agreed.
- **Failed-confirmation message (R-061)**: the exact message is not specified; only an empty step selection on the HMI was given.
- **Review mechanism for reconnected units (REQ-CHG-001)**: how the supervisor is prompted, and whether pumping or transfer is blocked until review, are not specified.
- **SCMDC-to-PLC leg capacity**: REQ-CHG-002 treats the 2 KB PLC cache as outside this project. Task T08 must still confirm with the I&C Developer that the SCMDC-to-PLC-to-HMI leg does not constrain the recipe.
- **Later-release behavior**: actual volumes, corrections, job-close finalization, history, and stage-time return.

## Validation Criteria

Each case needs a named owner and a measured or observed result before it counts as passed. Requirement coverage is complete only when every in-scope MVP requirement maps to a passing case or a recorded blocker. The task breakdown assigns this to T09 and the qualification measurements to T08.