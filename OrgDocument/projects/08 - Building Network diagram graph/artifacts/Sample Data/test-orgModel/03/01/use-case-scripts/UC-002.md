# Use Case Script — Validate Pressure Data (UC-002)

**Actor**: Job Supervisor (A-001)
**Goal**: The Job Supervisor verifies the low-test, high-test and job-maximum pressures so that invalid or missing values are corrected before confirmation
**System Boundary**: eService Express Operations (BND-00-eServiceExpressOperations, software)
**Hierarchy Level**: 1
**Requirement References**: R-010, R-011, R-049, R-059, R-060, R-061, R-093

## Changelog
- v1.0 (2026-11-24): Initial generation
- v2.0 (2026-11-28): Applied REQ-CHG-011 (exchange contract v1, section 3). The job maximum is entered upstream in a new eService field and sent unchanged; the ÷1.11 calculation and the recalculation prompt were removed (R-011). All three pressures are required whatever the pressure-test-required flag says (R-049). Ranges are inclusive and only warn; low ≥ high and job maximum > high block (R-060, R-061). The approved messages are quoted.

## Trigger
The Job Supervisor reviews the job's pressure values while preparing the package (process.md step 2).

## Preconditions
- The job has a PressureProfile (ENT-005) with the low-test, high-test and job-maximum pressures entered upstream in eService (R-010, R-011)
- The program printout is available to check values against (R-061)

## Main Flow
1. The Job Supervisor opens the job's pressure values: low-test (default 7 MPa), high-test and job-maximum pressure, in MPa to 0.01 (R-093). The pressure-test-required flag is shown for information only (R-049).
2. The Job Supervisor verifies the values against the program printout (R-061).
3. eService Express checks that all three pressures are present and greater than 0 MPa (R-061).
4. eService Express checks that low-test is lower than high-test and that job maximum does not exceed high-test (R-060, R-061).
5. eService Express checks that low-test is within 5–8 MPa and high-test within 8–15 MPa, endpoints included (R-060).
6. All checks pass and the Job Supervisor continues to confirmation (UC-004).

## Alternative / Exception Paths
- **High-test pressure is missing (step 3)**: Confirmation is blocked: "High-test pressure is missing. Contact Engineering before confirming." (R-061)
- **Job-maximum pressure is missing (step 3)**: Confirmation is blocked: "Job maximum pressure is missing. Contact Engineering before confirming." (R-061)
- **A pressure is zero or negative (step 3)**: Confirmation is blocked: "{Field} must be greater than 0 MPa." (R-061)
- **Low-test pressure is missing (step 3)**: eService Express warns: "Low-test pressure is missing. Confirm without it?" The Job Supervisor may bypass the warning, and the value is sent as NULL (R-061, R-093).
- **Low-test is equal to or higher than high-test (step 4)**: Confirmation is blocked: "Low-test pressure ({low} MPa) must be lower than high-test pressure ({high} MPa)." (R-061)
- **Job maximum exceeds high-test (step 4)**: Confirmation is blocked: "Job maximum pressure ({max} MPa) cannot exceed high-test pressure ({high} MPa)." (R-061)
- **Low-test is outside 5–8 MPa (step 5)**: eService Express warns without blocking: "Low-test pressure {low} MPa is outside the usual 5–8 MPa range. Check against the program printout." (R-060)
- **High-test is outside 8–15 MPa (step 5)**: eService Express warns without blocking: "High-test pressure {high} MPa is outside the usual 8–15 MPa range. Check against the program printout." (R-060)
- **A blocking value cannot be corrected from the program (any blocked path)**: The Job Supervisor contacts engineering. No other bypass exists (R-061).

## Postconditions
- The job's pressure values have no blocking issue, or confirmation remains blocked with the reason shown to the Job Supervisor
- Overpressure and trip control stay with the HMI and are not performed here (R-059)

## UI References
- Steps 1 to 5 → Screen SCR-002 (Recipe Package, Job Pressure section) / UIModelEntry UME-002
