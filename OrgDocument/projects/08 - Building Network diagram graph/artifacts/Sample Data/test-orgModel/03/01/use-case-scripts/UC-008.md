# Use Case Script — Edit Permitted Values Before Pumping (UC-008)

**Actor**: Field Operator (or authorized Job Supervisor) (A-002)
**Goal**: The Field Operator adjusts the permitted recipe values on the HMI before pumping starts, or programs the whole job when the Field Supervisor authorizes manual operation
**System Boundary**: eService Express Operations (BND-00-eServiceExpressOperations, software)
**Hierarchy Level**: 1
**Requirement References**: R-019, R-024, R-025, R-027, R-046, R-053, R-090, R-091

## Changelog
- v1.0 (2026-11-24): Initial generation
- v2.0 (2026-11-28): Applied REQ-CHG-009 and REQ-CHG-011. HMI changes are approved outside the system (R-091). Manual fallback is added: the Field Supervisor authorizes it, the whole program may be entered, and a job started manually stays manual (R-053, R-090). R-026 was merged into R-025 and removed. The change-request prompt (R-066) is later phase and was removed from the release-one flow.

## Trigger
The Field Operator finds a value on the HMI that needs adjusting before pumping starts, or the package is unavailable and manual operation is needed (process.md step 7).

## Preconditions
- The recipe is shown on the HMI (UC-007), or the Field Supervisor has authorized manual operation
- Pumping has not started
- The change is approved outside the system (R-091)

## Main Flow
1. The Field Operator selects a stage value on the HMI.
2. The Field Operator edits a permitted value: target volume, rate, density, yield, water required, sack weight, water density or safe pump time (R-024).
3. The HMI holds the edited value for the job.
4. The Field Operator repeats for other permitted values and starts pumping.

## Alternative / Exception Paths
- **A displacement-stage target is 0 (step 2)**: It is sent as 0. The Field Operator calculates and enters the onsite volume on the HMI (R-046).
- **The package is unavailable, does not fit, is delayed, or the program changes (step 1)**: The Field Supervisor authorizes manual HMI operation outside the system. The Field Operator enters the full program on the HMI: any stage, field or pressure (R-053, R-090, R-091).
- **A package arrives after the job has started in manual mode (any step)**: The job stays manual and the package is ignored for that job (R-053).
- **A shared blend water density must change (step 2)**: It is a blend value set in eService, so the Job Supervisor changes it there, unlocks and reconfirms (R-019, R-027, UC-011).
- **The edit should reach eService (step 3)**: HMI changes do not return to eService in release one; a later release returns them (R-025).

## Postconditions
- The HMI holds the edited or manually entered values for the job
- eService Express still holds the confirmed package unchanged
