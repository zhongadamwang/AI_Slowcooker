# Use Case Script — Check Saved Package (UC-006)

**Actor**: Job Supervisor (A-001)
**Goal**: The Job Supervisor sees on the package when it was saved to the JobProcedure table, with its revision, expected counts and completion marker. SCMDC's transfer notice is a later phase
**System Boundary**: eService Express Operations (BND-00-eServiceExpressOperations, software)
**Hierarchy Level**: 1
**Requirement References**: R-052, R-053, R-057, R-068

## Changelog
- v1.0 (2026-11-24): Initial generation as "Verify Delivery and Retry Transfer"
- v1.1 (2026-11-25): Retitled. SCMDC writes a transfer-success notice that eService Express shows as a field on the package. The manual retry and the HMI comparison are no longer the main flow (REQ-CHG-003)
- v1.2 (2026-11-26): Retitled "Check Saved Package" and the file renamed. The SCMDC notice is a later phase (REQ-CHG-005)
- v2.0 (2026-11-28): Applied REQ-CHG-011. The page shows the confirmed revision (R-054). The fallback is agreed: the Field Supervisor authorizes manual HMI operation (R-053). Non-disruption of HMI operation is verified in T08 (R-057).

## Trigger
The package is Confirmed and saved to the JobProcedure table, and the Job Supervisor wants to see what was saved (process.md step 6).

## Preconditions
- The package is confirmed and locked (UC-004)

## Main Flow
1. eService Express saves the confirmed package to the JobProcedure table with its revision, expected counts, completion marker and sync time in UTC (R-003, R-052, R-054).
2. The Recipe Package page shows the saved time, the revision, the expected counts and the completion marker.
3. The page states that no SCMDC notice is received in release one (R-068, R-092).
4. SCMDC reads the table and transfers the values through the PLC (R-003).

## Alternative / Exception Paths
- **The recipe is unavailable, does not fit or does not arrive in time (step 4)**: The Field Supervisor authorizes manual HMI operation, outside the system, and the operator programs the job on the HMI (UC-008, R-053, R-091).
- **HMI operation is disrupted by the exchange (any step)**: The exchange must not interrupt HMI operation; T08 sets the verification conditions. If delivery fails, the manual fallback applies (R-057, R-053).

## Postconditions
- The Job Supervisor knows when the package was saved, which revision it is and which counts it carries
- Whether SCMDC accepted the transfer is not shown in release one (later phase, R-068)

## UI References
- Steps 2 and 3 → Screen SCR-002 (Recipe Package, Delivery to SCMDC section) / UIModelEntry UME-002
