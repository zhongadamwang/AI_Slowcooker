<!-- Identifier: V-01 -->
<!-- Last Updated: 2026-11-28 -->

# Vocabulary: eService Express Operations

**2026-11-27 clarification:** Release one receives no event notifications in eService Express, so the intended post-start package restriction cannot be enforced automatically. An operator can make operational HMI adjustments when the package is unavailable or the program is revised; those changes are approved outside the system and not returned in release one. All HMI changes are to be returned in a future release. See [REQ-CHG-009](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Changes/2026-11-27-REQ-CHG-009-ui-review-release-one.md).

**2026-11-28 update:** Terms below follow the [exchange contract v1](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Analysis/exchange-contract-v1.md) approved through [REQ-CHG-011](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Changes/2026-11-28-REQ-CHG-011-t01-contract-decisions.md), and SCOPE-CHG-001 (unit assignment deferred).

## Canonical Terms

Terms below come from the answered PRJ-01 integration decision questionnaire (Q1–Q9, dated 2026-11-18), the outbound first-release scope, and the application owner's materials of 2026-11-25 (S11 and S12 describe the existing eService Express 2.1.6.6, S13 answers the baseline questions). Items still open are marked and are not approved definitions.

| Term | Definition | Aliases | Context |
|------|------------|---------|---------|
| SCMDC | Application installed on the host computer (Toughbook) where eServiceExpress resides. It controls data transfer among the PLC, HMI, and WITS box and has no human interaction interface. It exchanges data with eServiceExpress. | Data Collector; SCMDC / Data Collector | Q1. Use "SCMDC" as the canonical label. "SCMDC Interface" and "Data Collector" in diagrams are the interface and workflow views of this one application, not separate applications. |
| SCM Control System | Logical system boundary containing the HMI, SCMDC, PLC, and WITS box. | | Q2. Boundary label in the collaboration diagram. |
| eService Express | System boundary containing the UI, recipe workflow, and job record. The Job Supervisor enters it, and it locks the confirmed recipe package and saves it in a table that SCMDC reads. | eServiceExpress | Collaboration D-002. S11/S12: the field application on the unit's computer (version 2.1.6.6) that runs one current job from set-up to the post-job report. |
| eService | The office application that shares one job data set with eService Express and moves the job status (for example to Transmitted). It is the source of display-only data such as Pumped Volume. | eS | S11/S12. Distinct from eService Express (eSe). Earlier project documents sometimes write "eService" where either application could be meant; use the specific name. |
| HMI | Interface where the Field Operator views the recipe, confirms the job procedure (R-082) and makes supported edits, or enters the full program in manual mode. It is the boundary-crossing interface between the Field Operator and the SCM Control System. The HMI owns trip and overpressure control. | | Q2; R-004, R-024, R-053, R-059, R-082, R-090. |
| WITS box | Boundary-crossing interface in the SCM Control System that sends WITS data to the external system (Pason or NOV). | | Q2. |
| Pason/NOV | External recipient of WITS data. Downstream WITS processing is outside this integration. | Pason / NOV; external system | Q2; R-058. |
| Job Supervisor | Reviews and confirms the job package in eService Express. Only this person changes and confirms the package. May fulfill the Field Operator's responsibilities, with approval authority. | Supervisor; Field Supervisor; Lead Supervisor (the person chosen in Job Set Up › Crew) | Q2; R-001, R-054; S11/S12; S13:CTX-04. The owner calls the role "Field Supervisor". |
| Field Operator | Views the recipe on the HMI, confirms the job procedure there before execution, and may make supported edits before pumping. In manual mode enters the full program. A Job Supervisor may act in this role. | Field Operator (or authorized Job Supervisor) | Q2; R-024, R-053, R-082, R-090. |
| Recipe package | A confirmed revision of the job recipe, saved in the JobProcedure table of the local database that SCMDC reads after supervisor review and lock. SCMDC uses the highest confirmed revision for the ticket. | Confirmed package | R-002, R-003, R-039, R-054. |
| Lock | Confirm and Lock Package creates a new revision and sets the job status Confirmed. There is no concurrency lock; the latest confirmed revision wins. Later program revisions are not synchronized into the active job. | | R-039, R-054, R-064. Not the same as a section being "locked" in the eService Express UI (see Locked section). |
| Locked section | UI state in eService Express: a section is read-only until the user presses Unlock, edits it, and confirms or cancels. Each save reloads the page with the section locked again. | Lockable section | S11/S12. A user-interface state, not the package lock. |
| Current job | The one job pinned with Set Current Job on Local Jobs. Only the current job opens in the Current Job workspace, and one job is current at a time. | | S11/S12. |
| Job status | Pending (11) applies before confirmation and after Unlock; Confirmed (12) locks setup. Started (18) is set on the HMI and Pumping Completed (19) is later phase; no event notification reaches eService Express in release one, so it shows neither and cannot lock against post-start changes. As-built Ready (5) and Transmitted (10) remain read-only when locally reached; InProgress (4) is deprecated from this scope. | | R-064, R-092; REQ-CHG-009. |
| JobProcedure | The table of the local database in which eService Express saves the confirmed package, with expected counts, completion marker and sync time. SCMDC reads it. | | R-003, R-052; S18; REQ-CHG-008. |
| JobProgress | The table in which the notices from SCMDC and Controls are saved, with their events translated to the job status values. eService Express reads it. Notice content and display are later phase. | | R-068; S18; REQ-CHG-008. |
| Unlock | Reopens a Confirmed package so it can be changed and confirmed again, returning the job to Pending. Intended before start; release one cannot automatically prevent it after start. | | R-065, R-092; REQ-CHG-009. |
| Job Set Up | Current Job tab with three lockable sections done in order: Crew (Lead Supervisor), Units (truck units on the job) and WITS (channel flags per unit). | | S11/S12. |
| WITS flags | Per-job WITS settings in the shared job data, saved in Job Set Up › WITS: slurry-rate channels per unit, one density source, one pressure source and a rate source. SCMDC keeps reading them to set up the channels it sends to the client receiver. DH Rate Pas and DH Rate Drv map to the Rate1/Rate2 select. The Rate Source, including the 4-inch Coriolis choice, writes index 23; index 22 is never written. | | R-031; S11/S12; S13:CTX-01, CTX-02; REQ-CHG-010 as amended by REQ-CHG-011. |
| SCMDC notice | Later-phase transfer-success record that SCMDC would write for eService Express to show. Its table, format and display are defined in a later phase. | | R-068; S13:CTX-08, CTX-10; S14:3. |
| Pressure Test / Benchmark job | Local, non-operational job type created on Local Jobs that only collects PLC data. The recipe exchange does not apply to it. | | R-067; S11/S12; S13:CTX-11. Not the low-test and high-test pressure values of a recipe package. |
| Procedure step | An ordered operational step of the job recipe. It keeps its original step number, including gaps left after filtering. | Operation step | R-005. |
| Stage-type ID | Integer identifying the stage type to the controller, distinct from the original procedure sequence number. Release one: 2 Spacer, 3 Lead, 4 Tail, 5 Displacement, 6 Preflush, 99 Other (free text up to 16 characters, never a slurry). Pressure-test stages (1) are excluded and ID 1 is not reused. Repeated stages reuse the type ID. | | R-022, R-089; REQ-CHG-011. Replaces the Q4 mapping. |
| Preflush | Canonical spelling of the pre-flush stage type. | Pre-flush | Q4. |
| Unit number | Canonical identifier that associates a unit with a ticket and package. Equipment serial number is not used. Assignment eligibility, connected-but-unassigned units and reconnect restoration are deferred. | | Q5; R-009, R-085; SCOPE-CHG-001. |
| Low-test pressure | Low-pressure test value for the job. Default 7 MPa. Outside 5–8 MPa (inclusive) warns without blocking. Missing warns and may be bypassed. Must be lower than high-test. | | R-010, R-060, R-061. |
| High-test pressure | High-pressure test value for the job, entered upstream. Outside 8–15 MPa (inclusive) warns without blocking. Missing blocks. | | Q3; R-010, R-060, R-061. |
| Job-maximum pressure | Job pressure value entered upstream in a new eService field and sent unchanged; not calculated. Missing blocks; it may not exceed high-test pressure. | Job maximum | R-011, R-061; REQ-CHG-011. |
| Expected counts | Counts saved with a package. | | R-052. |
| Target share | Whole-number percentage (0–100) of each non-displacement stage given to a unit. Defaults 50/50 and 33/33/34; the total must be exactly 100%. Unit volumes round down to 0.01 m³ and the last unit takes the remainder. | Split; target percentage | R-045. |
| Required field | A stage value that must be present for its stage type (R-094). A missing one is sent as NULL and warns without blocking. | | R-094. |
| NULL | Database value meaning missing or not applicable. Zero is never treated as missing. | | R-093. |
| Manual mode | HMI operation without the package, authorized by the Field Supervisor outside the system. The operator enters the full program; a job started manually stays manual. | Manual fallback | R-053, R-090, R-091. |
| Completion marker | Indicator saved with the expected counts in the package. SCMDC's own notice is defined in a later phase. | | R-052, R-068. |
| Manual retry | Not part of release 1. Whatever happens when SCMDC does not confirm a transfer belongs to the later-phase notice. | | R-052; REQ-CHG-003, REQ-CHG-005. |
| Partial transfer | Retired. SCMDC reads the package from a table, so there is no partial transfer scenario. The 30-step limit still applies, and the steps after the 30th are dropped with a supervisor warning. | | Q7 (historical); R-006, R-043; REQ-CHG-003, REQ-CHG-006. |
| WITS configuration | Per-job selection of WITS unit, index, and selection values in the shared job data, which SCMDC keeps reading. Pressure selectors 7, 14 and 21; Unit 3 selections use indices 18–21; Rate Source at index 23. Controls owns configuration validation. | | Q6; R-031; REQ-CHG-004, REQ-CHG-011. Downstream channels and retired indices stay with the SCMDC/WITS owners. |
| Stage-level origin | Deferred from release one. Per-stage flag recording whether recipe data was entered manually, synchronized, or synchronized and then edited. | | Q8; R-023 (deferred). |
| Later release | Planned release for HMI return, actual volumes, history, stage-time return, recipe origin and unit assignment behavior. Earlier project documents call it "second release"; the SCMDC notice is a later phase as well (R-068). | Second release | Q9; R-021, R-023, R-025, R-028, R-041, R-042, R-085. |

