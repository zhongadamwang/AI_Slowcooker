# Use Case Script — Load Reviewable Package (UC-001)

**Actor**: Recipe Package Workflow (A-001)
**Goal**: The Recipe Package Workflow obtains the job and its ordered procedure steps as a reviewable package
**System Boundary**: RecipeWorkflow Boundary (BND-01-RecipeWorkflow, software)
**Hierarchy Level**: 3
**Requirement References**: R-001, R-005, R-008, R-022, R-062

## Changelog
- v1.0 (2026-11-24): Initial generation
- v2.0 (2026-11-28): Hierarchy level corrected to 3. No flow change; the loaded steps carry the release-one stage types (R-022) and the parent UC-001 applies the required-field checks (R-094).

## Trigger
The Recipe Package Workflow requests package review for a job, because the Job Supervisor selected it in the parent boundary (parent UC-001).

## Preconditions
- The job exists, identified by its ticket number (R-008)
- The job has an ordered recipe, with one recipe per job-procedure step (R-062)

## Main Flow
1. The Recipe Package Workflow sends a review request to the Recipe Workflow API.
2. The Recipe Workflow API routes the operation to the Package Coordinator (process.md "Receive review or confirmation request").
3. The Package Coordinator asks Package Review to load the job and ordered procedure steps.
4. Package Review reads the job, steps and package state from Job and Package Data.
5. Package Review returns the reviewable package: pumping stages with type IDs 2–6 or 99, in procedure order with original step numbers (R-005, R-022).
6. The Recipe Workflow API returns the package to the Recipe Package Workflow.

## Alternative / Exception Paths
- **Missing or invalid data (step 4)**: Missing values are returned as NULL. The Job Supervisor is warned or blocked in the parent boundary (parent UC-001 for required fields, UC-002 for pressures).

## Postconditions
- The Recipe Package Workflow holds a reviewable package for the job
- Package state is unchanged
