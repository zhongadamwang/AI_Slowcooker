<!-- Identifier: TCL-01 -->
<!-- Last Updated: 2026-12-08 -->

# Test Case List: eService Express Operations

## Test Coverage Overview

Process-level test references for the outbound first-release recipe exchange from eService Express to SCMDC and the HMI. All cases are **planned and not executed**. Expected results come from the answered integration decision questionnaire (Q1–Q9) and the PRJ-01 requirements. Individual test-case files are not yet created in [test-cases/](test-cases/main.md).

**2026-11-27:** [REQ-CHG-009](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Changes/2026-11-27-REQ-CHG-009-ui-review-release-one.md) supersedes conflicting historical expectations below. Split precision/displacement, pressure sources, fallback details and the release-risk disposition remain open. No case below is evidence of execution.

**2026-11-28:** [REQ-CHG-011](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Changes/2026-11-28-REQ-CHG-011-t01-contract-decisions.md) and the [exchange contract v1](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Analysis/exchange-contract-v1.md) close those items; the cases and criteria below follow them. SCOPE-CHG-001 defers unit assignment, so tc-01-024 and tc-01-029 are deferred. Only the T08 measurements remain open.

**2026-12-08:** Individual files now exist for [tc-01-006](test-cases/tc-01-006.md), [tc-01-019](test-cases/tc-01-019.md), [tc-01-025](test-cases/tc-01-025.md) (Job Set Up part), [tc-01-031](test-cases/tc-01-031.md) and [tc-01-032](test-cases/tc-01-032.md) (Job Set Up part). Each has numbered manual steps and a matching automated test in the eServiceExpress repo (`Source/eServiceExpress.UITests`, Playwright for .NET with NUnit). They are written, not executed. The remaining cases are still list entries only.

## Test Cases

