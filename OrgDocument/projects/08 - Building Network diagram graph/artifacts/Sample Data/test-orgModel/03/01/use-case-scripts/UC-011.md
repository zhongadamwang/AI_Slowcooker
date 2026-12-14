# Use Case Script — Unlock Confirmed Package Before Start (UC-011)

**Actor**: Job Supervisor (A-001)
**Goal**: The Job Supervisor reopens a Confirmed package to change it before the job starts, then confirms it again
**System Boundary**: eService Express Operations (BND-00-eServiceExpressOperations, software)
**Hierarchy Level**: 1
**Requirement References**: R-027, R-054, R-064, R-065, R-092

## Changelog
- v1.0 (2026-11-25): Initial generation from REQ-ADD-001
- v1.1 (2026-11-26): Unlock returns the job to Pending, and the change request prompt is a later phase (REQ-CHG-005)
- v1.2 (2026-11-26): Started is set on the HMI by the Field Operator, and telling eService Express is later-phase work (REQ-CHG-006)
- v1.3 (2026-11-26): Started has flag value 18, and Job Set Up and the package stay read-only from Pumping Completed on (REQ-CHG-007)
- v2.0 (2026-11-28): Applied REQ-CHG-009 and REQ-CHG-011. Release one receives no events, so eService Express cannot tell that the job has started and cannot prevent Unlock afterwards; the owner accepted this as a known issue (R-092). Reconfirming creates a new revision (R-054). R-066 (change-request prompt) is later phase and was removed.

## Trigger
The Job Supervisor finds that a Confirmed package needs a change, and the job is meant not to have started.

## Preconditions
- The job status is Confirmed (UC-004)
- The Job Supervisor knows the job has not started (eService Express does not receive Started in release one)

## Main Flow
1. The Job Supervisor presses Unlock on the package in eService Express.
2. eService Express returns the job status to Pending (11) and unlocks the Job Set Up sections and the package (R-064, R-065).
3. The Job Supervisor changes the recipe values, unit shares or WITS selections in eService Express. Package values are changed only here (R-027).
4. The Job Supervisor reviews the change and confirms and locks the package again, which creates a new revision (UC-004, R-054).

## Alternative / Exception Paths
- **The job has in fact started (step 1)**: eService Express still shows Confirmed and allows Unlock. A change after start can reach SCMDC as a new revision; this is the known issue the owner accepted (R-092). The Job Supervisor avoids unlocking once the job has started.
- **The job is Ready or Transmitted locally (step 1)**: The job is read-only and Unlock is not available (R-064).

## Postconditions
- The job returns to Confirmed after the new confirmation, with a new revision locked

## UI References
- Steps 1 to 4 → Screen SCR-002 (Recipe Package, Confirm and Lock Package section) / UIModelEntry UME-002
- Steps 2 and 3 → Screen SCR-001 (Job Set Up, section lock states) / UIModelEntry UME-001