## Domain Alignment

The domain-alignment analysis found zero formal entity conflicts, because the organizational domain model was empty. This vocabulary does not claim that any project concept is globally new. The first-release business entities are defined in [domain-model.md](domain-model.md).

## Consistency Rules

- Use "SCMDC" as the canonical label. "Data Collector" is an accepted alias for the same application.
- Do not describe SCMDC as a human interaction interface. The HMI is the interface for the Field Operator.
- Keep stage-type IDs separate from original procedure sequence numbers.
- Identify units by unit number, not by equipment serial number.
- Describe return of HMI edits to eService, actual volumes, history, the SCMDC notice, the Pumping Completed notification and the change-request prompt as later-phase scope, not first-release scope.
- Name the package action "Confirm and Lock Package". Use "Pending" for the pre-confirm state and "Ready" only for the as-built status.
- Write "lock" for the package action and "locked section" for the UI read-only state. Do not use "Confirm" alone for the package action, because it is also the save button of a section.
- Write "eService Express" for the field application and "eService" for the office application; do not use the two interchangeably.
- Do not treat target figures as measured results. The 40 KB recipe receive cache, 10 s query cycle, and 15 s confirmation-to-HMI delivery are non-binding targets until T08 measures them (see [test-case-list.md](test-case-list.md)).