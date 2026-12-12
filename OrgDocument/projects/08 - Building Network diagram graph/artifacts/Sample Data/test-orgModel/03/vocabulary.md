<!-- Identifier: V-03 -->

# Vocabulary: Cementing Service Operations

| Term | Definition | Context / status |
|---|---|---|
| Invitation to bid | Customer request for a cementing-service proposal, accompanied by well and engineering information. | Tendering; S19. |
| Well | Well whose design, parameters, and operating conditions inform the Program and job. | Engineering and field operations. |
| Cementing engineer | Role that reviews well information, develops the cementing design and procedure, and prepares Program revisions. | S19; exact approval authority is not specified. |
| Cementing Program | Approved cementing design defining materials and ordered operational stages. | S19; example stage names are not a canonical taxonomy. |
| Bid proposal | Proposed design, resource estimate, and price submitted in response to an invitation. | Tendering. |
| Call Sheet | Work order created from an approved Program for a scheduled cementing job. | Scheduling and dispatch. |
| Dispatcher | Role coordinating the Call Sheet, resource assignment, and crew callout. | May adjust quantities but not contract rates. |
| Field supervisor | Field leader responsible for job setup and review of the procedure, recipe, equipment, and pressure limits. | S19; relationship to Job Supervisor terminology should be confirmed. |
| Resource assignment | Equipment and personnel allocated to a job. | Includes designation of a field supervisor. |
| Pressure test | Test of connected piping before operation, with recorded results and an equipment approval outcome. | Acceptance thresholds and safety calculation are unresolved. |
| Operational observation | Pressure, pump rate, density, volume, or equipment status observed during a job. | The approximately one-second cadence in S19 is unmeasured. |
| Change Request | Documented request for a change, with its justification. | Actual-quantity and job-close context; detailed authority is unspecified. |
| Billing record | Final billing information for a completed job. | Quantity changes do not authorize price-rate changes. |
| Post-job report | Record of final execution information, observations, and variations from plan. | Prepared after job execution. |
| SCMDC | Canonical label for the Data Collector integration participant. | Same application as the Data Collector label in the existing model. |
| HMI | Field interface where the operator views recipe information and performs supported field actions. | Trip and overpressure control remain outside the recipe-exchange integration. |

## Consistency Rules

- Use **Program** for the approved cementing design and **Call Sheet** for the scheduled work order.
- Keep quantity adjustments separate from contract-rate changes; Sales owns rate changes in S19.
- Do not treat illustrative stage names, pressure formulas, or the approximate data cadence as approved standards.
- Use **Job Supervisor** for the recipe-package confirmation role in the existing integration model; use **Field Supervisor** in the broader field context until the role naming is confirmed.
- Do not conflate first-release outbound recipe delivery with later return of HMI edits or job-status feedback.
