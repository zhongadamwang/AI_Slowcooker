# Use-Case Model — eService Express Operations

**Boundary ID**: BND-00-eServiceExpressOperations
**Boundary Type**: software
**Hierarchy Level**: 1
**Generated**: 2026-11-25T23:50:00Z; **Revised**: 2026-11-28

**Source analysis**: PRJ-01 [requirements.json](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Analysis/requirements.json) (v2.0, R-001 to R-094), the answered integration decisions (Q1–Q9), REQ-CHG-001 to REQ-CHG-011, REQ-ADD-001, SCOPE-CHG-001, [exchange contract v1](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Analysis/exchange-contract-v1.md), and this boundary's [process](process.md), [domain model](domain-model.md) and [collaboration](collaboration.md).

## Changelog
- v1.0 (2026-11-24): Initial generation. Release 1 is outbound-only, so the later-release return path has no use case.
- v1.1 (2026-11-25): Applied REQ-CHG-003, REQ-CHG-004 and REQ-ADD-001. UC-003 and UC-006 retitled and rewritten, UC-004 and UC-005 updated, UC-011 added.
- v1.2 (2026-11-26): Applied REQ-CHG-005. UC-006 retitled Check Saved Package, the pre-confirm status is Pending.
- v1.3 (2026-11-26): Applied REQ-CHG-006. UC-003 drops steps after the 30th with a warning, and Started is set on the HMI.
- v1.4 (2026-11-26): Applied REQ-CHG-008. The package table is named JobProcedure, notices go to the JobProgress table in a later phase, and InProgress is deprecated from this scope.
- v2.0 (2026-11-28): Applied REQ-CHG-009, REQ-CHG-010, SCOPE-CHG-001 and REQ-CHG-011 (exchange contract v1, requirements v2.0). UC-001 to UC-008 and UC-011 rewritten to the contract: stage types and required-field warnings, pressures entered upstream with approved block and warning rules, whole-number target shares with a round-down split, the three-unit warning, a new revision on each confirm, no events received in release one (post-start unlock is a known issue), the operator's HMI confirmation, index 23 for the Rate Source and the agreed manual fallback. UC-009 is deferred (status `deferred`, ID kept). Merged R-026 and R-044 and the later-phase R-066 and R-068 references were replaced or removed where the flow no longer uses them. Use-case and actor IDs are unchanged.

### Job Supervisor *(A-001)*
**Kind**: human
**Interaction**: direct

### Field Operator (or authorized Job Supervisor) *(A-002)*
**Kind**: human
**Interaction**: direct

### Pason / NOV *(A-003)*
**Kind**: external-system
**Interaction**: automated

SCMDC, the HMI, the PLC and the WITS box are inside this boundary (the SCM Control System), so they are not actors here.

## Use Cases

### Review Job Procedure and Recipe *(UC-001)*
**Goal**: The Job Supervisor reviews the imported procedure and recipe against the job program before confirming the package
**Primary Actor**: Job Supervisor (A-001)
**Script**: [use-case-scripts/UC-001-review-job-procedure-and-recipe.md](use-case-scripts/UC-001-review-job-procedure-and-recipe.md)
*(Ref: R-001, R-005, R-008, R-012 to R-020, R-022, R-054, R-062, R-089, R-093, R-094)*

### Validate Pressure Data *(UC-002)*
**Goal**: The Job Supervisor verifies the low-test, high-test and job-maximum pressures so that invalid or missing values are corrected before confirmation
**Primary Actor**: Job Supervisor (A-001)
**Script**: [use-case-scripts/UC-002-validate-pressure-data.md](use-case-scripts/UC-002-validate-pressure-data.md)
*(Ref: R-010, R-011, R-049, R-059, R-060, R-061, R-093)*

### Review Unit Targets and Step Counts *(UC-003)*
**Goal**: The Job Supervisor sets each unit's target share and checks each unit's step count against the 30-step limit before confirming, and sees a warning when units or steps are dropped
**Primary Actor**: Job Supervisor (A-001)
**Script**: [use-case-scripts/UC-003-review-unit-targets-and-step-counts.md](use-case-scripts/UC-003-review-unit-targets-and-step-counts.md)
*(Ref: R-006, R-007, R-009, R-020, R-043, R-045, R-046)*

### Confirm and Lock Recipe Package *(UC-004)*
**Goal**: The Job Supervisor confirms the reviewed package so that a new revision is locked, the job status becomes Confirmed and SCMDC can read the package
**Primary Actor**: Job Supervisor (A-001)
**Script**: [use-case-scripts/UC-004-confirm-and-lock-recipe-package.md](use-case-scripts/UC-004-confirm-and-lock-recipe-package.md)
*(Ref: R-002, R-003, R-027, R-029, R-039, R-054, R-064, R-065, R-067, R-082, R-092)*