| TC ID | Test Category | Title | Priority | Source Requirement |
|-------|---------------|-------|----------|-------------------|
| tc-01-001 | Functional | Supervisor reviews imported procedure and recipe against the job program before confirmation | High | R-001, R-061 |
| tc-01-002 | Functional | Recipe is unavailable to SCMDC until the supervisor confirms | High | R-002, R-003 |
| tc-01-003 | Functional | Each Confirm and Lock creates a new revision, SCMDC uses the highest confirmed revision, and later program revisions are not synchronized | High | R-039, R-054 |
| tc-01-004 | Functional | Unlock returns the job to Pending, and the changed package must be confirmed and locked again as a new revision | High | R-027, R-065 |
| tc-01-005 | Functional | Procedure order and original step numbers, including gaps after filtering, are preserved | High | R-005 |
| tc-01-006 | Functional | Units are identified by unit number; more than three units warns and only the first three are sent | High | R-007, R-008, R-009, R-063 |
| tc-01-007 | Functional | Stage type IDs are 2, 3, 4, 5, 6 and 99 (Other, up to 16 characters); pressure-test stages are excluded | Medium | R-022, R-089 |
| tc-01-008 | Functional | Recipe data fields and per-stage, per-unit target volumes are included, encoded to 0.01 with safe pump time as an integer and NULL for missing | High | R-013, R-014, R-015, R-016, R-017, R-018, R-019, R-020, R-062, R-093 |
| tc-01-009 | Functional | Whole-number target shares (defaults 50/50 and 33/33/34) must total 100%; volumes round down to 0.01 m³ with the remainder on the last unit; displacement is sent as 0 and not split | High | R-045, R-046 |
| tc-01-010 | Functional | Low, high and job-maximum pressures are taken from eService unchanged, with no calculation, whatever the pressure-test-required flag | High | R-010, R-011, R-049 |
| tc-01-011 | Exception | Pressure validation: the five blocking and three warning conditions with their approved messages | High | R-060, R-061 |
| tc-01-012 | Functional | A unit with more than 30 operation steps drops the steps after the 30th, shows a warning naming the unit and the dropped count, still allows confirmation, and offers no partial-transfer decision | Medium | R-006, R-043 |
| tc-01-013 | Integration | Confirmed package is saved in the JobProcedure table with expected counts and a completion marker, and SCMDC reads it | High | R-003, R-052 |
| tc-01-014 | Integration | Later phase: SCMDC writes a transfer-success notice and eService Express shows it as a field on the package, not as a job status | High | R-052, R-068 |
| tc-01-015 | Integration | Reconnect compares program revisions and downloads only when they differ | Medium | R-040 |
| tc-01-016 | Functional | HMI displays the recipe and supports the permitted pre-pump edits, approved outside the system | High | R-004, R-024, R-091 |
| tc-01-017 | Functional | Deferred: stage-level origin and changed fields are recorded before lock | Low | R-023 |
| tc-01-018 | Functional | Synchronization time is UTC ISO 8601 | Medium | R-029 |
| tc-01-019 | Integration | eService WITS configuration is saved as unit, index and selection values that SCMDC reads | High | R-031, R-058 |
| tc-01-020 | Compliance | Release 1 is outbound only: no return path, actuals, or history | Medium | R-021, R-025, R-028 |
| tc-01-021 | Performance | 3 units × 30 steps per unit fits the 40 KB recipe receive cache | High | R-006, R-007, R-038 |
| tc-01-022 | Performance | SCMDC queries eService every 10 s and delivery completes within 15 s of confirmation | High | R-047, R-048 |
| tc-01-023 | Performance | Exchange does not interrupt HMI operation or the PLC update cadence | High | R-037, R-057 |
| tc-01-024 | Functional | Deferred (SCOPE-CHG-001): reconnected unit's participation and target review | Low | R-085 |
| tc-01-025 | Functional | Confirm and Lock Package sets the status Confirmed and locks all Job Set Up sections | High | R-064 |
| tc-01-026 | Functional | Release one receives no event notifications; post-start package unlock remains possible and must be recorded as a known issue | High | R-064, R-065, R-092 |
| tc-01-027 | Compliance | Pressure Test and Benchmark jobs do not use the recipe exchange | Medium | R-067 |
| tc-01-028 | Functional | Later phase: after Pumping Completed is set by the SCMDC notification from the HMI, a change request prompt appears | Medium | R-066 |
| tc-01-029 | Functional | Deferred (SCOPE-CHG-001): connected but unassigned units in the Units section | Low | R-085 |
| tc-01-030 | Functional | Only the Field Supervisor can change and confirm the package | Medium | R-054 |
| tc-01-031 | Integration | Old DH Rate Pas and DH Rate Drv selections map to Rate1/Rate2; the Rate Source, including the 4-inch Coriolis choice, writes index 23 and index 22 is never written; SCMDC keeps reading the WITS flags | High | R-031 |
| tc-01-032 | Functional | The new statuses use the flag values Pending 11, Confirmed 12, Started 18 and Pumping Completed 19. Job Set Up and the package are read-only in Pumping Completed, Ready and Transmitted | High | R-064 |
| tc-01-033 | Scope | Release-one ordered stages cover pumping stages from pre-flush through displacement, including repeats | High | R-005, R-089 |
| tc-01-034 | Scope | Release one does not return HMI changes; future return covers all changes | High | R-025, R-090, R-091 |
| tc-01-035 | Functional | Required fields per stage type: a missing required value is sent as NULL and warns without blocking; fields that do not apply are NULL with no warning | High | R-019, R-094 |
| tc-01-036 | Functional | The field operator confirms the job procedure on the HMI before execution, in addition to the supervisor's confirmation in eService Express | High | R-082 |
| tc-01-037 | Functional | Manual fallback: the Field Supervisor authorizes manual HMI operation, the operator enters the full program, and a package arriving after a manual start is ignored for that job | High | R-053, R-090, R-091 |

## Acceptance Criteria

