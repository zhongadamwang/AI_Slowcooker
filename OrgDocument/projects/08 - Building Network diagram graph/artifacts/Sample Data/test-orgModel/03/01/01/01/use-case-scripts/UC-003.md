# Use Case Script — Publish Locked Package to SCMDC (UC-003)

**Actor**: Recipe Package Workflow (A-001)
**Goal**: The Recipe Package Workflow saves the locked package and the selected WITS configuration in the JobProcedure table that SCMDC reads
**System Boundary**: RecipeWorkflow Boundary (BND-01-RecipeWorkflow, software)
**Hierarchy Level**: 3
**Requirement References**: R-003, R-006, R-007, R-029, R-031, R-052, R-053, R-068, R-093

## Changelog
- v1.0 (2026-11-24): Initial generation
- v1.1 (2026-11-25): "Publish" now means saving to the shared table that SCMDC reads. No partial transfer and no manual retry in the main flow (REQ-CHG-003)
- v1.2 (2026-11-26): The SCMDC notice is later phase, and the 30-step limit still applies (REQ-CHG-005)
- v1.3 (2026-11-26): Steps after the 30th are dropped before publication, with a warning, instead of blocking confirmation (REQ-CHG-006)
- v1.4 (2026-11-26): The shared table is named JobProcedure (REQ-CHG-008)
- v2.0 (2026-11-28): Applied REQ-CHG-011 (exchange contract v1). Values are encoded to 0.01 with NULL for missing or not applicable (R-093), only the first three units are saved (R-007), index 22 is never written (R-031), and a failed save falls back to manual HMI operation (R-053). Hierarchy level corrected to 3.

## Trigger
The revision was locked as part of a confirm request (UC-002).

## Preconditions
- A new confirmed revision is locked
- The job's WITS selections are available (parent UC-005)

## Main Flow
1. The Package Coordinator asks the SCMDC Adapter to save the locked package and the WITS selections.
2. The SCMDC Adapter saves the package for up to three units, with its revision number, expected counts, a completion marker and a UTC ISO 8601 synchronization time, in the JobProcedure table that the SCMDC Interface reads. Decimals are sent to 0.01, safe pump time as an integer, and missing or not-applicable values as NULL (R-003, R-007, R-029, R-052, R-093).
3. The SCMDC Adapter keeps the per-job WITS selections as unit, index and selection values in the shared job data, which SCMDC keeps reading. The Rate Source is written to index 23; index 22 is never written (R-031).
4. The Package Coordinator returns the confirmation and save result through the Recipe Workflow API.
5. The Recipe Workflow API returns the result to the Recipe Package Workflow.

## Alternative / Exception Paths
- **The save fails (steps 2–3)**: The result shows that the save did not complete and the Job Supervisor is told. If the package cannot be delivered, the Field Supervisor may authorize manual HMI operation (parent UC-008, R-053).
- **The package has more than 30 steps for a unit (step 2)**: The steps after the 30th were already dropped, with a supervisor warning, before this step (parent UC-003, R-006, R-043). The saved package and its expected counts hold 30 steps for that unit. There is no partial transfer (REQ-CHG-003, REQ-CHG-006).
- **More than three units participate (step 2)**: Only the first three units are saved; the supervisor was warned in parent UC-003 (R-007).

## Postconditions
- The JobProcedure table holds the locked package and the WITS configuration, or the result shows the save did not complete
- A transfer-success notice from SCMDC is defined in a later phase (R-068)
