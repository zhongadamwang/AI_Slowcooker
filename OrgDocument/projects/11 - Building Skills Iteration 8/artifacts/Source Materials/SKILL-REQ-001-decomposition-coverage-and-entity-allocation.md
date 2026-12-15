# SKILL-REQ-001 — Decomposition Coverage and Entity Allocation

**Status**: Draft — for review<br>
**Date**: 2026-12-15<br>
**Affected skills**: `hierarchy-management`, `documentation-automation`, `hierarchy-validation`, `edps-compliance`, `orgmodel-update`, `edps-workflow-orchestrator`, `org-model-map` (read-only consumer)<br>
**Evidence base**: `OrgDocument/orgModel` at commit `b1b01bc` (branch `update-existing-models`)

## 1. Problem Statement

The last compliance run (`OrgDocument/orgModel/artifacts/Testing/edps-compliance-report.md`, 2026-12-13) scored the org model **100% COMPLIANT (59/59 checks)**. However, a review of model 03 shows that most of what its Level 0 collaboration diagram identifies is not documented anywhere below Level 0:

- The Level 0 diagram has **four `control` participants**. Only `EServiceExpressOperations` has a sub-model (`03/01`). `BidAndProgram`, `JobScheduling` and `JobCloseout` have no sub-model, no stated reason for having none, and no planned follow-up.
- The Level 0 diagram has **one `entity` participant** (`JobFile`). It has no class in `03/domain-model.md`, and nothing maps it to the classes it stands for (`ChangeRequest`, `BillingRecord`, `PostJobReport`, `ActualVolume`).
- `03/domain-model.md` defines **17 business entities**. Only the ones in the eService Express scope are carried into a sub-model. The other ten (e.g. `InvitationToBid`, `BidProposal`, `CementingProgram`, `CallSheet`, `ResourceAssignment`, `ChangeRequest`, `BillingRecord`, `PostJobReport`) belong to controls that were never decomposed. Two that fall in the decomposed scope (`PressureTest`, `OperationalObservation`) were also dropped from `03/01/domain-model.md`.

The skills behave as written, so these are gaps in the skills, not mistakes in how they were run:

1. Decomposition is **on demand only**. Nothing requires each `control` to be decomposed, or to be marked as deliberately not decomposed.
2. The "decomposition candidate" heuristic counts messages (≥ 5). Level 0 controls usually have 1–3 messages, so none of them is ever flagged.
3. No rule requires each business entity to be **assigned to an owning control or sub-model**, or each collaboration `entity` participant to **resolve to a domain-model class**.
4. `documentation-automation` builds each sub-model's `domain-model.md` as "one class per collaboration participant". As a result, the Level 2+ domain models list actors, boundaries and controls as classes, and the parent's business entities are not carried down.

## 2. Findings (audit of `OrgDocument/orgModel`, 2026-12-15)

### 2.1 Controls with no decomposition and no recorded decision

| Model | Level | Control | Sub-model | Recorded reason |
|---|---|---|---|---|
| 02 Operations Variable Pay | 0 | `PayAdmin` | none | `main.md`: "None have been decomposed yet … eligible candidate" |
| 03 Cementing Service Operations | 0 | `BidAndProgram` | none | `collaboration.md`: "Detail … is in process.md and has not been decomposed" |
| 03 | 0 | `JobScheduling` | none | same |
| 03 | 0 | `JobCloseout` | none | same |
| 03/01/01/01/01 Package Coordinator | 4 | `CoordLogic`, `PackageReview`, `RevisionLock`, `SCMDCAdapter` | none | none (`CoordLogic` is listed as a decomposition candidate in metadata) |
| 03/01/02 SCM Control Processing | 2 | `DataCollector` | none | none |

`hierarchy-metadata.json` records every one of these with `status: "available"`. The schema cannot express "decided not to decompose", "deferred", or "out of scope".

### 2.2 Entity participants that do not resolve to a domain class