- **tc-01-001 to tc-01-004**: The supervisor can compare the imported job to the program. No recipe reaches SCMDC before confirmation. Each Confirm and Lock creates a new revision and SCMDC uses the highest. Unlock returns the job to Pending and the package must be confirmed again.
- **tc-01-005 to tc-01-009**: Verify original order and step numbers, unit numbers, the three-unit warning, stage type IDs, value encoding (R-093) and the target-share split: totals other than 100% block; for example a 10.00 m³ stage at 33/33/34 gives 3.30, 3.30 and 3.40 m³; a 0% unit gets 0; displacement is 0.
- **tc-01-010 and tc-01-011**: Pressures are sent unchanged. Blocks: high-test missing, job maximum missing, any pressure ≤ 0, low ≥ high, job maximum > high. Warnings: low-test missing (bypass allowed), low outside 5–8 MPa, high outside 8–15 MPa (endpoints valid). Messages match exchange contract v1, section 3.
- **tc-01-012**: A unit with more than 30 operation steps shows its count and a warning naming the unit and the number of steps dropped. The steps after the 30th are not in the saved package, expected counts show 30, and Confirm and Lock stays allowed. No partial-transfer warning or acceptance exists.
- **tc-01-013 to tc-01-015**: The package row in the JobProcedure table carries the revision, expected counts, a completion marker and the sync time. The SCMDC notice (tc-01-014) is a later phase and is not testable in release one.
- **tc-01-016 to tc-01-018**: Permitted pre-pump HMI edits work and are approved outside the system. Origin (tc-01-017) is deferred. The sync time is UTC ISO 8601 with a trailing Z.
- **tc-01-019 and tc-01-020**: WITS values use pressure selectors 7, 14 and 21, Unit 3 indices 18–21 and the Rate Source at index 23; index 22 is never written. Controls validates the configuration. Release one contains no HMI-to-eService return, actuals, history or delivery status.
- **tc-01-021 to tc-01-023**: The 40 KB recipe receive cache, 10 s query cycle, 15 s delivery and no disruption of the PLC cadence are non-binding targets until T08 measures them with Controls, who accept or revise them.
- **tc-01-024 and tc-01-029**: Deferred by SCOPE-CHG-001; not executed in release one.
- **tc-01-025 to tc-01-032**: Confirmed locks Job Set Up until Unlock. Release one receives no event notifications and cannot prevent a post-start unlock; this is a recorded known issue (R-092). Started/Pumping Completed notification and the change-request prompt are later phase. Ready and Transmitted are read-only when locally reached.
- **tc-01-033 to tc-01-037**: Pumping stages and repeats follow the release-one taxonomy; no HMI change return in release one; required-field warnings; the operator's HMI confirmation; manual fallback as authorized by the Field Supervisor.

## Test Categories

- **Functional**: Core recipe review, confirmation, lock, and package content.
- **Integration**: Delivery, reconnect behavior, and WITS configuration exchange.
- **Exception**: Pressure validation and the over-30-step drop with its warning.
- **Performance**: Capacity, query cadence, delivery time, and non-interference with HMI operation.
- **Compliance**: First-release scope boundary.

## Not Yet Testable

These items have no agreed acceptance criteria, so no test case is defined for them:

- **SCMDC-to-PLC leg capacity**: REQ-CHG-002 treats the 2 KB PLC cache as outside this project. T08 must still confirm with the I&C Developer that the SCMDC-to-PLC-to-HMI leg does not constrain the recipe. Steps after the 30th are dropped, which SCMDC has agreed to (S17).
- **SCMDC notice, Pumping Completed and change request**: later phase, so no test is defined beyond the provisional tc-01-014 and tc-01-028.
- **Status notices (REQ-CHG-008)**: SCMDC and Controls notices in the JobProgress table are later phase. InProgress is deprecated from this scope.
- **Unit assignment and reconnect behavior (R-085)**: deferred by SCOPE-CHG-001.
- **Later-release behavior**: actual volumes, corrections, job-close finalization, history, origin and stage-time return.

## Validation Criteria

Each case needs a named owner and a measured or observed result before it counts as passed. Requirement coverage is complete only when every in-scope MVP requirement maps to a passing case or a recorded blocker. The task breakdown assigns this to T09 and the qualification measurements to T08.