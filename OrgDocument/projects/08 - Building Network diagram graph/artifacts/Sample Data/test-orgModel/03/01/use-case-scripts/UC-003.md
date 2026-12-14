# Use Case Script — Review Unit Targets and Step Counts (UC-003)

**Actor**: Job Supervisor (A-001)
**Goal**: The Job Supervisor sets each unit's target share and checks each unit's step count against the 30-step limit before confirming, and sees a warning when units or steps are dropped
**System Boundary**: eService Express Operations (BND-00-eServiceExpressOperations, software)
**Hierarchy Level**: 1
**Requirement References**: R-006, R-007, R-009, R-020, R-043, R-045, R-046

## Changelog
- v1.0 (2026-11-24): Initial generation as "Resolve Capacity and Unit Targets"
- v1.1 (2026-11-25): Retitled. Partial transfer removed because SCMDC reads the package from a table (REQ-CHG-003)
- v1.2 (2026-11-26): The 30-step limit still applies. A unit over the limit blocks confirmation, which is an assumption to be confirmed (REQ-CHG-005)
- v1.3 (2026-11-26): Over-limit units keep their first 30 steps, the rest are dropped, and a warning replaces the block. Confirmation stays allowed (REQ-CHG-006)
- v2.0 (2026-11-28): Applied REQ-CHG-011 and SCOPE-CHG-001 (exchange contract v1, sections 4 and 6). The even 0.1 m³ split is replaced by whole-number target percentages that must total exactly 100%, with volumes rounded down to 0.01 m³ and the remainder on the last unit (R-045). More than three units now warns and sends the first three (R-007). Units are identified by unit number only (R-009). R-044 was merged into R-006, so it was replaced by R-043; R-020 was added.

## Trigger
The Job Supervisor prepares a package for a job with one or more participating units (process.md step 3).

## Preconditions
- The job's participating units are ticked in Job Set Up and identified by unit number (UnitAssignment, ENT-004) (R-009)
- The job's recipe steps have been reviewed (UC-001)

## Main Flow
1. eService Express lists the participating units by unit number and shows the number of operation steps for each unit (R-006, R-043).
2. eService Express shows a default target share per unit: 100% for one unit, 50/50 for two, 33/33/34 for three (R-045).
3. The Job Supervisor keeps or changes each share as a whole number from 0 to 100. eService Express shows the total (R-045).
4. eService Express splits each non-displacement stage target by the shares: every unit except the last gets its share rounded down to 0.01 m³, and the last unit gets the stage target minus the others. A 0% unit gets 0 (R-020, R-045).
5. eService Express sends each displacement-stage target as 0, with no split. The onsite volume is entered later on the HMI (R-046).
6. The Job Supervisor reviews the unit targets and continues to confirmation (UC-004).

## Alternative / Exception Paths
- **The shares do not total exactly 100% (step 3)**: Confirmation is blocked until the Job Supervisor corrects the shares (R-045).
- **More than three units participate (step 1)**: eService Express warns the Job Supervisor and sends only the first three units (R-007).
- **A unit has more than 30 operation steps (step 1)**: The steps after the 30th are dropped from the package and eService Express warns with the unit and the number of steps dropped. Confirmation stays allowed and the Job Supervisor checks the recipe manually. There is no partial transfer (R-006, R-043).
- **A unit connects or reconnects that is not ticked (any step)**: Assignment and reconnect behavior are deferred (R-085, UC-009). The Job Supervisor ticks units in Job Set Up only.

## Postconditions
- Each unit's step count has been shown against the 30-step limit, and any dropped units or steps have been warned about
- The target shares total 100%, unit targets are split with the stage total kept, and displacement targets are 0

## UI References
- Steps 1 to 6 → Screen SCR-002 (Recipe Package, Units and Targets section) / UIModelEntry UME-002
- Step 1 (more than three units) → Screen SCR-001 (Job Set Up, Units section) / UIModelEntry UME-001
