# UI Model — eService Express Operations

**Model ID**: UIM-BND-00-eServiceExpressOperations
**Model Type**: base
**Boundary**: BND-00-eServiceExpressOperations (software)
**Generated**: 2026-11-26T23:55:00Z; **Revised**: 2026-11-28

## Changelog
- v1.0 (2026-11-25): Initial generation from use-case-model.json (UCM-BND-00-eServiceExpressOperations), its use-case scripts and the as-built eService Express baseline (S11, S12)
- v1.1 (2026-11-25): Applied REQ-CHG-003, REQ-CHG-004 and REQ-ADD-001. UC-011 added to both entries. UME-002 now covers the job status, Unlock, the SCMDC notice and the Units list behavior. No partial-transfer or retry concept remains. Entry IDs and entity references are unchanged.
- v1.2 (2026-11-26): Applied REQ-CHG-005. The pre-confirm status is Pending, Pumping Completed is added as a later-phase status and the SCMDC notice is no longer shown, Entry IDs and entity references are unchanged.
- v1.3 (2026-11-26): Applied REQ-CHG-006. UME-002 shows a warning naming the unit and the number of steps dropped when a unit has more than 30 steps, and confirmation stays allowed. Entry IDs and entity references are unchanged.
- v1.4 (2026-11-26): Applied REQ-CHG-007. UME-002 and UME-001 show the sections read-only from Pumping Completed on, including Ready and Transmitted. Entry IDs and entity references are unchanged.
- v1.5 (2026-11-26): Applied REQ-CHG-008. InProgress is no longer listed as a status and the package table is named JobProcedure. Entry IDs and entity references are unchanged.
- v2.0 (2026-11-28): Applied REQ-CHG-009, REQ-CHG-010, SCOPE-CHG-001 and REQ-CHG-011 (exchange contract v1, requirements v2.0). UME-001: units identified by unit number only, no PLC-detected unit or reconnect prompt, a warning when more than three units are ticked, WITS Rate Source at index 23 and no index 22. UME-002: pressures entered without calculation with block and warning checks, editable whole-number unit target shares with a round-down split, stage types 2 to 6 and 99 without pressure-test steps or origin, missing-field warnings, a new revision on each confirm, no Started or Pumping Completed shown because release one receives no events, and the post-start unlock known issue. UC-009 is deferred by SCOPE-CHG-001; it still exists in use-case-model.json, so it is marked [DEFERRED] in source_use_case_refs instead of being removed. The use-case model and its scripts (UC-002, UC-003, UC-004, UC-009) need revision through usecase-generatemodel. Entry IDs and entity references are unchanged.
- v2.1 (2026-11-28): Removed UC-009 from both entries' source use cases. The use-case model v2.0 now records UC-009 as deferred (SCOPE-CHG-001, R-085), and the prototype has no reconnect UI, so the [DEFERRED] marker placeholder is no longer needed. Alignment round ROUND-006 flagged the marker as an unresolved use-case reference. Entry IDs and entity references are unchanged.

## Generation Note

Two entries cover the Job Supervisor's direct use cases in eService Express (UC-001 to UC-006, UC-011). UC-007 and UC-008 are direct use cases of the Field Operator, but they happen on the HMI, a separate interface of the SCM Control System; this includes the operator's confirmation of the procedure on the HMI (R-082) and manual HMI operation (R-053). The project owner scoped this round to eService Express on 2026-11-25, so no HMI entry was generated; add one when the HMI screens are in scope. UC-010 is automated (Pason / NOV) and needs no screen. UC-009 (unit reconnect) is deferred to a later release by SCOPE-CHG-001 and marked deferred in the use-case model (v2.0), so no entry cites it. Entity references use the class names of this boundary's [domain-model.md](domain-model.md) (ENT-001 to ENT-007 in the project domain analysis).

## Entries

### Job Set Up Units and WITS *(UME-001)*
**Aggregates**: Job, UnitAssignment (ENT-004), WITSConfiguration (ENT-006)
*(Boundary: BND-00-eServiceExpressOperations; Ref: UC-005, UC-011)*

Updates the existing Job Set Up page. It brings together the current Job (with its status), its UnitAssignments (identified by unit number, connection from PLC data, a warning that only the first three ticked units are sent) and the per-job WITSConfiguration (unit, index and selection values that SCMDC keeps reading; Rate Source at index 23, index 22 never written). Sections lock when the job is Confirmed; Unlock stays available after the job starts (known issue, R-092). Assignment of a newly connected or reconnected unit is deferred.

### Recipe Package Workspace *(UME-002)*
**Aggregates**: Job (ENT-001), RecipePackage (ENT-002), ProcedureStep (ENT-003), UnitAssignment (ENT-004), PressureProfile (ENT-005), WITSConfiguration (ENT-006), DeliveryVerification (ENT-007)
*(Boundary: BND-00-eServiceExpressOperations; Ref: UC-001, UC-002, UC-003, UC-004, UC-006, UC-011)*

A new Current Job page for the recipe package. The Job Supervisor reviews the ordered steps (stage types 2 to 6 and 99, required-field warnings), checks the pressures entered from the program (no calculation), sets whole-number target shares per unit (rounded down, remainder on the last unit, displacement sent as 0), sees warnings for units or steps over the limits, confirms and locks the package as a new revision, unlocks it, and sees when the package was saved with its expected counts. Started, Pumping Completed and the SCMDC notice are not received in release one.

## Aggregations

| Aggregation | Members | Resulting concept |
| --- | --- | --- |
| AGG-001 | Job, UnitAssignment, WITSConfiguration | UME-001 |
| AGG-002 | Job, RecipePackage, ProcedureStep, UnitAssignment, PressureProfile, WITSConfiguration, DeliveryVerification | UME-002 |

---
**Traceability**: Every entry traces to its boundary and the use case(s) that motivated it
**Generated**: 2026-11-25T23:55:00Z; **Revised**: 2026-11-28