### Select WITS Configuration *(UC-005)*
**Goal**: The Job Supervisor supplies the per-job WITS unit, index and selection values that SCMDC keeps reading from the shared data
**Primary Actor**: Job Supervisor (A-001)
**Script**: [use-case-scripts/UC-005-select-wits-configuration.md](use-case-scripts/UC-005-select-wits-configuration.md)
*(Ref: R-031, R-058)*

### Check Saved Package *(UC-006)*
**Goal**: The Job Supervisor sees when the package was saved to the JobProcedure table, with its revision, expected counts and completion marker. The SCMDC notice is a later phase
**Primary Actor**: Job Supervisor (A-001)
**Script**: [use-case-scripts/UC-006-check-saved-package.md](use-case-scripts/UC-006-check-saved-package.md)
*(Ref: R-052, R-053, R-057, R-068)*

### View Recipe on HMI *(UC-007)*
**Goal**: The Field Operator views the confirmed recipe on the HMI and confirms the job procedure before pumping
**Primary Actor**: Field Operator (or authorized Job Supervisor) (A-002)
**Script**: [use-case-scripts/UC-007-view-recipe-on-hmi.md](use-case-scripts/UC-007-view-recipe-on-hmi.md)
*(Ref: R-004, R-005, R-039, R-040, R-053, R-082, R-094)*

### Edit Permitted Values Before Pumping *(UC-008)*
**Goal**: The Field Operator adjusts the permitted recipe values on the HMI before pumping starts, or programs the whole job when the Field Supervisor authorizes manual operation
**Primary Actor**: Field Operator (or authorized Job Supervisor) (A-002)
**Script**: [use-case-scripts/UC-008-edit-permitted-values-before-pumping.md](use-case-scripts/UC-008-edit-permitted-values-before-pumping.md)
*(Ref: R-019, R-024, R-025, R-027, R-046, R-053, R-090, R-091)*

### Review Targets After Unit Reconnect *(UC-009)* — DEFERRED
**Status**: Deferred to a later release by SCOPE-CHG-001 (R-085); not part of release one
**Goal**: The Job Supervisor reviews the targets of an assigned unit that reconnected
**Primary Actor**: Job Supervisor (A-001)
**Script**: [use-case-scripts/UC-009-review-targets-after-unit-reconnect.md](use-case-scripts/UC-009-review-targets-after-unit-reconnect.md)
*(Ref: R-085, R-040, R-063)*

### Receive Job WITS Data *(UC-010)*
**Goal**: Pason / NOV receives WITS data from the WITS box that was configured from the job's eService selections
**Primary Actor**: Pason / NOV (A-003)
**Script**: [use-case-scripts/UC-010-receive-job-wits-data.md](use-case-scripts/UC-010-receive-job-wits-data.md)
*(Ref: R-031, R-056, R-058)*

### Unlock Confirmed Package Before Start *(UC-011)*
**Goal**: The Job Supervisor reopens a Confirmed package to change it before the job starts, then confirms it again
**Primary Actor**: Job Supervisor (A-001)
**Script**: [use-case-scripts/UC-011-unlock-confirmed-package-before-start.md](use-case-scripts/UC-011-unlock-confirmed-package-before-start.md)
*(Ref: R-027, R-054, R-064, R-065, R-092)*

## Not Modeled as Use Cases

- **Later-release return path** (R-021, R-025 return, R-028, R-030, R-041, R-042, R-051, R-055): HMI-to-eService return, actual volumes, stage times and history are deferred beyond release 1.
- **Quality constraints** (R-037, R-038, R-047, R-048): the PLC update cadence, the 40 KB receive cache, the 10 s query cycle and the 15 s delivery target apply across the use cases. They belong in test cases, not scenarios, and are non-binding until T08 measures them.
- **Later phase** (R-023 origin, R-066 change-request prompt, R-068 SCMDC notices, R-085 unit assignment and reconnect): no release-one flow uses them.
- **Out of scope** (R-032 to R-036, R-056 downstream handling, R-059): SCMDC-side WITS processing and HMI safety control are outside this integration.

## Open Items Carried Into the Scripts

All T01 contract decisions are closed (REQ-CHG-011). Remaining:
- The timing and cache figures and the HMI non-disruption check are measured in T08 (R-037, R-038, R-047, R-048, R-057).
- Single-editor operation is assumed and not enforced; there is no concurrency lock (R-054).
- Unlock after the job starts cannot be prevented in release one; the owner accepted this (R-092).
- The project owner answered for the domain owners; no separate sign-off from Engineering/Operations, Controls or the SCMDC/WITS interface owner is recorded (REQ-CHG-011).

---
**Traceability**: Every use case traces to its boundary, a primary actor, and one or more requirements
**Generated**: 2026-11-24T16:10:00Z