| Model | Entity participant | Domain classes in that model | Gap |
|---|---|---|---|
| 02 | `PayRecords` "Entries, Statements and Batches" | `PayEntry`, `PayStatement`, `PayBatch`, … | No class, no `domain_class` mapping |
| 03 | `JobFile` "Job File" | `ChangeRequest`, `BillingRecord`, `PostJobReport`, `ActualVolume`, … | No class, no `domain_class` mapping |
| 03/01/01 | `JobRecord` "Job Record" | `JobRecord` (participant class only) | Not linked to the parent business entity `Job` |
| 03/01/01/01/01 | `PackageData` "Job and Package Data" | `PackageData` (participant class only) | Not linked to `Job`, `RecipePackage`, `ProcedureStep` |
| 03/01/02 | `PLC` | `PLC` (participant class only) | A hardware device typed as `entity`. Its stereotype should be reviewed. |

The optional schema 1.3 field `domain_class` is not set on any node in the tree.

### 2.3 Business entities with no owning sub-model (model 03)

| Level 0 entity | Owning control (inferred from collaboration text) | Documented in a sub-model? |
|---|---|---|
| InvitationToBid, Well, BidProposal, CementingProgram | BidAndProgram | No (control not decomposed) |
| CustomerScheduleRequest, CallSheet, ResourceAssignment | JobScheduling | No (control not decomposed) |
| Job, RecipePackage, ProcedureStep, UnitAssignment | EServiceExpressOperations | Yes (`03/01`) |
| PressureTest, OperationalObservation | EServiceExpressOperations | **No**: dropped from `03/01/domain-model.md` |
| ActualVolume, ChangeRequest, BillingRecord, PostJobReport | JobCloseout | No (control not decomposed). `JobFile` is the only trace. |

### 2.4 Sub-model domain models list participants, not business entities

From Level 2 down, every `domain-model.md` is the participant list redrawn as classes. For example, `03/01/01/domain-model.md` has `ExpressParent:::actor`, `SharedJobProcedure:::actor`, `ExpressService:::boundary`, `RecipeWorkflow:::control` and `JobRecord:::entity`. The business entities the boundary works on (`Job`, `RecipePackage`, `ProcedureStep`, `WITSConfiguration`) appear only in the sentence "inherits context from …". This matches `documentation-automation` Step 6 and its checklist item "class count equals participant count".

## 3. Root Cause by Skill

| Skill | Current behaviour | Gap |
|---|---|---|
| `hierarchy-management` | Decomposes one named control when asked. Scale management flags candidates only when a control has ≥ `decomposition_candidate_min_interactions` (5) messages. | It never asks for a decision on the remaining controls. The node status enum has no `leaf-by-decision` / `deferred` value. Interaction count is the wrong signal at Level 0. |
| `documentation-automation` | Builds `domain-model.md` with one class per collaboration participant. | It does not carry the parent's business entities into the child or assign them to it. It conflates the collaboration stereotype view with the domain model. |
| `hierarchy-validation` | Checks HV/HX/HN structural rules on folders that **exist**. | It has no rule for a control with no folder and no decision, and no rule for entity-to-class resolution. |
| `edps-compliance` | Groups A/B/C check only what is present. EP-4 checks the annotation only when a sub-folder exists. | It has no completeness rule, so a tree with one decomposed control out of four scores 100%. |
| `orgmodel-update` | "Validate entity references between domain model and collaborations" (§4) is listed but not defined. | It has no algorithm, no severity and no report output. |
| `edps-workflow-orchestrator` | Its S10 decomposition step completes after any single decomposition. | The completion gate does not need every control to have a decision. |

## 4. Requirements

Priorities: **M** = must, **S** = should, **C** = could.

### R1. Decomposition disposition for every control

| ID | Pri | Requirement | Owner skill |
|---|---|---|---|
| R1.1 | M | Every `control` participant in every `collaboration.md` shall have exactly one **decomposition disposition**: `decomposed`, `planned`, `leaf-by-decision`, or `out-of-scope`. | hierarchy-management (schema) |
| R1.2 | M | `hierarchy-metadata.json` schema 1.4 shall add `nodes.[id].disposition` (enum above) and `nodes.[id].disposition_rationale` (string, required unless `decomposed`). `status: "available"` stays for backward compatibility and maps to "no disposition recorded". | hierarchy-management |
| R1.3 | M | `build_metadata.py` shall keep `disposition` and `disposition_rationale` across refreshes, like `domain_class`. | hierarchy-management |
| R1.4 | M | The disposition shall also appear in the diagram as a comment after the participant: `%% Disposition: [ParticipantId] → planned \| leaf-by-decision \| out-of-scope — [rationale]`. This sits next to the existing `%% Decomposition:` comment. | hierarchy-management, documentation-automation |
| R1.5 | M | After any decomposition, `hierarchy-management` shall list the **sibling controls** in the same diagram that have no disposition and ask the user to choose one for each, rather than finish silently. | hierarchy-management |
| R1.6 | S | At Level 0 and Level 1, every control shall be a decomposition candidate whatever its interaction count. The message-count threshold shall apply only from Level 2 down. | hierarchy-management (scale-management) |
| R1.7 | M | The parent `main.md` `## Sub-Processes` section shall list **every** control: decomposed ones with links, the rest with their disposition and rationale. | documentation-automation, hierarchy-management |

