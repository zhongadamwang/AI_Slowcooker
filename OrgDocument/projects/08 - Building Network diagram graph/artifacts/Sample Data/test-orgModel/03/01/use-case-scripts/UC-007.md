# Use Case Script — View Recipe on HMI (UC-007)

**Actor**: Field Operator (or authorized Job Supervisor) (A-002)
**Goal**: The Field Operator views the confirmed recipe on the HMI and confirms the job procedure before pumping
**System Boundary**: eService Express Operations (BND-00-eServiceExpressOperations, software)
**Hierarchy Level**: 1
**Requirement References**: R-004, R-005, R-039, R-040, R-053, R-082, R-094

## Changelog
- v1.0 (2026-11-24): Initial generation
- v2.0 (2026-11-28): Applied REQ-CHG-011. The Field Operator also confirms the job procedure on the HMI before execution, in addition to the Field Supervisor's confirmation in eService Express (R-082). A missing recipe leads to the agreed manual fallback (R-053).

## Trigger
The Field Operator prepares to pump a job and opens its recipe on the HMI (process.md step 7).

## Preconditions
- The package was confirmed and locked, and SCMDC delivered it through the PLC to the HMI (UC-004)
- The Field Operator, or an authorized Job Supervisor in that role, can reach the HMI

## Main Flow
1. The Field Operator opens the current job on the HMI.
2. The HMI shows the confirmed recipe: stages in the shared sequence with original step numbers, per-unit values and pressure values (R-004, R-005).
3. The Field Operator checks the recipe for the participating units.
4. The Field Operator confirms the job procedure on the HMI before execution (R-082).

## Alternative / Exception Paths
- **The recipe has not arrived (step 1)**: The Field Operator asks the Job Supervisor to check that the package was saved (UC-006). If it is still unavailable, the Field Supervisor may authorize manual HMI operation (UC-008, R-053).
- **The unit reconnects with a different program revision (step 1)**: The Data Collector compares the controller's program revision with its own and downloads the recipe only when they differ (R-040).
- **A newer program revision exists in eService (step 2)**: The HMI keeps the locked package. Needed changes are made manually on the HMI (R-039, R-053).
- **Empty values (step 2)**: A value sent as NULL is shown empty; the Field Operator enters it if the stage needs it (UC-008, R-094).

## Postconditions
- The Field Operator has seen and confirmed the job procedure on the HMI
- No change has been made to the recipe
