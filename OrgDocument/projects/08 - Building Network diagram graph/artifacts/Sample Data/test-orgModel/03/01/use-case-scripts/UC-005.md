# Use Case Script — Select WITS Configuration (UC-005)

**Actor**: Job Supervisor (A-001)
**Goal**: The Job Supervisor supplies the per-job WITS unit, index and selection values that SCMDC keeps reading from the shared data
**System Boundary**: eService Express Operations (BND-00-eServiceExpressOperations, software)
**Hierarchy Level**: 1
**Requirement References**: R-031, R-058

## Changelog
- v1.0 (2026-11-24): Initial generation
- v1.1 (2026-11-25): SCMDC keeps reading the per-job WITS flags from the shared data, the old controls map to indices, and a change after Confirmed needs Unlock (REQ-CHG-004, REQ-ADD-001)
- v1.2 (2026-11-26): The status before confirmation is Pending, and the new Rate Source writes index 23 while the deprecated index 22 stays (REQ-CHG-005)
- v2.0 (2026-11-28): Applied REQ-CHG-010 as amended by REQ-CHG-011. Index 22 is never written; the 4-inch Coriolis selection is carried by the Rate Source at index 23. Unit 3 indices 18–21 and pressure selectors 7, 14 and 21 use the recorded values, and Controls owns configuration validation (R-031). Release one receives no Started event, so the WITS selection is not locked after the job starts (R-092).

## Trigger
The Job Supervisor prepares the job package and needs WITS data to reach Pason / NOV for this job (process.md step 6).

## Preconditions
- The job exists in eService Express and its status is Pending
- The WITS index map has been confirmed with the receiving owner (Controls)

## Main Flow
1. The Job Supervisor selects the WITS values for the job in the Job Set Up WITS section: per unit Rate, N2 Rate, LA Rate, one Density source, one Pressure source, and the Rate Source (WITSConfiguration, ENT-006).
2. eService Express keeps the selection as per-job unit, index and selection values in the shared job data (R-031). The old DH Rate Pas and DH Rate Drv controls map to the Rate1/Rate2 select. The Rate Source, including the 4-inch Coriolis choice, writes index 23; index 22 is never written (R-031).
3. The Job Supervisor confirms the package (UC-004).
4. SCMDC keeps reading the per-job WITS flags from the shared data (R-031).
5. SCMDC sets up the WITS box from the flags (see UC-010).

## Alternative / Exception Paths
- **No WITS selection is made (step 1)**: The job keeps its existing flags. How SCMDC then behaves is SCMDC-side and outside this integration (R-032, R-058).
- **A configuration does not validate with Controls (step 1)**: The model does not infer a corrected mapping. Controls validates the configuration and the Job Supervisor or engineering resolves it with them before release (R-031).
- **The selection changes after the job is Confirmed (step 3)**: The Job Supervisor unlocks the package, changes the selection and confirms again (UC-011). Unlock is meant only before the job starts; release one cannot prevent it afterwards (R-065, R-092).

## Postconditions
- The job's WITS configuration is part of the confirmed, locked package
- Downstream WITS aggregation and processing are left to SCMDC and are not part of this integration (R-032, R-058)

## UI References
- Steps 1 and 2 → Screen SCR-001 (Job Set Up, WITS section) / UIModelEntry UME-001
- Step 3 → Screen SCR-002 (Recipe Package, Confirm and Lock Package section) / UIModelEntry UME-002
