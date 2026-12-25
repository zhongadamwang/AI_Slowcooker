# Task Breakdown Structure

## Project Overview
- **Project**: PRJ-11 — Building Skills Iteration 8
- **Total Tasks**: 15 in 5 phases
- **Estimated Timeline**: TBD (plan-estimateeffort, plan-buildschedule)
- **Critical Path Length**: 9 tasks (provisional)
- **Sources**: [requirements.md](requirements.md), [goals.md](goals.md)

## Phase Breakdown

### Phase 1 - Metadata and Scripts
**Description**: Add dispositions and ownership to the metadata schema and build_metadata.py, with the backfill preview.  
**Dependencies**: None  
**Duration**: TBD

#### Tasks
- **T01** - Extend the Metadata Schema to 1.4 (*development*, *P0*)
  - **Description**: Add nodes.[id].disposition (decomposed, planned, leaf-by-decision, out-of-scope), nodes.[id].disposition_rationale (required unless decomposed) and an owner field for business classes to hierarchy-metadata.json schema 1.4. Keep domain_class a single class name, keep status "available" meaning no disposition recorded, and keep schema 1.3 files valid. Update metadata_schema.py, the schema reference and test_metadata_schema.py.
  - **Acceptance Criteria**:
    - [ ] metadata_schema.py accepts the four disposition values and rejects any other
    - [ ] A non-decomposed disposition with no rationale is rejected
    - [ ] Every schema 1.3 hierarchy-metadata.json in OrgDocument/orgModel still validates
    - [ ] The schema reference documents the new fields, their meaning and the status "available" mapping
  - **Dependencies**: None
  - **Requirements**: R-002, R-003, R-004, R-011, R-013, R-037, R-044
  - **Deliverables**: `.github/skills/edps-hierarchy-management/scripts/metadata_schema.py`, `.github/skills/edps-hierarchy-management/scripts/test_metadata_schema.py`, `.github/skills/edps-hierarchy-management/references/hierarchy-metadata-schema.md`
- **T02** - Read Dispositions and Owners in build_metadata.py (*development*, *P0*)
  - **Description**: Teach build_metadata.py to read %% Disposition: comments and the domain-model.md Owner column, write disposition, rationale and owner into the metadata, keep them across refreshes like domain_class, report STALE in --check when a disposition comment and the metadata disagree, and show per-model disposition counts and pending planned sub-models in hierarchy-index.md.
  - **Acceptance Criteria**:
    - [ ] A %% Disposition: comment is written to the node's disposition and rationale
    - [ ] Disposition, rationale and owner survive a refresh
    - [ ] --check reports STALE when the diagram comment and the metadata disagree
    - [ ] hierarchy-index.md shows decomposed / planned / leaf / out-of-scope counts per model and lists planned controls
  - **Dependencies**: T01
  - **Requirements**: R-005, R-006, R-013, R-030, R-032, R-033, R-044
  - **Deliverables**: `.github/skills/edps-hierarchy-management/scripts/build_metadata.py`, `.github/skills/edps-hierarchy-management/scripts/test_build_metadata.py`, `.github/skills/edps-hierarchy-management/references/build-refresh.md`
- **T03** - Add the Backfill Preview (*development*, *P0*)
  - **Description**: Add build_metadata.py --op backfill (or the migration-tools equivalent): a preview that proposes, for each control, decomposed where a sub-model folder exists and planned otherwise, and, for each entity participant, a domain_class matched by name or label. It writes nothing until the user confirms.
  - **Acceptance Criteria**:
    - [ ] The preview lists a proposed disposition for every control and a proposed domain_class for every entity participant
    - [ ] Nothing is written without confirmation
    - [ ] Confirmed proposals are written as diagram comments and metadata
  - **Dependencies**: T02
  - **Requirements**: R-039, R-040, R-041
  - **Deliverables**: `.github/skills/edps-hierarchy-management/scripts/build_metadata.py`, `.github/skills/edps-hierarchy-management/scripts/test_build_metadata.py`

