<!-- Identifier: V-01 -->
<!-- Last Updated: 2026-11-19 -->

# Vocabulary: eService Express Operations

## Canonical Terms

Terms below come from the answered PRJ-01 integration decision questionnaire (Q1–Q9, dated 2026-11-18) and the outbound first-release scope. Items still open are marked and are not approved definitions.

| Term | Definition | Aliases | Context |
|------|------------|---------|---------|
| SCMDC | Application installed on the host computer (Toughbook) where eServiceExpress resides. It controls data transfer among the PLC, HMI, and WITS box and has no human interaction interface. It exchanges data with eServiceExpress. | Data Collector; SCMDC / Data Collector | Q1. Use "SCMDC" as the canonical label. "SCMDC Interface" and "Data Collector" in diagrams are the interface and workflow views of this one application, not separate applications. |
| SCM Control System | Logical system boundary containing the HMI, SCMDC, PLC, and WITS box. | | Q2. Boundary label in the collaboration diagram. |
| eService Express | System boundary containing the UI, recipe workflow, and job record. The Job Supervisor enters it, and it locks and publishes the confirmed recipe package. | eServiceExpress | Collaboration D-002. |
| HMI | Interface where the Field Operator views the recipe and makes supported edits before pumping. It is the boundary-crossing interface between the Field Operator and the SCM Control System. The HMI owns trip and overpressure control. | | Q2; R-004, R-024, R-059. |
| WITS box | Boundary-crossing interface in the SCM Control System that sends WITS data to the external system (Pason or NOV). | | Q2. |
| Pason/NOV | External recipient of WITS data. Downstream WITS processing is outside this integration. | Pason / NOV; external system | Q2; R-058. |
| Job Supervisor | Reviews and confirms the job package in eService Express. May fulfill the Field Operator's responsibilities, with approval authority, and compares the received package with the confirmed package. | Supervisor | Q2; R-001, R-052. |
| Field Operator | Views the recipe on the HMI and may edit supported values before pumping. A Job Supervisor may act in this role. | Field Operator (or authorized Job Supervisor) | Q2; R-024. |
| Recipe package | The latest confirmed job recipe made available to SCMDC after supervisor review and lock. | Confirmed package | R-002, R-003, R-039, R-054. |
| Lock | Selection of the latest confirmed revision for outbound release. Later program revisions are not synchronized into the active job. | | R-039, R-054. |
| Procedure step | An ordered operational step of the job recipe. It keeps its original step number, including gaps left after filtering. | Operation step | R-005. |
| Stage-type ID | Integer identifying the stage type to the controller. It is distinct from the original procedure sequence number. Confirmed mapping: low-pressure test 1; high-pressure test 2; Preflush 3 (variants 12–21); Spacer 4; Cement Lead 1–4 5–8; Tail 9; Plug 10; Displacement 11 (variants 22–25). Scavenger is not applicable. | | Q4; R-022. The authoritative mapping source or version was not supplied. |
| Preflush | Canonical spelling of the pre-flush stage type. | Pre-flush | Q4. |
| Unit number | Canonical identifier that associates a unit with a ticket and package. Equipment serial number is not used. On reconnect the unit's assignment is restored automatically and the supervisor reviews its targets. | | Q5; R-009, R-063; REQ-CHG-001. |
| Low-test pressure | Low-pressure test value for the job. Default 7 MPa. The range 5–8 MPa is inclusive, and values outside it warn without blocking. | | R-010, R-060. |
| High-test pressure | High-pressure test value for the job. Range 8–15 MPa, endpoints included. The job-specific value must lie within the range. | | Q3; R-010, R-060. |
| Job-maximum pressure | Editable job pressure value, initialized as high-test pressure / 1.11, calculated to 0.01 MPa and rounded down. | Job maximum | Q3; R-011. |
| Expected counts | Counts sent with a package so receipt completeness can be checked. | | R-052. |
| Completion marker | Indicator used with the expected counts to identify a complete package transfer. | | R-052. |
| Manual retry | Supervisor-initiated retry of an interrupted transfer. The retry control path is not specified. | | R-052. |
| Partial transfer | Transfer of only the supported steps when a job exceeds the supported step capacity. It requires explicit supervisor acceptance and is never a silent truncation. | | Q7; R-006, R-043, R-044. |
| WITS configuration | Per-job selection of WITS unit, index, and selection values supplied by eService Express to SCMDC as JSON. Pressure selectors 7, 14 and 21; Unit 3 selections use indices 18–21; the stage-total/rate selector is 22. | | Q6; R-031. Downstream channels and retired indices stay with the SCMDC/WITS owners. |
| Stage-level origin | Per-stage flag recording whether recipe data was entered manually, synchronized, or synchronized and then edited, together with the list of changed fields. Stored in eService before lock. | | Q8; R-023. |
| Later release | Planned release for HMI return, actual volumes, history, stage-time return, and delivery status. Earlier project documents call it "second release"; the release assignment and timing were not confirmed. | Second release | Q9; R-021, R-025, R-026, R-028, R-041, R-042. |

## Domain Alignment

The domain-alignment analysis found zero formal entity conflicts, because the organizational domain model was empty. This vocabulary does not claim that any project concept is globally new. The first-release business entities are defined in [domain-model.md](domain-model.md).

## Consistency Rules

- Use "SCMDC" as the canonical label. "Data Collector" is an accepted alias for the same application.
- Do not describe SCMDC as a human interaction interface. The HMI is the interface for the Field Operator.
- Keep stage-type IDs separate from original procedure sequence numbers.
- Identify units by unit number, not by equipment serial number.
- Describe return to eService, actual volumes, history, and delivery status as later-release scope, not first-release scope.
- Do not treat target figures as measured results. The 40 KB recipe receive cache, 10 s query cycle, and 15 s confirmation-to-HMI delivery are accepted targets awaiting measurement (see [test-case-list.md](test-case-list.md)).