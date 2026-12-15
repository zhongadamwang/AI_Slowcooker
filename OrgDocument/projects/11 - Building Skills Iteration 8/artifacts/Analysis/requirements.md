# Requirements Analysis Report

**Project**: PRJ-11
**Source**: [SKILL-REQ-001-decomposition-coverage-and-entity-allocation.md](../Source%20Materials/SKILL-REQ-001-decomposition-coverage-and-entity-allocation.md) (status Draft — for review; its open decisions 1–4 are answered)
**Generated**: 2026-12-14T18:00:00Z
**Total Requirements**: 53

## Requirements

| ID | Section | Text | Tags | Priority | Owner skill | Confidence |
|----|---------|------|------|----------|-------------|------------|
| R-001 | 4. R1 Decomposition disposition, R1.1 | Every control participant in every collaboration.md shall have exactly one decomposition disposition: decomposed, planned, leaf-by-decision or out-of-scope. | functional | must | hierarchy-management | high |
| R-002 | 4. R1 Decomposition disposition, R1.2 | hierarchy-metadata.json schema 1.4 shall add nodes.[id].disposition, holding one of decomposed, planned, leaf-by-decision or out-of-scope. | functional | must | hierarchy-management | high |
| R-003 | 4. R1 Decomposition disposition, R1.2 | hierarchy-metadata.json schema 1.4 shall add nodes.[id].disposition_rationale, a string that is required unless the disposition is decomposed. | functional | must | hierarchy-management | high |
| R-004 | 4. R1 Decomposition disposition, R1.2 | The node status value "available" shall stay for backward compatibility and shall mean that no disposition is recorded. | functional, constraint | must | hierarchy-management | high |
| R-005 | 4. R1 Decomposition disposition, R1.3 | build_metadata.py shall keep disposition and disposition_rationale across metadata refreshes, as it keeps domain_class. | functional | must | hierarchy-management | high |
| R-006 | 4. R1 Decomposition disposition, R1.4 | A control's disposition other than decomposed shall also appear in its collaboration diagram as the comment `%% Disposition: [ParticipantId] → planned \| leaf-by-decision \| out-of-scope — [rationale]`, next to the existing `%% Decomposition:` comments. | functional | must | hierarchy-management, documentation-automation | high |
| R-007 | 4. R1 Decomposition disposition, R1.5 | After any decomposition, hierarchy-management shall list the sibling controls in the same diagram that have no disposition and ask the user to choose one for each, rather than finish silently. | functional | must | hierarchy-management | high |
| R-008 | 4. R1 Decomposition disposition, R1.6 | At Level 0 and Level 1, every control shall be a decomposition candidate whatever its interaction count. | functional | should | hierarchy-management (scale-management) | high |
| R-009 | 4. R1 Decomposition disposition, R1.6 | The message-count threshold for decomposition candidates (decomposition_candidate_min_interactions) shall apply only from Level 2 down. | functional | should | hierarchy-management (scale-management) | high |
| R-010 | 4. R1 Decomposition disposition, R1.7 | A parent model's main.md `## Sub-Processes` section shall list every control in its diagram: decomposed controls with a link to their sub-model, and the others with their disposition and rationale. | functional | must | documentation-automation, hierarchy-management | high |
| R-011 | 4. R2 Entity resolution and allocation, R2.1 (as narrowed by decision 4) | Every entity participant in a collaboration.md shall resolve to one business class in the same model's domain-model.md, by identical name or through domain_class in the metadata. | functional | must | hierarchy-management (schema), documentation-automation | high |
| R-012 | 4. R2 Entity resolution and allocation, R2.2 | Every business class in a model's domain-model.md shall record its owning participant (the control or entity participant of that model's collaboration whose scope holds it) in a new Owner column of the entities table. | functional | must | documentation-automation, orgmodel-update | high |
| R-013 | 4. R2 Entity resolution and allocation, R2.2; decision 3 | A business class's owning participant shall also be recorded in the metadata (and in domain-model.json where one exists), generated from the Owner column. | functional | must | documentation-automation, orgmodel-update | high |
| R-014 | 4. R2 Entity resolution and allocation, R2.3 | When a control is decomposed, documentation-automation shall carry every business class owned by that control down into the child domain-model.md, keeping the class name and entity ID; it may refine the attributes. | functional | must | documentation-automation | high |
| R-015 | 4. R2 Entity resolution and allocation, R2.3 | A business class owned by a decomposed control may be left out of the child domain-model.md only with a recorded reason, such as "out of scope for this boundary". | functional | must | documentation-automation | high |
| R-016 | 4. R2 Entity resolution and allocation, R2.4 | documentation-automation Step 6 shall keep the domain class diagram (business entities and their relationships) separate from the participant summary (actor, boundary, control and entity roles). | functional | must | documentation-automation | high |
| R-017 | 4. R2 Entity resolution and allocation, R2.4 | The documentation-automation checklist item "class count equals participant count" shall be replaced by the entity-resolution (R-011) and carry-down (R-014, R-015) checks. | functional | must | documentation-automation | high |
| R-018 | 4. R2 Entity resolution and allocation, R2.5 | A business class owned by a control with disposition planned shall be reported as "pending allocation" until its sub-model exists, not as missing. | functional | should | hierarchy-validation, edps-compliance | high |
| R-019 | 4. R2 Entity resolution and allocation, R2.6 | orgmodel-update §4 "Validate entity references between domain model and collaborations" shall be defined as the entity-resolution (R-011) and ownership (R-012) checks, with its findings written to the update report. | functional | should | orgmodel-update | high |
| R-020 | 4. R2 Entity resolution and allocation, R2.7 | A participant labelled as a device or system (for example PLC or HMI) and typed entity shall raise an advisory asking to confirm the classification. | functional | could | diagram-generatecollaboration | medium |
| R-021 | 4. R3 Validation and compliance rules, R3.1 HC-1 | Rule HC-1 Control Disposition Coverage shall report each control participant that has no disposition, as an ERROR in strict mode and a WARNING in relaxed mode. | functional | — | hierarchy-validation | high |
| R-022 | 4. R3 Validation and compliance rules, R3.2 HC-2 | Rule HC-2 Disposition Rationale shall report, as a WARNING, each disposition other than decomposed that has an empty rationale. | functional | — | hierarchy-validation | high |
| R-023 | 4. R3 Validation and compliance rules, R3.3 HE-1 | Rule HE-1 Entity Participant Resolves shall report, as an ERROR, each entity participant that does not resolve to a business class (R-011). | functional | — | hierarchy-validation | high |
| R-024 | 4. R3 Validation and compliance rules, R3.4 HE-2 | Rule HE-2 Entity Ownership shall report, as a WARNING, each business class in a domain-model.md that has no owner, or whose owner is not a participant of the same model. | functional | — | hierarchy-validation | high |
| R-025 | 4. R3 Validation and compliance rules, R3.5 HE-3 | Rule HE-3 Entity Carry-Down shall report, as an ERROR, each business class owned by a decomposed control that is neither in the child domain-model.md nor covered by a recorded exclusion. | functional | — | hierarchy-validation | high |
| R-026 | 4. R3 Validation and compliance rules, R3.6 EP-5 | edps-compliance check EP-5 shall report disposition coverage (controls with any disposition ÷ all controls) per model and per level, as a metric rather than a pass/fail check. | functional | — | edps-compliance | high |
| R-027 | 4. R3 Validation and compliance rules, R3.6 EP-5 | edps-compliance check EP-5 shall report decomposition depth coverage (decomposed ÷ (decomposed + planned)) per model and per level. | functional | — | edps-compliance | high |
| R-028 | 4. R3 Validation and compliance rules, R3.7 | edps-compliance shall not report COMPLIANT while HC-1, HE-1 or HE-3 has any failure. | functional | must | edps-compliance | high |
| R-029 | 4. R3 Validation and compliance rules, R3.7 | The edps-compliance score's denominator shall include the HC and HE rules, so that missing work lowers the score. | functional | must | edps-compliance | high |
| R-030 | 4. R3 Validation and compliance rules, R3.8 | build_metadata.py --check (HR-6) shall report STALE when a control's disposition comment in the diagram and its disposition in the metadata disagree. | functional | must | hierarchy-management | high |
| R-031 | 4. R4 Workflow and reporting, R4.1 | The orchestrator's S10 (hierarchy-management) completion gate shall require HC-1 to pass for the process; a single decomposition shall not be enough. | functional | must | edps-workflow-orchestrator | high |
| R-032 | 4. R4 Workflow and reporting, R4.2 | hierarchy-index.md shall show, for each model, the counts of decomposed, planned, leaf-by-decision and out-of-scope controls. | functional | should | hierarchy-management | high |
| R-033 | 4. R4 Workflow and reporting, R4.2 | hierarchy-index.md shall list the planned controls as pending sub-models. | functional | should | hierarchy-management | high |
| R-034 | 4. R4 Workflow and reporting, R4.3 | The org model map shall show a planned control as a placeholder node. | functional | should | org-model-map | high |
| R-035 | 4. R4 Workflow and reporting, R4.3 | The org model map shall draw business entities under their owning sub-model. | functional | should | org-model-map | high |
| R-036 | 4. R4 Workflow and reporting, R4.4 | edps-skill-navigator shall suggest "decompose [control]" as the next step for each planned control. | functional | could | edps-skill-navigator | high |
| R-037 | 4. R5 Migration and backward compatibility, R5.1 | hierarchy-metadata.json files at schema 1.3 shall stay valid. | functional, constraint | must | hierarchy-management | high |
| R-038 | 4. R5 Migration and backward compatibility, R5.1 | A missing disposition shall read as "not recorded", which fails HC-1 in strict mode and only warns in relaxed mode. | functional | must | hierarchy-validation | high |
| R-039 | 4. R5 Migration and backward compatibility, R5.2 | A backfill preview shall propose a disposition for each control: decomposed where a sub-model folder exists, otherwise planned. | functional | must | migration-tools or build_metadata.py --op backfill | high |
| R-040 | 4. R5 Migration and backward compatibility, R5.2 | The backfill preview shall propose a domain_class for each entity participant, matched by name or label. | functional | must | migration-tools or build_metadata.py --op backfill | high |
| R-041 | 4. R5 Migration and backward compatibility, R5.2 | The backfill shall write nothing until the user confirms the preview. | functional, constraint | must | migration-tools or build_metadata.py --op backfill | high |
| R-042 | 4. R5 Migration and backward compatibility, R5.3 (a)–(c) | Unit-test fixtures shall be added for (a) a diagram with a control that has no disposition, (b) an entity participant with no class, and (c) a class dropped in carry-down. | functional | must | hierarchy-management, hierarchy-validation | high |
| R-043 | 4. R5 Migration and backward compatibility, R5.3 (d); decision 4 | A unit-test fixture for domain_class holding a list of classes is not needed, because decision 4 removes list mapping. | out-of-scope | must | — | high |
| R-044 | 4. R5 Migration and backward compatibility, R5.3 | test_build_metadata.py and test_metadata_schema.py shall be extended to cover the new fields and rules. | functional | must | hierarchy-management | high |
| R-045 | 4. R5 Migration and backward compatibility, R5.3 | The new rules shall be added to integration-testing's gate lint. | functional | must | integration-testing | high |
| R-046 | 5. Open Decisions, Decision 1 | Full decomposition is not the target: a control may stay leaf-by-decision at any level. A control can stand for an organization or a system, which may be decomposed only to the level that is useful (for example an ERP system only to its general functions). | constraint | — | — | high |
| R-047 | 5. Open Decisions, Decision 4 | Collaboration diagrams shall list individual entities: an entity participant that stands for several business classes is not allowed. | constraint | — | — | high |
| R-048 | 5. Open Decisions, R2.1; decision 4 | Mapping one entity participant to a list of classes through domain_class (the source's R2.1 list mapping) is not part of this work. | out-of-scope | — | — | high |
| R-049 | 6. Model Remediation, Preamble | The model remediation shall be done only after the skill changes have landed. | constraint | — | — | high |
| R-050 | 6. Model Remediation, Step 1, adapted to this branch | The backfill preview shall be run on this branch's orgModel (01 and 03; 02 has no diagram of its own), and a disposition shall be confirmed for each of the 46 controls that have none. | functional | — | hierarchy-management | high |
| R-051 | 6. Model Remediation, Step 2 | The controls marked planned shall be decomposed with hierarchy-management, and documentation-automation shall then be run with entity carry-down. | functional | — | hierarchy-management, documentation-automation | high |
| R-052 | 6. Model Remediation, Step 3, adapted to this branch | An owner shall be recorded for every business class in this branch's domain models, and a domain_class mapping added for any entity participant whose name differs from its class. | functional | — | documentation-automation, orgmodel-update | medium |
| R-053 | 6. Model Remediation, Step 4, adapted to this branch | hierarchy-validation and then edps-compliance shall be rerun on this branch's orgModel, and the result shall replace the current compliance report (PRJ-10 artifacts/Testing/compliance-report.md) as the latest one. | functional | — | hierarchy-validation, edps-compliance | medium |

## Acceptance on This Branch

The source's audit and acceptance examples come from a model tree that is not in this repository: commit `b1b01bc` on branch `update-existing-models`, with models "02 Operations Variable Pay" and "03 Cementing Service Operations". At the owner's direction (2026-12-14), acceptance uses this branch's orgModel instead. The source's own findings (§2) stay as the description of the problem.

### Baseline (audit of `OrgDocument/orgModel` at `db0cbcf`, 2026-12-14)

| Measure | Value |
|---|---|
| Models with a collaboration diagram | 13 (01, its 11 children, 03) |
| Models without a diagram | 02 (a pointer to 01/05/03 and 01/05/02) |
| Control participants | 57 |
| Decomposed (with a `%% Decomposition:` comment and a folder) | 11 (8 in 01, 3 in 01/05) |
| Controls with no disposition | 46: every control in 01/01–01/04, 01/05/01–01/05/03, 01/06–01/08 and 03 |
| Entity participants | 73, all resolving to a class of the same name (PRJ-10 DD-002) |
| Business classes with a recorded owner | 0 (no Owner column yet) |
| Metadata node status | 57 leaf, 46 available, 11 decomposed; `domain_class` set on no node |

Unlike the source's tree, the domain models here already list business classes rather than participants from Level 2 down, and no entity participant stands for several classes. So R-011 (checked by HE-1, R-023) and R-016 already hold on this branch; the HE-1 failure case is shown by unit-test fixture (b) of R-042.

### Acceptance criteria by group

- **4. R1 Decomposition disposition**: On this branch's model 03, 03/main.md `## Sub-Processes` lists three rows, ModelUpdate, MetadataRefresh and MapBuild, each with a disposition and rationale, and HC-1 passes for model 03 only when all three have one. 01/main.md lists its eight decomposed controls with links.
- **4. R2 Entity resolution and allocation**: On this branch, all 73 entity participants in models 01 and 03 resolve to a class of the same name (HE-1 passes). Every business class in 01, its children and 03 has an Owner that is a participant of the same model (HE-2 passes). For each of the 11 decompositions in model 01, every class owned by the decomposed control is in the child domain-model.md or has a recorded exclusion (HE-3 passes).
- **4. R3 Validation and compliance rules**: Rerunning hierarchy-validation and edps-compliance on this branch's orgModel before the remediation, without changing the models, reports HC-1 for the 46 controls that have no disposition (01/01–01/04, 01/05/01–01/05/03, 01/06–01/08 and 03) and HE-2 for every business class that has no owner; the overall status is not COMPLIANT. HE-1 reports no failure, because every entity participant already resolves by name, so its failure case is shown by unit-test fixture (b).
- **4. R5 Migration and backward compatibility**: Schema 1.3 metadata on this branch still validates; the backfill preview on 01 and 03 proposes decomposed for the 11 controls with a sub-model folder and planned for the other 46, and writes nothing until confirmed.

## Decisions Recorded in the Source

| Decision | Answer | Where it lands |
|---|---|---|
| 1. Is full decomposition the target? | No; a control may stay a leaf at any level | R-046 |
| 2. HC-1 severity in relaxed mode | WARNING | R-021 |
| 3. Where entity ownership is recorded | Both: a domain-model.md column, with metadata generated from it | R-012, R-013 |
| 4. Entity participants as aggregates | Not allowed; diagrams list individual entities | R-011 (one class), R-047; list mapping out of scope (R-043, R-048) |

## Open Questions

- **Owners of shared classes in model 01.** PRJ-10 DD-004 put the classes that several stages use (ProjectRecord, RequirementsSet, DomainConcepts, TaskBreakdown, OrgModel, CheckReport) in model 01. R-012 needs one owning participant per class. Which control owns each, and is a class used but not owned by a child a carry-down case (R-014) or only a reference? *(Ref: R-012, R-014)*
- **Status of the source.** SKILL-REQ-001 is marked "Draft — for review" and dated 2026-12-15. Its four open decisions are answered; is the document itself approved? *(Ref: all)*

## Glossary Suspects

- EDPS
- control participant
- entity participant
- decomposition disposition
- leaf-by-decision
- carry-down
- domain_class
- hierarchy-metadata.json
- schema 1.3 / 1.4
- HC-1, HC-2
- HE-1, HE-2, HE-3
- EP-5
- HR-6
- S10 completion gate
- strict / relaxed mode
- backfill preview
- org-model-map
