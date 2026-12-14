# Use Case Script — Review Job Procedure and Recipe (UC-001)

**Actor**: Job Supervisor (A-001)
**Goal**: The Job Supervisor reviews the imported procedure and recipe against the job program before confirming the package
**System Boundary**: eService Express Operations (BND-00-eServiceExpressOperations, software)
**Hierarchy Level**: 1
**Requirement References**: R-001, R-005, R-008, R-012, R-013, R-014, R-015, R-016, R-017, R-018, R-019, R-020, R-022, R-054, R-062, R-089, R-093, R-094

## Changelog
- v1.0 (2026-11-24): Initial generation
- v2.0 (2026-11-28): Applied REQ-CHG-011 (exchange contract v1). Stage types are 2 Spacer, 3 Lead, 4 Tail, 5 Displacement, 6 Preflush and 99 Other, with no pressure-test steps (R-022, R-089). Required fields follow R-094: a missing value is sent as NULL and warns without blocking, which replaces the noncritical-bypass rule for water density. Recipe origin is deferred, so the origin check and R-023 were removed. Older data is handled by the latest confirmed revision (R-054).

## Trigger
The Job Supervisor selects a job in eService Express to prepare its recipe package (process.md step 1).

## Preconditions
- The job (ENT-001 Job) exists in eService Express with its imported procedure and recipe
- The job program printout is available to compare against (R-061)
- The job status is Pending

## Main Flow
1. The Job Supervisor selects the job, identified by its ticket number (R-008), in the eService Express UI.
2. eService Express loads the job and its ordered procedure steps through the Recipe Package Workflow (collaboration.md, "Load package for review").
3. The Job Supervisor reviews the ordered ProcedureSteps (ENT-003): pumping stages from preflush through displacement, including repeated stages. Each keeps its original step number, including gaps left after filtering (R-005, R-089).
4. The Job Supervisor checks each stage's type against the job program: 2 Spacer, 3 Lead, 4 Tail, 5 Displacement, 6 Preflush, or 99 Other with a description of up to 16 characters (R-022).
5. The Job Supervisor checks each stage's values against the job program: target volume (m³), rate (m³/min), density (kg/m³), yield (m³/MT), water required (m³/MT), sack weight (kg/sack), water density (kg/m³) and safe pump time (integer minutes). Decimals are held to 0.01 (R-012 to R-020, R-093).
6. eService Express checks the required fields for each stage type (R-094): rate and density for Spacer, Preflush, Displacement and Other; rate, density, yield, water required, sack weight, water density and safe pump time for Lead and Tail; target volume for every stage except Displacement, whose target is sent as 0 (R-046).
7. The Job Supervisor confirms the shared blend water density is entered (R-019).
8. The Job Supervisor finds no issue and moves on to pressure validation (UC-002), unit targets (UC-003) and confirmation (UC-004).

## Alternative / Exception Paths
- **Recipe data differs from the job program (step 4 or 5)**: The Job Supervisor corrects the data in eService Express, or contacts engineering when it cannot be corrected, and then repeats the review (process.md "Correct data or contact engineering").
- **A required field is missing (step 6 or 7)**: eService Express warns and names the stage and field. The value is sent as NULL, and the Job Supervisor may still confirm (R-019, R-094). Zero is a value, not a missing field (R-093).
- **A field does not apply to the stage type (step 6)**: It is sent as NULL, with no warning (R-094).
- **Older data exists for the ticket (step 3)**: Each confirmation creates a new revision and SCMDC uses the highest confirmed revision, so older data is not used (R-054).

## Postconditions
- The Job Supervisor has reviewed the job's procedure and recipe against the job program, and any missing required fields have been warned about
- No recipe information has been made available to SCMDC (R-002)

## UI References
- Steps 2 to 7 → Screen SCR-002 (Recipe Package, Recipe Steps section) / UIModelEntry UME-002
