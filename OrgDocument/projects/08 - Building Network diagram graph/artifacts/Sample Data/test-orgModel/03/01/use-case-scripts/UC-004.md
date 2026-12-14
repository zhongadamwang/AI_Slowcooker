# Use Case Script — Confirm and Lock Recipe Package (UC-004)

**Actor**: Job Supervisor (A-001), the Field Supervisor. Only this person changes and confirms the package (R-027, R-054)
**Goal**: The Job Supervisor confirms the reviewed package so that a new revision is locked, the job status becomes Confirmed and SCMDC can read the package
**System Boundary**: eService Express Operations (BND-00-eServiceExpressOperations, software)
**Hierarchy Level**: 1
**Requirement References**: R-002, R-003, R-027, R-029, R-039, R-054, R-064, R-065, R-067, R-082, R-092

## Changelog
- v1.0 (2026-11-24): Initial generation
- v1.1 (2026-11-25): The package is saved to a shared table that SCMDC reads, the job status becomes Confirmed, Unlock is possible before the job starts, partial transfer is removed (REQ-CHG-003, REQ-ADD-001)
- v1.2 (2026-11-26): The pre-confirm status is Pending. A unit over the 30-step limit blocks confirmation (assumption). The SCMDC notice is a later phase (REQ-CHG-005)
- v1.3 (2026-11-26): A unit over the 30-step limit drops the steps after the 30th with a warning, and confirmation stays allowed (REQ-CHG-006)
- v2.0 (2026-11-28): Applied REQ-CHG-009 and REQ-CHG-011. Each confirmation creates a new revision and SCMDC uses the highest confirmed revision; there is no concurrency lock (R-054). Confirmation is blocked by pressure blocks and by target shares that do not total 100%; missing required fields, out-of-range pressures and dropped units or steps only warn. Release one receives no events, so Started is not shown in eService Express and Unlock after the job starts cannot be prevented (R-064, R-092). The field operator also confirms the procedure on the HMI (R-082). R-068 was removed because no notice exists in release one.

## Trigger
The Job Supervisor has finished review, pressure validation and the unit-target check and decides to confirm the package (process.md step 4).

## Preconditions
- The job is an operational job, not a Pressure Test or Benchmark job (R-067)
- UC-001 review is complete
- Pressure data has no blocking issue (UC-002)
- Unit target shares total 100% (UC-003)
- The job status is Pending

## Main Flow
1. The Job Supervisor presses Confirm and Lock Package in the eService Express UI.
2. eService Express shows any outstanding warnings (missing required fields, pressures outside the usual range, a bypassed low-test value, units or steps dropped) and the Job Supervisor confirms with them.
3. The Recipe Package Workflow confirms the package, locks it as a new revision of the RecipePackage (ENT-002) and sets the job status Confirmed (12). All Job Set Up sections lock (R-054, R-064).
4. eService Express saves the locked package, with expected counts, a completion marker and a UTC ISO 8601 synchronization time, in the JobProcedure table of the local database that SCMDC reads (R-003, R-029, R-052). The detailed boundary behavior is in the RecipeWorkflow boundary's UC-002 and UC-003.
5. SCMDC reads the highest confirmed revision for the ticket and transfers the job and step values through the PLC to the HMI (R-003, R-054).
6. The package becomes available to the Field Operator, who confirms the procedure on the HMI before execution (UC-007, R-082).

## Alternative / Exception Paths
- **Confirmation is blocked (step 1)**: A blocking pressure condition returns the Job Supervisor to UC-002; target shares that do not total 100% return them to UC-003.
- **The Job Supervisor needs a change before the job starts (after step 3)**: The Job Supervisor unlocks the package, which returns the job to Pending, changes it and confirms it again as a new revision (UC-011, R-065).
- **The job has started (after step 3)**: eService Express receives no Started event in release one, so it still shows Confirmed and Unlock stays available. Unlocking after start is a known issue the owner accepted (R-064, R-092).
- **A newer program revision appears after the lock (step 3)**: It is not synchronized into the active job. Needed changes are made manually on the HMI (R-039, R-053).
- **Two confirmations happen close together (step 3)**: There is no concurrency lock; the latest confirmed revision wins. Single-editor operation is an assumption (R-054).
- **The package does not reach the HMI (steps 4–5)**: eService Express receives no SCMDC notice in release one. The Field Supervisor may authorize manual HMI operation (UC-008, R-053).

## Postconditions
- A new revision is locked and the job status is Confirmed
- The package is available to SCMDC only after this confirmation (R-002)
- The HMI makes the confirmed recipe available to the Field Operator

## UI References
- Steps 1 to 3 → Screen SCR-002 (Recipe Package, Confirm and Lock Package section) / UIModelEntry UME-002
