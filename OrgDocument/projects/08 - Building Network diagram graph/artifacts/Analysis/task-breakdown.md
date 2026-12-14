# Task Breakdown Structure

## Project Overview
- **Project**: 08 - Building Network diagram graph (PRJ-08)
- **Total Tasks**: 16
- **Estimated Timeline**: TBD (run plan-estimateeffort)
- **Critical Path Length**: 9 tasks (provisional; plan-buildschedule computes the real one)
- **Scope**: No scope analysis was run, so all 21 requirements (R-001 to R-021) are in scope.
- **Sources**: requirements.json, goals.json, domain-concepts.json, domain-alignment.json, design-decisions.md

## Phase Breakdown

### Phase 1 - Decisions & Data Foundation
**Description**: Settle the remaining open questions and make hierarchy-metadata.json carry everything the map needs (DD-004, gaps G-01 to G-07).  
**Dependencies**: None  
**Duration**: TBD (plan-estimateeffort)

#### Tasks
- **T01** - Resolve Remaining Open Questions (*research*, *P0*, *effort TBD*)
  - **Description**: Answer the open questions that block design: which models count as related to a selected model and how they shrink into a shared level (OQ-3), whether the two views share one selection (OQ-4), how game-like, easy and not technically heavy will be judged (OQ-5), how the page picks up a refreshed hierarchy-metadata.json (OQ-2), and the delivery form of the page (REC-005: standalone HTML opened via file:// or hosted).
  - **Acceptance Criteria**:
    - [ ] OQ-2, OQ-3, OQ-4 and OQ-5 each have a recorded answer in design-decisions.md and a status of answered in requirements.md
    - [ ] Each of R-017, R-018, R-019 and R-021 has at least one agreed check (for example a walkthrough task list or a step count for updating) recorded in design-decisions.md
    - [ ] The page delivery form is decided and recorded
  - **Dependencies**: None
  - **Requirements**: R-008, R-010, R-017, R-018, R-019, R-020, R-021
  - **Deliverables**: Updated design-decisions.md; Updated requirements.md / goals.md open-question status
- **T02** - Extend hierarchy-metadata.json Schema (v1.3) (*design*, *P0*, *effort TBD*)
  - **Description**: Add the model information the map needs to the hierarchy-metadata.json schema in hierarchy-management/references/hierarchy-metadata-schema.md, keeping existing fields backward compatible: box_boundary per participant node (G-01), the process root as a node or a documented convention (G-04), optional domain_class on entity nodes (G-06), and box_boundary_count plus a note on how boundary_count differs (G-07).
  - **Acceptance Criteria**:
    - [ ] The schema reference documents schema_version 1.3 with box_boundary, root representation, domain_class and box_boundary_count, each with type, meaning and an example
    - [ ] A schema 1.2 file is still valid under 1.3 (all new fields optional or defaulted)
    - [ ] The difference between boundary_count (boundary-stereotype participants) and box_boundary_count (box boundaries) is stated in the schema reference
  - **Dependencies**: None
  - **Requirements**: R-001, R-002, R-003, R-004, R-005, R-015
  - **Deliverables**: hierarchy-metadata-schema.md v1.3
- **T03** - Add Build/Refresh Operation to hierarchy-management (*development*, *P0*, *effort TBD*)
  - **Description**: Add an operation to hierarchy-management that builds hierarchy-metadata.json for an existing orgModel process folder, or refreshes an existing one, by reading its collaboration.md files and sub-folders. It must work for processes that have never been decomposed (G-02), record each participant's box_boundary, and be safe to rerun after any orgModel edit (G-03).
  - **Acceptance Criteria**:
    - [ ] Given a process folder with no hierarchy-metadata.json, when the operation runs, then a schema 1.3 file is written listing the root and every participant with type, level, parent and box_boundary
    - [ ] Given a decomposed process, the generated tree matches the folder structure: every [NN]-[Name]Boundary folder appears as a decomposed node with the correct parent
    - [ ] Running the operation twice with no orgModel change produces an identical file apart from timestamps
    - [ ] Adding an entity participant to a collaboration.md and rerunning adds that node with the right box_boundary
    - [ ] The hierarchy-management gate and unit tests pass
  - **Dependencies**: T02
  - **Requirements**: R-001, R-002, R-003, R-004, R-005, R-020
  - **Deliverables**: Updated hierarchy-management SKILL.md; Build/refresh script and tests
- **T04** - Update Related Skills for Schema 1.3 (*integration*, *P1*, *effort TBD*)
  - **Description**: Bring the other skills that read or write hierarchy-metadata.json in line with schema 1.3: hierarchy-validation checks box_boundary against each collaboration.md; orgmodel-update and documentation-automation run the refresh operation after they change a collaboration diagram (G-03); change-impact-analysis and edps-compliance are confirmed to accept the new optional fields.
  - **Acceptance Criteria**:
    - [ ] hierarchy-validation reports an error when a node's box_boundary does not match a box in its source_diagram, and passes when it does
    - [ ] After orgmodel-update or documentation-automation changes a collaboration.md, hierarchy-metadata.json reflects the change without a manual step
    - [ ] change-impact-analysis and edps-compliance run without errors on a schema 1.3 file
    - [ ] integration-testing passes for the skill suite
  - **Dependencies**: T03
  - **Requirements**: R-020
  - **Deliverables**: Updated SKILL.md files and tests for the affected skills
- **T05** - Generate Metadata for Existing orgModel Processes (*integration*, *P0*, *effort TBD*)
  - **Description**: Run the build operation on every orgModel process (01 Skill Development, 02 UI Prototype, 03 Network Diagram Graph) and create the orgModel-level index of process metadata files (G-05). Report business entities with no matching domain-model class (DD-003) and fix or record each mismatch.
  - **Acceptance Criteria**:
    - [ ] Every orgModel process folder with a collaboration.md has a schema 1.3 hierarchy-metadata.json
    - [ ] An orgModel index lists each process and the path to its hierarchy-metadata.json
    - [ ] Every entity-type participant either matches a domain-model class by name or appears in a recorded mismatch list with a decision
  - **Dependencies**: T03
  - **Requirements**: R-001, R-002, R-005, R-013, R-020
  - **Deliverables**: hierarchy-metadata.json per orgModel process; orgModel index; Entity/class mismatch report

### Phase 2 - Map Data & Design
**Description**: Turn the orgModel into one map data file and design how the map looks and behaves.  
**Dependencies**: P1  
**Duration**: TBD (plan-estimateeffort)

#### Tasks
- **T06** - Design the Map Data Format (*design*, *P0*, *effort TBD*)
  - **Description**: Define the single data file the page reads: models (from hierarchy-metadata.json nodes), levels (derived from level, DD-005), box boundaries, business entities, their properties and relationships (from domain-model.md classes, DD-003), with stable IDs taken from the metadata (REC-003). Specify how related models are found, following T01's answer.
  - **Acceptance Criteria**:
    - [ ] The format is documented with a field table and an example covering every entity in domain-concepts.md's Org Model Content area
    - [ ] Each field states its source file and field (hierarchy-metadata.json, collaboration.md or domain-model.md)
    - [ ] A cross-boundary relationship can be identified from the data alone (both entity boundaries are present)
  - **Dependencies**: T01, T02
  - **Requirements**: R-001, R-002, R-003, R-004, R-005, R-006, R-010, R-013, R-014
  - **Deliverables**: Map data format specification
- **T07** - Build the Map Data Builder (*development*, *P0*, *effort TBD*)
  - **Description**: Write the builder that reads the orgModel index, each hierarchy-metadata.json and the domain-model.md class diagrams, and writes the map data file in T06's format. It lists any entity it could not match to a class.
  - **Acceptance Criteria**:
    - [ ] Run on the repository's orgModel, the builder writes a data file that validates against T06's format
    - [ ] Every model, box boundary and business entity in the metadata appears in the data file
    - [ ] An entity's properties equal its matching class's attributes, and its relationships equal that class's class-diagram relationships
    - [ ] Unmatched entities are listed in the builder's output instead of failing silently
  - **Dependencies**: T05, T06
  - **Requirements**: R-001, R-003, R-004, R-005, R-006, R-013, R-020
  - **Deliverables**: Builder script and tests; Generated map data file
- **T08** - Design the Map Interaction and Look (*design*, *P0*, *effort TBD*)
  - **Description**: Design the two-view layout and the exploration behaviour: the tree beside the relationship view, the bubble enlarging and related models shrinking into a shared level, boundaries and lines staying visible, entity property reveal, cross-boundary highlighting, and the game-like but simple feel. Produce a clickable mockup and walk through it with the project owner.
  - **Acceptance Criteria**:
    - [ ] A clickable mockup shows every interaction in R-009 to R-016 on sample data
    - [ ] The project owner has walked through the mockup and the feedback is recorded with a decision for each item
    - [ ] The design states what technical detail is deliberately hidden (R-019)
  - **Dependencies**: T01
  - **Requirements**: R-007, R-009, R-010, R-011, R-012, R-013, R-015, R-016, R-017, R-018, R-019
  - **Deliverables**: Interaction and visual design notes; Clickable mockup; Walkthrough feedback

### Phase 3 - Map Web Page
**Description**: Build the two views and the progressive exploration on the web page.  
**Dependencies**: P2  
**Duration**: TBD (plan-estimateeffort)

#### Tasks
- **T09** - Build Page Shell and Hierarchy View (*development*, *P0*, *effort TBD*)
  - **Description**: Create the web page in the delivery form chosen in T01, load the map data file, and build the hierarchy view: a model tree grouped by level, displayed beside the relationship view area, where selecting a model updates the shared selection.
  - **Acceptance Criteria**:
    - [ ] Opening the page shows the model tree with every model from the data file under its level
    - [ ] The tree and the relationship view area are visible side by side on a desktop screen
    - [ ] Selecting a model in the tree updates the selection used by the relationship view (per T01's OQ-4 answer)
  - **Dependencies**: T07, T08
  - **Requirements**: R-002, R-007, R-008, R-021
  - **Deliverables**: Web page with hierarchy view
- **T10** - Build the Relationship View (*development*, *P0*, *effort TBD*)
  - **Description**: Render a level in the relationship view: model bubbles with their submodels, box boundaries, the business entities inside each boundary, and relationship lines between entities.
  - **Acceptance Criteria**:
    - [ ] For a selected level, every box boundary, submodel and business entity from the data file is drawn
    - [ ] Every relationship between drawn entities appears as a line, including lines that cross boundaries
    - [ ] Actor, boundary-stereotype and control participants are not drawn as entities (DD-002)
  - **Dependencies**: T07, T08
  - **Requirements**: R-003, R-004, R-005, R-006
  - **Deliverables**: Relationship view
- **T11** - Build Focus and Exploration (*development*, *P0*, *effort TBD*)
  - **Description**: Implement model selection in the relationship view: the selected bubble enlarges, related models shrink into a shared level, boundaries and relationship lines stay visible, the selection stays in step with the tree, and the user can continue by selecting another model.
  - **Acceptance Criteria**:
    - [ ] Selecting a model enlarges its bubble and shrinks the models T01 defined as related
    - [ ] While a model is selected, all boundaries and relationship lines of the level remain visible
    - [ ] Selecting another model moves the focus to it without reloading or returning to the start
    - [ ] A selection made in either view is shown in the other
  - **Dependencies**: T09, T10
  - **Requirements**: R-008, R-009, R-010, R-011, R-012, R-016
  - **Deliverables**: Focus and exploration behaviour
- **T12** - Build Entity Properties and Cross-Boundary Highlighting (*development*, *P0*, *effort TBD*)
  - **Description**: Selecting a business entity reveals its properties; selecting a link between entities in different boundaries highlights both containing boundaries.
  - **Acceptance Criteria**:
    - [ ] Selecting an entity shows exactly the attributes of its matching domain-model class
    - [ ] A relationship line between entities in different boundaries can be selected
    - [ ] Selecting such a line highlights both boundaries that contain its two entities, and only those
    - [ ] Lines between entities in the same boundary do not trigger boundary highlighting
  - **Dependencies**: T11
  - **Requirements**: R-013, R-014, R-015
  - **Deliverables**: Properties panel; Cross-boundary highlighting
- **T13** - Polish the Game-like Feel and Ease of Use (*design*, *P1*, *effort TBD*)
  - **Description**: Apply the transitions, feedback and visual style from T08 so the map feels active and game-like, while keeping it simple to operate and free of unneeded technical detail.
  - **Acceptance Criteria**:
    - [ ] Every check agreed in T01 for R-017, R-018 and R-019 passes in a walkthrough
    - [ ] No raw file paths, JSON field names or stereotype codes appear in the page's default views
  - **Dependencies**: T12
  - **Requirements**: R-017, R-018, R-019
  - **Deliverables**: Polished page

### Phase 4 - Maintenance, Validation & Release
**Description**: Make updates a routine step, validate against the real orgModel, and document the map.  
**Dependencies**: P3  
**Duration**: TBD (plan-estimateeffort)

#### Tasks
- **T14** - Make Map Updates Routine (*deployment*, *P0*, *effort TBD*)
  - **Description**: Combine the metadata refresh, the data builder and the page update into one documented step so the page can be brought up to date after an orgModel change, in the way chosen for OQ-2.
  - **Acceptance Criteria**:
    - [ ] After adding an entity participant to an orgModel collaboration.md, running the documented update step shows the new entity on the page
    - [ ] The update step meets the ease-of-update check agreed in T01
  - **Dependencies**: T04, T07, T09
  - **Requirements**: R-020, R-021
  - **Deliverables**: Update script or command; Update instructions
- **T15** - End-to-End Validation (*testing*, *P0*, *effort TBD*)
  - **Description**: Validate the finished map against the real orgModel and every success criterion SC-001 to SC-008, including the walkthrough checks from T01.
  - **Acceptance Criteria**:
    - [ ] Each success criterion SC-001 to SC-008 has a recorded pass or fail with evidence
    - [ ] Every requirement R-001 to R-021 is traced to a passing check or a recorded exception
    - [ ] Any failure has a linked change document or follow-up task
  - **Dependencies**: T12, T13, T14
  - **Requirements**: R-001, R-002, R-003, R-004, R-005, R-006, R-007, R-008, R-009, R-010, R-011, R-012, R-013, R-014, R-015, R-016, R-017, R-018, R-019, R-020, R-021
  - **Deliverables**: Validation report
- **T16** - Write User and Maintainer Guide (*documentation*, *P2*, *effort TBD*)
  - **Description**: Write a short guide for people exploring the map and for maintainers who update it after orgModel changes.
  - **Acceptance Criteria**:
    - [ ] The user section explains selecting models, entities and cross-boundary links in plain language
    - [ ] The maintainer section lets someone who did not build the map run the update step successfully
  - **Dependencies**: T14
  - **Requirements**: R-018, R-020
  - **Deliverables**: Guide in artifacts/Documentation

## Dependency Analysis

### Critical Path
T02 → T03 → T05 → T07 → T09 → T11 → T12 → T13 → T15

### Parallel Execution Opportunities
- **Skill and metadata track**: T02, T03, T04, T05
- **Design track**: T01, T06, T08
- **Page track (after T07 and T08)**: T09, T10
- **Release track**: T14, T16

### Requirement Coverage
All 21 requirements are covered by at least one task. T15 traces every requirement to a validation check.

## Risk Assessment

| Task | Risk | Mitigation |
|---|---|---|
| T01 | Vague quality goals stay unmeasurable | Agree simple observable checks rather than numeric targets if no numbers are available |
| T02 | Other skills break on new fields | Keep fields optional; T04 checks every reader |
| T03 | Parsing Mermaid box blocks from Markdown is fragile | Reuse diagram-generatecollaboration's box conventions and test against every existing collaboration.md |
| T04 | Changes ripple into gates and the orchestrator catalogue | Run integration-testing after each skill change |
| T05 | Empty or placeholder processes (for example 03, and the empty '01 - Skill Development Process 2' folder) give an empty tree | Decide whether to include, skip or remove them and record it |
| T06 | Format couples the page to orgModel internals | Keep page-facing names (model, boundary, entity) and map them in the builder |
| T07 | Class-diagram parsing misses some relationship syntaxes | Test against all existing domain-model.md files |
| T08 | Game-like visuals add complexity | Check each effect against R-018 and R-019 during the walkthrough |
| T09 | Large trees become hard to read | Collapse levels by default beyond the first two |
| T10 | Dense levels clutter | Apply the layout rules from T08 and test on the largest existing diagram |
| T11 | Animation glitches when switching quickly | Cancel in-flight transitions on new selection |
| T12 | Thin lines are hard to click | Use a wider invisible hit area per T08 |
| T13 | Polish expands without end | Limit to the effects listed in T08 |
| T14 | Someone edits the orgModel and forgets the update | Run the update from orgmodel-update (T04) or document it in the orgModel workflow |
| T15 | Subjective criteria are disputed | Use the checks agreed in T01 |

---
**Generated**: 2026-12-10T00:00:00Z
