# Use Case Script — Review Targets After Unit Reconnect (UC-009)

**Status**: DEFERRED to a later release by SCOPE-CHG-001 (R-085). Kept so its ID and history stay traceable; not part of release one.

**Actor**: Job Supervisor (A-001)
**Goal**: The Job Supervisor reviews the targets of an assigned unit that reconnected
**System Boundary**: eService Express Operations (BND-00-eServiceExpressOperations, software)
**Hierarchy Level**: 1
**Requirement References**: R-085, R-040, R-063

## Changelog
- v1.0 (2026-11-24): Initial generation
- v1.1 (2026-11-25): The Units section shows each unit's connection from incoming PLC data (REQ-CHG-004)
- v2.0 (2026-11-28): Deferred by SCOPE-CHG-001. Release one identifies units by unit number only (R-009); assignment eligibility, connected-but-unassigned units and reconnect restoration move to R-085, which does not adopt the REQ-CHG-001 automatic restoration or the S19 supervisor review. R-009 was replaced by R-085. The automatic restoration, the "deemed assigned" path and the Accept targets action were removed, and the UI References section was removed because the prototype no longer has a reconnect notice.

## Trigger
A unit that was assigned to the ticket reconnects to the Data Collector.

## Preconditions
- The unit was assigned to the ticket by unit number (UnitAssignment, ENT-004)
- A recipe was delivered to the unit before it disconnected

## Main Flow
1. The unit reconnects to the Data Collector.
2. The Data Collector compares the controller's program revision with its own and downloads the recipe only when they differ (R-040). This part is in release one.
3. The unit's data carries the job-level pressure values and the copied recipe values (R-063).
4. The Job Supervisor reviews the reconnected unit's targets. Whether the unit participates and how the review works are to be defined in a later release (R-085).

## Postconditions
- The reconnected unit has the recipe matching the controller's program revision
- The participation and review rules remain open until R-085 is specified