### Phase 2 - Skill Instructions
**Description**: Change what hierarchy-management, documentation-automation, orgmodel-update and diagram-generatecollaboration tell the user and agent to do.  
**Dependencies**: P1  
**Duration**: TBD

#### Tasks
- **T04** - Update hierarchy-management's Instructions (*documentation*, *P0*)
  - **Description**: Make every control need a disposition: add the %% Disposition: syntax, the step that lists sibling controls with no disposition after a decomposition and asks for one, every Level 0 and Level 1 control as a candidate with the message threshold from Level 2 down, the Sub-Processes listing of every control, and decision 1 (a control may stay a leaf at any level).
  - **Acceptance Criteria**:
    - [ ] SKILL.md says each control needs one of the four dispositions and how it is recorded
    - [ ] The decompose operation ends by asking about sibling controls with no disposition
    - [ ] scale-management.md applies the message threshold only from Level 2 down
    - [ ] navigation.md's Sub-Processes table lists every control, with links or disposition and rationale
  - **Dependencies**: T01
  - **Requirements**: R-001, R-006, R-007, R-008, R-009, R-010, R-046
  - **Deliverables**: `.github/skills/edps-hierarchy-management/SKILL.md`, `.github/skills/edps-hierarchy-management/references/scale-management.md`, `.github/skills/edps-hierarchy-management/references/navigation.md`, `.github/skills/edps-hierarchy-management/references/decomposition-patterns.md`
- **T05** - Update documentation-automation for Ownership and Carry-Down (*documentation*, *P0*)
  - **Description**: Change Step 6 so domain-model.md has a domain class diagram of business entities, kept apart from the participant summary, and an entities table with an Owner column. When a control is decomposed, carry down every class it owns with its name and entity ID, or record why a class is left out. List every control in Sub-Processes, list individual entities in diagrams, and replace the checklist item "class count equals participant count" with the resolution and carry-down checks.
  - **Acceptance Criteria**:
    - [ ] Step 6 describes the class diagram and the participant summary separately
    - [ ] The domain-model template has an Owner column and an exclusions list
    - [ ] The carry-down rule names what is kept (name, entity ID) and how an exclusion is recorded
    - [ ] The old checklist item is gone and the new checks are listed
  - **Dependencies**: T01
  - **Requirements**: R-010, R-011, R-012, R-014, R-015, R-016, R-017, R-047
  - **Deliverables**: `.github/skills/edps-documentation-automation/SKILL.md`
- **T06** - Update orgmodel-update and diagram-generatecollaboration (*documentation*, *P1*)
  - **Description**: Define orgmodel-update §4 "Validate entity references" as the entity-resolution and ownership checks, with findings in the update report. Add the diagram rule that entity participants are individual entities, and the advisory for a device or system typed entity (could priority).
  - **Acceptance Criteria**:
    - [ ] orgmodel-update §4 has the algorithm, severity and report section
    - [ ] diagram-generatecollaboration says entity participants are individual business entities
    - [ ] The device/system advisory is described, or recorded as deferred if the owner rules could items out
  - **Dependencies**: T05
  - **Requirements**: R-019, R-020, R-047
  - **Deliverables**: `.github/skills/edps-orgmodel-update/SKILL.md`, `.github/skills/edps-diagram-generatecollaboration/references/stereotype-classification.md`

### Phase 3 - Checks, Gates and Consumers
**Description**: Add the HC and HE rules, the compliance changes, the S10 gate, the navigator, the map and the lint.  
**Dependencies**: P1  
**Duration**: TBD