**Acceptance**: for model 03, `03/main.md` lists four rows: `EServiceExpressOperations` linked to `01/`, and `BidAndProgram`, `JobScheduling` and `JobCloseout` each with a disposition and rationale. The new validation rule (R3.1) passes only when all four have one.

### R2. Entity resolution and allocation

| ID | Pri | Requirement | Owner skill |
|---|---|---|---|
| R2.1 | M | Every `entity` participant in a `collaboration.md` shall resolve to one or more business classes in the same model's `domain-model.md`, either by identical name or through `domain_class` in metadata. `domain_class` shall accept a list, so one participant such as `JobFile` can map to several classes. | hierarchy-management (schema), documentation-automation |
| R2.2 | M | Every business class in a model's `domain-model.md` shall record its **owning participant**: the `control` (or `entity` participant) in that model's collaboration whose scope holds it. Record it in a new `Owner` column of the entities table and in `domain-model.json` / metadata, if present. | documentation-automation, orgmodel-update |
| R2.3 | M | When a control is decomposed, `documentation-automation` shall **carry down** every business class owned by that control into the child `domain-model.md`. It shall keep the class name and entity ID, and it may refine attributes. A class may be left out only with a recorded reason, such as "out of scope for this boundary". | documentation-automation |
| R2.4 | M | `documentation-automation` Step 6 shall separate the **domain class diagram** (business entities and their relationships) from the **participant summary** (actor/boundary/control/entity roles). The checklist item "class count equals participant count" shall be replaced by R2.1 and R2.3. | documentation-automation |
| R2.5 | S | A business class owned by a control with disposition `planned` shall be reported as "pending allocation" until the sub-model exists, not as missing. | hierarchy-validation, edps-compliance |
| R2.6 | S | `orgmodel-update` §4 "Validate entity references between domain model and collaborations" shall be defined as R2.1 + R2.2, with its findings written to the update report. | orgmodel-update |
| R2.7 | C | Stereotype review: a participant labelled as a device or system (e.g. `PLC`, `HMI`) and typed `entity` shall raise an advisory to confirm the classification. | diagram-generatecollaboration |

**Acceptance**: in model 03, `JobFile` maps via `domain_class` to `ChangeRequest`, `BillingRecord`, `PostJobReport` and `ActualVolume`. `PressureTest` and `OperationalObservation` appear in `03/01/domain-model.md` or carry a recorded exclusion. `03/01/01/domain-model.md` contains `Job`, `RecipePackage`, `ProcedureStep` and `WITSConfiguration` as classes, and the `JobRecord` participant maps to `Job`.

### R3. Validation and compliance rules

| ID | Severity | Rule | Owner skill |
|---|---|---|---|
| R3.1 **HC-1** Control Disposition Coverage | ERROR (strict) / WARNING (relaxed) | Every `control` participant has a disposition (R1.1). Report each control that has none. | hierarchy-validation |
| R3.2 **HC-2** Disposition Rationale | WARNING | Every non-`decomposed` disposition has a non-empty rationale. | hierarchy-validation |
| R3.3 **HE-1** Entity Participant Resolves | ERROR | R2.1 holds for every `entity` participant. | hierarchy-validation |
| R3.4 **HE-2** Entity Ownership | WARNING | Every business class in a `domain-model.md` has an owner (R2.2) that is a participant of the same model. | hierarchy-validation |
| R3.5 **HE-3** Entity Carry-Down | ERROR | For each decomposed control, every business class it owns appears in the child `domain-model.md` or has a recorded exclusion (R2.3). | hierarchy-validation |
| R3.6 **EP-5** Decomposition Coverage | metric, not pass/fail | `edps-compliance` reports **coverage** = controls with any disposition ÷ all controls, and **decomposition depth coverage** = `decomposed` ÷ (`decomposed` + `planned`), per model and per level. | edps-compliance |
| R3.7 | M | `edps-compliance` shall not report `COMPLIANT` while HC-1, HE-1 or HE-3 has any failure. The score's denominator shall include these rules, so missing work lowers the score. | edps-compliance |
| R3.8 | M | `build_metadata.py --check` (HR-6) shall report `STALE` when a control's disposition comment and its metadata disagree. | hierarchy-management |

