<!-- Identifier: P-01 -->

# eService Express Operations — Process Flow

**Hierarchy Level**: 1
**Last Updated**: 2026-11-28
**Source Requirements**: [R-001]–[R-007], [R-009]–[R-011], [R-019]–[R-020], [R-022], [R-024], [R-025], [R-027], [R-031]–[R-032], [R-039], [R-040], [R-043], [R-045]–[R-046], [R-049], [R-052]–[R-054], [R-056], [R-058], [R-060], [R-061], [R-064]–[R-068], [R-082], [R-089]–[R-094]

Outbound release-one flow for the eService Express recipe package. It follows the interactions in [collaboration.md](collaboration.md) and the [exchange contract v1](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Analysis/exchange-contract-v1.md), approved through REQ-CHG-011 (2026-11-28), with REQ-CHG-009 (UI review), REQ-CHG-010 (WITS index 22) and SCOPE-CHG-001 (unit assignment deferred). eService Express-side steps (1–6) are refined in the [eService Express Boundary](01/process.md) and its nested [RecipeWorkflow collaboration](01/01/collaboration.md). SCM Control System-side steps (7–9) are refined in the [SCM Control System Boundary](02/process.md). Release one sends no event notifications to eService Express (R-092). Return of HMI edits, actual volumes, history, the SCMDC notice, the Pumping Completed notification and the change-request prompt are later-phase scope and are not modeled in detail here.

```mermaid
flowchart TD
    A(["Job Supervisor selects an operational job"]) --> B["Review stages and values against the job program"]
    B --> C{"Blocking pressure issue or shares not 100%?"}
    C -- "Yes" --> B1["Correct data or contact engineering"]
    B1 --> B
    C -- "No" --> W["Warnings shown: missing required fields, low-test missing, pressures outside the usual range, units over three, steps over 30"]
    W --> F["Supervisor confirms and locks the package"]
    F --> G["New revision locked, job status Confirmed, Job Set Up locks"]
    G --> H["eService Express saves the package and WITS selections in the JobProcedure table"]
    G --> U{"Change needed?"}
    U -- "Yes" --> U1["Supervisor unlocks, job returns to Pending"]
    U1 --> B
    H --> I["SCMDC reads the highest confirmed revision and transfers job and step values to the PLC"]
    H --> J["SCMDC reads the WITS flags and sets up the WITS box"]
    J --> K["WITS box sends WITS data to Pason or NOV"]
    I --> L["HMI makes confirmed recipe available"]
    L --> M["Field Operator confirms the procedure on the HMI and may edit permitted values before pumping"]
    H -. "Package unavailable, does not fit, delayed or program changed" .-> N["Field Supervisor authorizes manual HMI operation; operator enters the full program"]
    M --> P(["Ready for pumping"])
    N --> P
    K --> P
```

## Process Description

### 1. Review the job package
The Job Supervisor (the Field Supervisor) selects an operational job in eService Express and reviews the imported procedure and recipe against the job program (R-001, R-061, R-067). Release one covers the pumping stages from preflush through displacement, including repeated stages, with stage type IDs 2 Spacer, 3 Lead, 4 Tail, 5 Displacement, 6 Preflush and 99 Other (R-022, R-089). Procedure order and original step numbers are retained, including gaps left after filtering (R-005). Package values are changed only in eService Express (R-027, R-054).

### 2. Validate pressure and recipe data
- Low-test, high-test and job-maximum pressures are taken from eService as entered upstream, with no calculation; job maximum is a new eService field (R-011). All three are required whatever the pressure-test-required flag says (R-049).
- A missing high-test or job-maximum pressure, any pressure at or below 0, low-test at or above high-test, and job maximum above high-test block confirmation (R-061).
- A missing low-test pressure warns and may be bypassed. Low-test outside 5–8 MPa and high-test outside 8–15 MPa (inclusive) warn without blocking (R-060, R-061).
- Required fields follow the stage type (R-094). A missing required value is sent as NULL and warns without blocking. Values are sent to 0.01; safe pump time is an integer (R-093).

### 3. Set unit targets
Units are identified by unit number only (R-009). If more than three units participate, eService Express warns and sends the first three (R-007). The supervisor sets a whole-number share per unit (defaults 50/50 and 33/33/34); confirmation is blocked unless the shares total exactly 100%. Unit volumes are rounded down to 0.01 m³ and the last unit takes the remainder (R-045). Displacement targets are sent as 0 and not split (R-046). A unit over 30 steps drops the steps after the 30th with a warning naming the unit and the number dropped, and confirmation stays allowed (R-006, R-043).