#### Tasks
- **T07** - Add the HC and HE Rules to hierarchy-validation (*development*, *P0*)
  - **Description**: Add HC-1 (control disposition coverage; ERROR strict, WARNING relaxed), HC-2 (rationale), HE-1 (entity participant resolves), HE-2 (ownership) and HE-3 (carry-down) to hierarchy-validation, with a script that applies them, like check_box_boundaries.py, and unit tests with fixtures for a control with no disposition, an entity with no class and a dropped carry-down class. Classes owned by a planned control are reported as pending allocation.
  - **Acceptance Criteria**:
    - [ ] SKILL.md defines HC-1, HC-2 and HE-1 to HE-3 with severities
    - [ ] The script reports each rule's findings and exits non-zero on an ERROR
    - [ ] Fixtures (a), (b) and (c) each fail the right rule
    - [ ] A missing disposition fails HC-1 in strict mode and warns in relaxed mode
    - [ ] A class owned by a planned control is reported as pending allocation, not missing
  - **Dependencies**: T01, T02
  - **Requirements**: R-018, R-021, R-022, R-023, R-024, R-025, R-038, R-042
  - **Deliverables**: `.github/skills/edps-hierarchy-validation/SKILL.md`, `.github/skills/edps-hierarchy-validation/scripts/check_decomposition_coverage.py`, `.github/skills/edps-hierarchy-validation/scripts/test_check_decomposition_coverage.py`
- **T08** - Update edps-compliance Scoring (*development*, *P0*)
  - **Description**: Add EP-5: disposition coverage and decomposition depth coverage per model and level, as metrics. Include the HC and HE rules in the score's denominator, and never report COMPLIANT while HC-1, HE-1 or HE-3 fails.
  - **Acceptance Criteria**:
    - [ ] EP-5 is defined with both formulas
    - [ ] The status rule and the denominator include HC and HE
    - [ ] A worked example shows a tree with one of four controls decomposed scoring below COMPLIANT
  - **Dependencies**: T07
  - **Requirements**: R-026, R-027, R-028, R-029
  - **Deliverables**: `.github/skills/edps-compliance/SKILL.md`
- **T09** - Gate S10 on HC-1, Navigator Suggestion and Lint (*integration*, *P0*)
  - **Description**: Make the orchestrator's S10 completion gate need HC-1 to pass for the process, add the navigator's "decompose [control]" suggestion for planned controls (could priority), and add the new rules to integration-testing's gate lint.
  - **Acceptance Criteria**:
    - [ ] hierarchy-management/gate.json has a hard check that runs HC-1
    - [ ] run_gate.py supports the check, with a test
    - [ ] The navigator suggestion is described, or deferred if could items are ruled out
    - [ ] run_gate.py --lint and the integration suite pass
  - **Dependencies**: T07
  - **Requirements**: R-031, R-036, R-045
  - **Deliverables**: `.github/skills/edps-hierarchy-management/gate.json`, `.github/skills/edps-workflow-orchestrator/scripts/run_gate.py`, `.github/skills/edps-skill-navigator/SKILL.md`, `.github/skills/edps-integration-testing/scripts/run_suite.py`
- **T10** - Show Dispositions and Owners in the Org Model Map (*development*, *P1*)
  - **Description**: Show a planned control as a placeholder node, and draw business entities under their owning sub-model, in the map data and the page.
  - **Acceptance Criteria**:
    - [ ] build_map_data.py emits planned controls as placeholder nodes
    - [ ] Entities are placed under their owner when an owner is recorded
    - [ ] The page shows placeholder nodes distinctly
  - **Dependencies**: T02
  - **Requirements**: R-034, R-035
  - **Deliverables**: `.github/skills/edps-org-model-map/scripts/build_map_data.py`, `.github/skills/edps-org-model-map/references/map-data-format.md`, `.github/skills/edps-org-model-map/assets/map-scene.js`

### Phase 4 - Acceptance Before Remediation
**Description**: Show on this branch's unchanged orgModel that the new checks report the missing work.  
**Dependencies**: P2, P3  
**Duration**: TBD

#### Tasks
- **T11** - Acceptance Run Before Remediation (*testing*, *P0*)
  - **Description**: On this branch's unchanged orgModel, run hierarchy-validation and edps-compliance with the new rules, the schema validator, the backfill preview, the lint and the suite, and record the results against the acceptance baseline.
  - **Acceptance Criteria**:
    - [ ] HC-1 reports the 46 controls with no disposition
    - [ ] HE-2 reports every business class with no owner; HE-1 reports none
    - [ ] The compliance status is not COMPLIANT
    - [ ] Schema 1.3 metadata validates; the backfill preview proposes 11 decomposed and 46 planned and writes nothing
    - [ ] Lint and suite pass
  - **Dependencies**: T03, T04, T05, T06, T08, T09, T10
  - **Requirements**: R-021, R-023, R-024, R-028, R-037, R-041
  - **Deliverables**: `artifacts/Testing/acceptance-before-remediation.md`

