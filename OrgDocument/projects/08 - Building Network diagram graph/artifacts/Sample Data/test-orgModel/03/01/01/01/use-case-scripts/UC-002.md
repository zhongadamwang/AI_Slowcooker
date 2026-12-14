# Use Case Script — Confirm and Lock Package Revision (UC-002)

**Actor**: Recipe Package Workflow (A-001)
**Goal**: The Recipe Package Workflow confirms the package, locks it as a new revision and sets the job status Confirmed
**System Boundary**: RecipeWorkflow Boundary (BND-01-RecipeWorkflow, software)
**Hierarchy Level**: 3
**Requirement References**: R-002, R-027, R-039, R-054, R-064, R-065, R-092

## Changelog
- v1.0 (2026-11-24): Initial generation
- v1.1 (2026-11-25): Confirming sets the status Confirmed, and an unlock before the job starts returns it to Ready (REQ-ADD-001)
- v1.2 (2026-11-26): The pre-confirm state is named Pending, not Ready (REQ-CHG-005)
- v2.0 (2026-11-28): Applied REQ-CHG-009 and REQ-CHG-011. Each confirmation creates a new revision and there is no concurrency lock (R-054). Release one receives no Started event, so Unlock after start is not prevented (R-092). Hierarchy level corrected to 3.

## Trigger
The Recipe Package Workflow requests confirmation after the Job Supervisor confirmed the package in the parent boundary (parent UC-004).

## Preconditions
- A reviewable package was loaded (UC-001)
- The Job Supervisor confirmed the package in the parent boundary
- The job status is Pending

## Main Flow
1. The Recipe Package Workflow sends a confirm request to the Recipe Workflow API.
2. The Recipe Workflow API routes the operation to the Package Coordinator.
3. The Package Coordinator asks Revision Lock to confirm the package before lock.
4. Revision Lock stores the package as a new revision number in Job and Package Data, locks it and sets the job status Confirmed (12) (R-054, R-064).
5. Job and Package Data returns the locked revision to Revision Lock.
6. The Package Coordinator continues with publication (UC-003).

## Alternative / Exception Paths
- **Unlock before the job starts**: The Recipe Package Workflow asks Revision Lock to unlock the package, and Job and Package Data returns the job to Pending (parent UC-011, R-065). The package is then confirmed again.
- **The job has started**: Release one receives no Started event, so the status stays Confirmed and Unlock is not prevented. The owner accepted this as a known issue (R-092).
- **Two confirm requests arrive close together (step 4)**: There is no concurrency lock; each gets its own revision and the highest confirmed revision wins (R-054).
- **A later program revision exists (step 4)**: It is not synchronized into the active job (R-039).

## Postconditions
- A new revision is locked in Job and Package Data and the job status is Confirmed
- The package has not been available to SCMDC before confirmation (R-002)
