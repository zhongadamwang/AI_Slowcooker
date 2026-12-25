# Goals Analysis

**Project**: PRJ-11 — Building Skills Iteration 8
**Source**: [requirements.md](requirements.md) (R-001 to R-053)

## Business Goal
Make decomposition and entity allocation in the EDPS skills complete and visible: every control in every model has a recorded decomposition decision, every business entity has an owner and is carried down when its control is decomposed, and validation and compliance report missing work instead of scoring a partial model 100% compliant.

## Success Criteria
- **SC-001**: Every control participant can carry exactly one disposition (decomposed, planned, leaf-by-decision or out-of-scope) with a rationale, recorded in hierarchy-metadata.json schema 1.4 and as a %% Disposition: diagram comment, kept across metadata refreshes, and reported STALE by build_metadata.py --check when the two disagree. *(Ref: R-001, R-002, R-003, R-004, R-005, R-006, R-030)*
- **SC-002**: hierarchy-management asks for a disposition for each sibling control after any decomposition, treats every Level 0 and Level 1 control as a decomposition candidate, and the parent main.md Sub-Processes section lists every control with its link or its disposition and rationale. *(Ref: R-007, R-008, R-009, R-010)*
- **SC-003**: Every entity participant resolves to one business class, every business class records its owning participant in an Owner column and in the metadata, and diagrams list individual entities rather than aggregates. *(Ref: R-011, R-012, R-013, R-047)*
- **SC-004**: documentation-automation carries each class owned by a decomposed control down into the child domain model (or records why not), and keeps the domain class diagram separate from the participant summary. *(Ref: R-014, R-015, R-016, R-017)*
- **SC-005**: hierarchy-validation applies HC-1, HC-2 and HE-1 to HE-3 with the stated severities (HC-1 an ERROR in strict mode and a WARNING in relaxed mode), reports classes of planned controls as pending allocation, and orgmodel-update and diagram-generatecollaboration apply the same entity checks and advisory. *(Ref: R-018, R-019, R-020, R-021, R-022, R-023, R-024, R-025, R-038)*
- **SC-006**: edps-compliance reports EP-5 coverage metrics per model and level, counts the HC and HE rules in its score, and does not report COMPLIANT while HC-1, HE-1 or HE-3 fails. *(Ref: R-026, R-027, R-028, R-029)*
- **SC-007**: The orchestrator's S10 gate needs HC-1 to pass; hierarchy-index.md shows disposition counts and pending sub-models; the org model map shows planned controls and draws entities under their owners; the navigator suggests decomposing planned controls. *(Ref: R-031, R-032, R-033, R-034, R-035, R-036)*
- **SC-008**: Schema 1.3 metadata stays valid, a backfill preview proposes dispositions and domain_class mappings and writes nothing until confirmed, and the new fields and rules are covered by unit tests, fixtures and the gate lint. *(Ref: R-037, R-039, R-040, R-041, R-042, R-044, R-045)*
- **SC-009**: Before remediation, rerunning validation and compliance on this branch's unchanged orgModel reports HC-1 for the 46 controls with no disposition and HE-2 for every class with no owner, reports no HE-1 failure, and the status is not COMPLIANT. *(Ref: R-021, R-023, R-024, R-028)*
- **SC-010**: After the skills land, this branch's orgModel has a disposition for every control, an owner for every business class and no carry-down gap, and a rerun of hierarchy-validation and edps-compliance replaces the current compliance report. *(Ref: R-049, R-050, R-051, R-052, R-053)*

## Key Performance Indicators
- Controls with no disposition in this branch's orgModel: target 0 (from 46), after the model remediation (no date stated) *(Ref: R-050)*
- HC-1, HE-1 and HE-3 failures on this branch's orgModel: target 0, after the model remediation (no date stated) *(Ref: R-028, R-053)*
- EP-5 disposition coverage (controls with a disposition ÷ all controls): target 100% (from 11 of 57), after the model remediation (no date stated) *(Ref: R-001, R-026)*

## Constraints
- Schema 1.3 hierarchy-metadata.json files stay valid; status "available" keeps its meaning of no disposition recorded. *(Ref: R-004, R-037)*
- The backfill writes nothing until the user confirms its preview. *(Ref: R-041)*
- Full decomposition is not the target: a control may be leaf-by-decision at any level. *(Ref: R-046)*
- Diagrams list individual entities; one entity participant may not stand for several classes, so domain_class stays a single class. *(Ref: R-011, R-047, R-048)*
- The model remediation is done only after the skill changes have landed. *(Ref: R-049)*

## Assumptions
- The skill gaps found in the source's evidence tree (not in this repository) apply equally to this branch's orgModel, which is used for acceptance. *(Ref: R-050, R-053)*
- Model 02 has no diagram of its own (it is a pointer), so it contributes no controls or entity participants. *(Ref: R-050)*

## Open Questions
- Which control owns each of model 01's shared classes (ProjectRecord, RequirementsSet, DomainConcepts, TaskBreakdown, OrgModel, CheckReport), and is a class a child uses but does not own a carry-down case or only a reference? *(Ref: R-012, R-014)*
- Which disposition does the owner choose for each of the 46 controls with none, and are any to be decomposed (planned) within this project? *(Ref: R-050, R-051)*
- Are the could-priority items (the stereotype advisory and the navigator suggestion) in scope for this project? *(Ref: R-020, R-036)*
- Is SKILL-REQ-001 approved? It is still marked Draft — for review, though its four open decisions are answered. *(Ref: R-001)*

---
**Traceability:** Extracted from requirements R-001 to R-053
**Generated:** 2026-12-14T19:00:00Z
