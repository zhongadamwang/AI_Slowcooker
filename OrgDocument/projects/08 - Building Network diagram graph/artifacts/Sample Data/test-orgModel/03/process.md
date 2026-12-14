<!-- Identifier: P-03 -->

# Cementing Service Operations — Process Flow

**Hierarchy Level**: 0<br>
**Source Requirements**: [R-069]–[R-088] and related PRJ-01 requirements [R-001]–[R-003], [R-009], [R-011], [R-025], [R-058]

This draft reflects S19's business flow from tendering through post-job reporting. The linked [eService Express Operations process](01/process.md), the Level 1 decomposition of the `EServiceExpressOperations` control in [collaboration.md](collaboration.md), remains authoritative for the detailed recipe-exchange workflow. Open source conflicts are identified rather than resolved by assumption.

```mermaid
flowchart TD
    A["Oil company issues invitation to bid"] --> B["Engineer reviews well design and requirements"]
    B --> C["Develop cementing design, procedure, resource estimate, and proposal"]
    C --> D{"Bid awarded?"}
    D -- "No" --> E["Close or archive proposal"]
    D -- "Yes" --> F["Approve program and make it available in E-Service"]
    F --> G["Customer requests a cementing schedule"]
    G --> H["Dispatcher creates or revises Call Sheet from approved Program"]
    H --> I["Assign equipment, personnel, and field supervisor"]
    I --> J["Crew is called out; supervisor creates job package"]
    J --> K["Set up job and pressure-test connected piping"]
    K --> L{"Pressure test passes?"}
    L -- "No" --> M["Repair and retest"]
    M --> K
    L -- "Yes" --> N["Approve equipment"]
    N --> O["Supervisor reviews procedure, recipe, equipment, and pressure limits"]
    O --> P["Confirm package and publish recipe to HMI"]
    P --> Q["Field operator performs ordered procedure"]
    Q --> R["Monitor operational data and equipment"]
    R --> S["Complete job and record actual quantities"]
    S --> T{"Change request required?"}
    T -- "Yes" --> U["Document change and justification"]
    T -- "No" --> V["Finalize billing"]
    U --> V
    V --> W["Generate post-job report"]
    W --> X["Send completed job to server"]
```

## Process Description

1. **Tendering** — The oil company supplies well design and engineering requirements. The cementing engineer develops a design and procedure, estimates resources and cost, and submits a proposal.
2. **Award and program approval** — If awarded, the program is approved and imported into E-Service. The source does not define the approval authority or record lifecycle in detail.
3. **Scheduling and Call Sheet** — The customer provides an expected date and current well conditions. Dispatch creates a Call Sheet from the approved Program and carries the related customer, well, pricing, material, and equipment information.
4. **Pricing authority** — Dispatch may adjust quantities but cannot change contract pricing. Sales personnel alone may change contract rates.
5. **Program revision** — Changed well information or risks may require review, risk assessment, a revised Program, approval, and an update to the Call Sheet.
6. **Resource assignment and job initialization** — Dispatch assigns equipment and personnel, designates the field supervisor, and calls out the crew. The supervisor creates a job package from the Call Sheet and locks the Call Sheet.
7. **Pressure testing and package review** — Connected piping is tested and results are recorded. Failed tests are repaired and repeated; passing tests allow equipment approval. The supervisor reviews the procedure, recipe, equipment, and pressure limits before confirming and publishing the package.
8. **Execution and monitoring** — The field operation follows the ordered procedure and planned targets. Pressure, rate, density, volume, and equipment status are monitored. S19's approximate one-second cadence is unmeasured and not an acceptance target.
9. **Job close** — Actual quantities are compared with the plan. Required changes are documented with justification, billing is finalized, a post-job report is prepared, and the completed job is sent to the server.

## Alignment Holds

- S19 also states that the field operator confirms the procedure on the HMI. The existing recipe-exchange model assigns package review and confirmation to the supervisor. The diagram above shows the established supervisor confirmation and does not treat the operator statement as resolved.
- S19 says a supervisor decides whether an additional connected unit participates. Existing R-009 says a PLC-detected unassigned unit is deemed assigned while unlocked. This behavior is not expanded in the flow until reconciled.
- S19's pressure formula is not shown or adopted. Safety limits and trip behavior require Controls and Operations validation; the eService recipe-exchange model excludes HMI safety control.
- The first integration phase remains one-way from eService Express to SCMDC/HMI. Return of operational changes and status is later work.
