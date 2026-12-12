# Use Case Script — Receive Job WITS Data (UC-010)

**Actor**: Pason / NOV (A-003)
**Goal**: Pason / NOV receives WITS data from the WITS box that was configured from the job's eService selections
**System Boundary**: eService Express Operations (BND-00-eServiceExpressOperations, software)
**Hierarchy Level**: 1
**Requirement References**: R-031, R-056, R-058

## Changelog
- v1.0 (2026-11-24): Initial generation

## Trigger
SCMDC has applied the job's WITS selections to the WITS box (process.md step 7).

## Preconditions
- The package with its WITS configuration was confirmed and locked (UC-004, UC-005)
- SCMDC read the package

## Main Flow
1. SCMDC sets up the WITS box from the per-job WITS flags (R-031).
2. The WITS box sends WITS data to Pason / NOV.
3. Pason / NOV receives the WITS data. Its downstream processing is outside this integration (R-056, R-058).

## Alternative / Exception Paths
- **SCMDC cannot apply a selection (step 1)**: Handling of missing selected-unit values, aggregation and index retirement are SCMDC-side and outside this integration (R-032 to R-036).
- **Pason / NOV does not receive data (step 2)**: There is no acknowledgement path from Pason / NOV to eService, and the later-phase SCMDC notice (R-068) would cover the package transfer only, not WITS delivery.

## Postconditions
- Pason / NOV has received WITS data for the job as selected in eService