### 4. Confirm and lock
Only the Field Supervisor confirms the package. Recipe information is not available to SCMDC before confirmation (R-002). Confirm and Lock Package creates a new revision, sets the job status Confirmed and locks all Job Set Up sections (R-054, R-064). There is no concurrency lock; the latest confirmed revision wins. Later program revisions are not synchronized into the active job (R-039).

### 5. Unlock
The supervisor can unlock a Confirmed package, change it and confirm it again; Unlock returns the job to Pending (R-065). Unlock is meant only before the job starts, but release one receives no Started event and cannot prevent it afterwards. The owner accepted this as a known issue (R-092).

### 6. Save to the JobProcedure table
eService Express saves the locked package, with its revision, expected counts, a completion marker and the per-job WITS selections, in the local database (R-003, R-031, R-052). SCMDC reads them. The Rate Source, including the 4-inch Coriolis choice, is written to index 23; index 22 is never written (R-031).

### 7. Transfer to the SCM Control System
SCMDC reads the highest confirmed revision for the ticket, transfers job and step values through the PLC to the HMI and sets up the WITS box from the WITS flags (R-003, R-054). The WITS box sends WITS data to Pason or NOV, and downstream processing is outside this integration (R-056, R-058). On reconnect, SCMDC compares the program revision with its own and downloads only when they differ (R-040).

### 8. Confirm and adjust on the HMI
The Field Operator, or an authorized Job Supervisor acting in that role, views the recipe and confirms the job procedure on the HMI before execution (R-004, R-082). Before pumping, the operator may edit target volume, rate, density, yield, water required, sack weight, water density and safe pump time, and enters the displacement volume onsite (R-024, R-046). HMI changes are approved outside the system and do not return to eService in release one (R-025, R-091).

### 9. Manual fallback
When the package is unavailable, does not fit, is delayed, or the program changes, the Field Supervisor authorizes manual HMI operation outside the system. The operator may enter the full program on the HMI. Once a job has started in manual mode it stays manual, and a package that arrives later is ignored for that job (R-053, R-090, R-091).

### 10. Later phase
Started (18) is set on the HMI, but release one sends no events to eService Express, so eService Express does not show Started or Pumping Completed (19) (R-064, R-092). The SCMDC and Controls notices in the JobProgress table, the Pumping Completed notification and the change-request prompt are later phase (R-066, R-068). As-built Ready (5) and Transmitted (10) are read-only when reached locally.

## Decision Points

| Decision | Outcome |
|----------|---------|
| Blocking pressure issue or shares not 100% | Confirmation is blocked; the supervisor corrects the data or contacts engineering. |
| Warnings | Missing required fields, a missing low-test pressure, pressures outside the usual range, more than three units and steps over 30 warn; the supervisor may still confirm. |
| Change needed | The supervisor unlocks the package, changes it and confirms it again as a new revision. After the job starts this is a known issue (R-092). |
| Package not usable on the HMI | The Field Supervisor may authorize manual HMI operation. |
| Job type | Only operational jobs use the exchange. Pressure Test and Benchmark jobs do not. |

## Boundary Rules Applied

- **VR-1** (Single External Interface): The Job Supervisor is the only external actor entering eService Express. The Field Operator, or an authorized Job Supervisor in that role, is the only external actor entering the SCM Control System, through the HMI.
- **VR-2** (Boundary-First Reception): The eService Express UI and the HMI receive the first message from each external actor.

## Error Handling

- **Blocking pressure data or unit shares**: Confirmation is blocked with the approved message (exchange contract v1, section 3).
- **Missing required fields**: Sent as NULL with a warning; confirmation stays allowed (R-094).
- **Unit over 30 steps or more than three units**: The excess is dropped with a warning; confirmation stays allowed (R-006, R-007, R-043).
- **Delivery failure**: Release one receives no SCMDC notice. The Field Supervisor may authorize manual HMI operation (R-053).

## Open Items

- Timing and capacity targets (10 s query, 15 s delivery, 40 KB recipe receive cache, no disruption of the PLC cadence) are non-binding until T08 measures them. See [test-case-list.md](test-case-list.md).
- Unit assignment eligibility and reconnect behavior are deferred (SCOPE-CHG-001, R-085).
- Single-editor operation is assumed and not enforced (R-054).