### Phase 5 - Model Remediation and Close
**Description**: Record the owner's decisions in this branch's orgModel, recheck it, and close.  
**Dependencies**: P4  
**Duration**: TBD

#### Tasks
- **T12** - Owner Decisions on Dispositions and Ownership (*research*, *P0*)
  - **Description**: Review the backfill preview with the owner and record a disposition and rationale for each of the 46 controls, the owner of each business class (including model 01's shared classes), and which planned controls, if any, are decomposed in this project.
  - **Acceptance Criteria**:
    - [ ] Every one of the 46 controls has an owner-chosen disposition and rationale
    - [ ] Every business class in 01, its children and 03 has an owner
    - [ ] The set of controls to decompose in this project is agreed
  - **Dependencies**: T03, T11
  - **Requirements**: R-012, R-046, R-050
  - **Deliverables**: `artifacts/Analysis/disposition-decisions.md`
- **T13** - Apply the Remediation to the orgModel (*integration*, *P0*)
  - **Description**: Write the decisions into this branch's orgModel: %% Disposition: comments, Sub-Processes rows, Owner columns, carried-down classes or exclusions, domain_class mappings where names differ, and any agreed decompositions with documentation-automation. Refresh the metadata.
  - **Acceptance Criteria**:
    - [ ] Every control has a disposition in the diagram and the metadata
    - [ ] Every business class has an owner and every carry-down passes
    - [ ] Agreed decompositions have full child models
  - **Dependencies**: T12
  - **Requirements**: R-049, R-051, R-052
  - **Deliverables**: `OrgDocument/orgModel/01`, `OrgDocument/orgModel/03`
- **T14** - Recheck the orgModel and Replace the Compliance Report (*testing*, *P0*)
  - **Description**: Rerun hierarchy-validation and edps-compliance, rebuild the org model map, run the lint and suite, and write the new compliance report that replaces PRJ-10's as the latest.
  - **Acceptance Criteria**:
    - [ ] HC-1, HE-1 and HE-3 report nothing; EP-5 coverage is 100%
    - [ ] The report is marked as replacing PRJ-10 artifacts/Testing/compliance-report.md
    - [ ] The map is rebuilt and renders with no console errors
  - **Dependencies**: T13
  - **Requirements**: R-053
  - **Deliverables**: `artifacts/Testing/compliance-report.md`, `artifacts/Testing/hierarchy-validation-report.md`, `OrgDocument/orgModel/org-model-map.html`
- **T15** - Owner Review and Close (*documentation*, *P1*)
  - **Description**: Summarise what changed in the skills and the orgModel, walk the owner through it, and record their sign-off.
  - **Acceptance Criteria**:
    - [ ] A change summary lists every skill change and the model changes
    - [ ] The owner's sign-off is quoted in the task
  - **Dependencies**: T14
  - **Requirements**: R-053
  - **Deliverables**: `artifacts/Documentation/change-summary.md`

## Dependency Analysis

### Critical Path (provisional)
T01 → T02 → T07 → T08 → T11 → T12 → T13 → T14 → T15

### Parallel Execution Opportunities
- **Skill instructions**: T04, T05, T06
- **Backfill**: T03
- **Gate, navigator and map**: T09, T10

### Requirement Coverage
51 of 53 requirements are covered. Not covered, by decision 4: R-043 (list-valued domain_class fixture) and R-048 (list mapping).

## Risk Assessment
- **Remediation size**: the 46 controls each need an owner decision; decomposing many of them would multiply the work. T12 agrees what is decomposed now, and the rest stays planned.
- **Shared classes in model 01**: ownership of classes several stages use is an open question; T05 sets the rule and T12 applies it.
- **Gate strictness**: the new S10 check can block older processes; relaxed archetypes treat HC-1 as soft and the backfill gives a quick path.
- **Source status**: SKILL-REQ-001 is still marked Draft; confirm before the skill changes are released.