**Acceptance**: rerunning `hierarchy-validation` and `edps-compliance` on the current `OrgDocument/orgModel` without changing the model reports HC-1 failures for the 9 controls in §2.1 and HE-1 failures for `PayRecords` and `JobFile`, and the overall status is no longer `COMPLIANT`.

### R4. Workflow and reporting

| ID | Pri | Requirement | Owner skill |
|---|---|---|---|
| R4.1 | M | The orchestrator's S10 (hierarchy-management) completion gate shall need HC-1 to pass for the process. One decomposition is not enough. | edps-workflow-orchestrator |
| R4.2 | S | `hierarchy-index.md` shall show, per model, `decomposed / planned / leaf / out-of-scope` counts, and shall list `planned` controls as pending sub-models. | hierarchy-management |
| R4.3 | S | `org-model-map` shall show a `planned` control as a placeholder node, and shall draw business entities under their owning sub-model. | org-model-map |
| R4.4 | C | `edps-skill-navigator` shall suggest "decompose `[control]`" as the next step for each `planned` control. | edps-skill-navigator |

### R5. Migration and backward compatibility

| ID | Pri | Requirement |
|---|---|---|
| R5.1 | M | Schema 1.3 files stay valid. A missing `disposition` reads as "not recorded", which fails HC-1 in strict mode and only warns in relaxed mode. |
| R5.2 | M | `migration-tools` (or `build_metadata.py --op backfill`) shall offer a **preview** that lists, for each control, a proposed disposition (`decomposed` where a folder exists, otherwise `planned`) and, for each entity participant, a proposed `domain_class` matched by name or label. It shall write nothing until the user confirms. |
| R5.3 | M | Unit tests: add fixtures for (a) a diagram with a control that has no disposition, (b) an entity with no class, (c) a dropped carry-down class, and (d) `domain_class` as a list. Extend `test_build_metadata.py` and `test_metadata_schema.py`. Add the rules to `integration-testing`'s gate lint. |

## 5. Open Decisions

1. **Is full decomposition the target?** This document needs a *decision* for every control, not a *decomposition* for every control. If the organisation's EDPS standard is that every control must eventually be decomposed down to some level, `leaf-by-decision` should be limited to Level ≥ N, or removed. Please confirm the standard.
  **Decision:**  No. Control is a stereotype of an participant identified in a model. It can presents an organization, a system which can be decomposed. We don't target a full decomposition. For example, if we have an ERP system identified, we may only need to decomposed it to general function level with out details. 

2. **Severity of HC-1 in relaxed mode**: WARNING (proposed) or ERROR?

   **Decision:** WARNING

3. **Where entity ownership is recorded**: a column in `domain-model.md` (proposed, readable by people) or only in metadata (simpler to parse)? The proposal is both, with the metadata generated from the column.

   **Decision:** Agreed to the proposal

4. **Entity participants as aggregates**: should a collaboration `entity` such as `JobFile` that stands for several classes be allowed (R2.1 list mapping), or should the diagram list the individual entities?

   **Decision:** Diagram should list individual entities

## 6. Model Remediation After the Skills Are Updated

These steps apply after the skill changes land. Do not do them first.

1. Run the R5.2 backfill preview on `02` and `03`, then confirm a disposition for `PayAdmin`, `BidAndProgram`, `JobScheduling`, `JobCloseout`, `DataCollector` and the four Level 4 controls.
2. Decompose the controls marked `planned` with `hierarchy-management`, then run `documentation-automation` with entity carry-down (R2.3).
3. Add `domain_class` mappings for `JobFile`, `PayRecords`, `JobRecord` and `PackageData`, and restore `PressureTest` and `OperationalObservation` in `03/01`.
4. Rerun `hierarchy-validation` → `edps-compliance`, and replace the 2026-12-13 report.
