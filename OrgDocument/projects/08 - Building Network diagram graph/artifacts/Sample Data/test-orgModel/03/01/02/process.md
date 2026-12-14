<!-- Identifier: P-01.2 -->

# SCM Control System — Process Flow

**Parent Process**: [eService Express Operations](../process.md)  
**Hierarchy Level**: 2

This flow covers the SCM Control System side of the exchange in [collaboration.md](collaboration.md), corresponding to steps 7 to 9 of the [parent process](../process.md).

```mermaid
flowchart TD
    A(["SCM Control Processing requests the package load"]) --> B["SCMDC Interface reads the highest confirmed revision and WITS selections from JobProcedure"]
    B --> C["SCMDC Interface hands the package to the Data Collector"]
    C --> D["Data Collector transfers job and step values to the PLC"]
    C --> E["Data Collector sets up the WITS box from the WITS flags"]
    D --> F["PLC makes the confirmed recipe available on the HMI"]
    E --> G["WITS box sends WITS data to Pason or NOV"]
    F --> Z(["SCMDC Interface reports the package loaded"])
    G --> Z
```

## Process Description

### 1. Read the package
The SCMDC Interface reads the highest confirmed revision for the ticket, with expected counts, completion marker and per-job WITS selections, from the JobProcedure table (R-003, R-031, R-052, R-054). On reconnect, SCMDC compares the program revision with its own and downloads only when they differ (R-040).

### 2. Transfer to the PLC and HMI
The Data Collector transfers job and step values to the PLC, which makes the confirmed recipe available on the HMI (R-003). The Field Operator views it, confirms the job procedure on the HMI and may edit permitted values before pumping, as shown in the [parent collaboration](../collaboration.md) (R-004, R-024, R-082). HMI edits are approved outside the system and do not return to eService in release one (R-025, R-091).

### 3. Set up and send WITS data
The Data Collector sets up the WITS box from the WITS flags (Rate Source at index 23; index 22 is not written by eService Express). The WITS box sends WITS data to Pason or NOV, and downstream processing is outside this integration (R-056, R-058).

### 4. Report the load
The SCMDC Interface reports the package loaded. A transfer-success notice to eService Express is a later phase (R-068).

## Boundary Rules Applied

- **VR-1** (Single External Interface): All requests enter through the SCMDC Interface.
- **VR-2** (Boundary-First Reception): The SCMDC Interface is the first recipient of every inbound request.

## Error Handling

- **Package Not Available**: The SCMDC Interface does not hand over a package that is missing or not locked. The exact behavior is not specified.
- **Manual Fallback**: If the package is unavailable, does not fit, is delayed or the program changes, the Field Supervisor authorizes manual HMI operation outside the system and the operator enters the full program. Once a job has started manually it stays manual, and a package that arrives later is ignored for that job (R-053, R-090, R-091).
