<!-- Identifier: P-01 -->

# eService Express Operations — Process Flow

**Hierarchy Level**: 0
**Source Requirements**: [R-001]–[R-007], [R-024]–[R-027], [R-031]–[R-032], [R-039], [R-040], [R-043]–[R-046], [R-052], [R-054], [R-056], [R-058], [R-060], [R-061]

Outbound first-release flow for the eService Express recipe package. It follows the interactions in [collaboration.md](collaboration.md) and the decisions accepted in the [answered integration questionnaire](../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Source%20Materials/integration-decision-questionnaire-answered.md). Return of HMI edits, actual volumes, history, and delivery status are later-release scope and are not modeled here.

```mermaid
flowchart TD
    A(["Job Supervisor selects job"]) --> B["Review procedure and recipe against the job program"]
    B --> C{"Pressure and recipe data acceptable?"}
    C -- "Blocking issue" --> B1["Correct data or contact engineering"]
    B1 --> B
    C -- "Valid, or low-test warning bypassed" --> D{"Steps exceed 30 per unit?"}
    D -- "Yes" --> E{"Supervisor accepts partial transfer?"}
    E -- "No" --> B1["Revise job or contact engineering"]
    E -- "Yes" --> F["Supervisor confirms package"]
    D -- "No" --> F
    F --> G["Lock latest confirmed revision"]
    G --> H["Publish package, expected counts, completion marker and WITS selections to SCMDC"]
    H --> I["SCMDC transfers job and step values to the PLC"]
    H --> J["SCMDC applies WITS selections to the WITS box"]
    J --> K["WITS box sends WITS data to Pason or NOV"]
    I --> L["HMI makes confirmed recipe available"]
    L --> M["Field Operator views recipe and edits permitted values before pumping"]
    M --> N{"Package complete and matches the confirmed package?"}
    N -- "No" --> O["Supervisor retries transfer manually"]
    O --> H
    N -- "Yes" --> P(["Ready for pumping"])
    K --> P
```

## Process Description

### 1. Review the job package
The Job Supervisor selects the job in eService Express and reviews the imported procedure and recipe against the job program (R-001, R-061). Procedure order and original step numbers are retained, including gaps left after filtering (R-005).

### 2. Validate pressure and recipe data
- A missing low-test pressure warns and may be bypassed. A low-test value outside 5–8 MPa warns without blocking (R-060, R-061).
- A missing high-test or job-maximum pressure blocks confirmation and requires engineering contact. Zero or negative pressures block (R-061).
- High-test pressure and the job-specific value must lie within 8–15 MPa inclusive. The job maximum is high-test pressure / 1.11 to 0.01 MPa, rounded down (R-011, R-060).

### 3. Handle capacity
If a job exceeds 30 operation steps per unit, eService warns and transfers only the supported steps after the supervisor explicitly accepts a partial transfer. It never truncates silently (R-006, R-043, R-044). Up to three units are supported (R-007). Non-displacement volume is split evenly among active units, and each displacement target starts at zero (R-045, R-046).

### 4. Confirm and lock
The supervisor confirms the package. Recipe information is not available to SCMDC before confirmation (R-002). A change after confirmation and before lock requires reconfirmation (R-027). The lock uses the latest confirmed revision, and later program revisions are not synchronized into the active job (R-039, R-054).

### 5. Publish to SCMDC
eService Express publishes the locked package with expected counts, a completion marker, and the selected WITS configuration (R-003, R-031, R-052). The WITS configuration is JSON unit, index, and selection values.

### 6. Transfer to the SCM Control System
SCMDC transfers job and step values through the PLC to the HMI and applies the eService WITS selections to the WITS box (R-003). The WITS box sends WITS data to Pason or NOV, and downstream processing is outside this integration (R-056, R-058). On reconnect, SCMDC compares the program revision with its own and downloads only when they differ (R-040).

### 7. View and adjust on the HMI
The Field Operator, or an authorized Job Supervisor acting in that role, views the recipe and may edit permitted values before pumping (R-004, R-024). HMI edits do not return to eService in release 1 (R-025, R-026).

### 8. Verify receipt
The supervisor compares the HMI job with the confirmed package, using the expected counts and the completion marker (R-052). eService does not require an acknowledgement from SCMDC.

## Decision Points

| Decision | Outcome |
|----------|---------|
| Pressure and recipe data acceptable | Blocking issues return to review. A missing low-test pressure may be bypassed with a warning. |
| Steps exceed 30 per unit | Warn, then transfer only the supported steps if the supervisor accepts a partial transfer. |
| Package complete and matches the confirmed package | If not, the supervisor retries manually. |

## Boundary Rules Applied

- **VR-1** (Single External Interface): The Job Supervisor is the only external actor entering eService Express. The Field Operator, or an authorized Job Supervisor in that role, is the only external actor entering the SCM Control System, through the HMI.
- **VR-2** (Boundary-First Reception): The eService Express UI and the HMI receive the first message from each external actor.

## Error Handling

- **Blocking pressure data**: Confirmation is blocked and the supervisor corrects the data or contacts engineering. The exact operator message is not specified.
- **Interrupted or incomplete transfer**: The supervisor retries manually. The retry control path is not specified.
- **Over-capacity job**: Transfer proceeds only after explicit acceptance of a partial transfer.
- **Manual fallback**: If a recipe does not fit or arrive in time, manual operation is proposed as the backup. Prerequisites, safe transition, and responsible roles are not yet agreed (R-053).

## Open Items

- Timing and capacity targets (10 s query, 15 s delivery, 40 KB recipe receive cache) are accepted but not measured. See [test-case-list.md](test-case-list.md).
- Unit reconnect (REQ-CHG-001): the assignment is restored automatically and the supervisor reviews the unit's targets. The review mechanism is not specified. See [test-case-list.md](test-case-list.md).
