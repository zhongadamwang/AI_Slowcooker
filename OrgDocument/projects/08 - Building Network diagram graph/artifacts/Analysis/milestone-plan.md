# Milestone Plan

**Project**: PRJ-08  
**Calendar**: start 2026-12-10, one person, Mon–Fri working days; public holidays and leave not deducted.

## M1 - Open questions settled
**Type**: review  
**Target**: **2026-12-11** (working day 1.12, one person); 1.12 (two people); 1.12 (unlimited)  
**Tasks**: T01  
**Depends on**: —  
**Stakeholders**: Project owner

**Criterion**: OQ-2 to OQ-5 answered and recorded in design-decisions.md; quality checks agreed

**Deliverables**:
- Updated design-decisions.md
- Updated requirements.md / goals.md open-question status

**Risks**:
- Vague quality goals stay unmeasurable — *Agree simple observable checks rather than numeric targets if no numbers are available*

## M2 - Metadata foundation ready
**Type**: phase_completion  
**Target**: **2026-12-29** (working day 13.1, one person); 10.12 (two people); 9.5 (unlimited)  
**Tasks**: T02, T03, T04, T05  
**Depends on**: —  
**Stakeholders**: Project owner, Skill maintainers

**Criterion**: Every orgModel process has a schema 1.3 hierarchy-metadata.json; related skills updated; integration-testing passes

**Deliverables**:
- hierarchy-metadata-schema.md v1.3
- Updated hierarchy-management SKILL.md
- Build/refresh script and tests
- Updated SKILL.md files and tests for the affected skills
- hierarchy-metadata.json per orgModel process
- orgModel index
- Entity/class mismatch report

**Risks**:
- Other skills break on new fields — *Keep fields optional; T04 checks every reader*
- Parsing Mermaid box blocks from Markdown is fragile — *Reuse diagram-generatecollaboration's box conventions and test against every existing collaboration.md*
- Changes ripple into gates and the orchestrator catalogue — *Run integration-testing after each skill change*

## M3 - Map design approved
**Type**: approval  
**Target**: **2027-01-05** (working day 18.77, one person); 6.79 (two people); 5.12 (unlimited)  
**Tasks**: T06, T08  
**Depends on**: M1, M2  
**Stakeholders**: Project owner

**Criterion**: Map data format documented; mockup walked through and feedback decided

**Deliverables**:
- Map data format specification
- Interaction and visual design notes
- Clickable mockup
- Walkthrough feedback

**Risks**:
- Format couples the page to orgModel internals — *Keep page-facing names (model, boundary, entity) and map them in the builder*
- Game-like visuals add complexity — *Check each effect against R-018 and R-019 during the walkthrough*

## M4 - Map data available
**Type**: delivery  
**Target**: **2027-01-11** (working day 22.1, one person); 11.98 (two people); 11.98 (unlimited)  
**Tasks**: T07  
**Depends on**: M2, M3  
**Stakeholders**: Project owner

**Criterion**: Builder produces a valid map data file from the real orgModel

**Deliverables**:
- Builder script and tests
- Generated map data file

**Risks**:
- Class-diagram parsing misses some relationship syntaxes — *Test against all existing domain-model.md files*

## M5 - Map explorable end to end
**Type**: delivery  
**Target**: **2027-01-28** (working day 35.66, one person); 23.29 (two people); 23.29 (unlimited)  
**Tasks**: T09, T10, T11, T12  
**Depends on**: M3, M4  
**Stakeholders**: Project owner, Map users

**Criterion**: Tree, relationship view, focus, entity properties and cross-boundary highlighting work on real data

**Deliverables**:
- Web page with hierarchy view
- Relationship view
- Focus and exploration behaviour
- Properties panel
- Cross-boundary highlighting

**Risks**:
- Large trees become hard to read — *Collapse levels by default beyond the first two*
- Dense levels clutter — *Apply the layout rules from T08 and test on the largest existing diagram*
- Animation glitches when switching quickly — *Cancel in-flight transitions on new selection*

## M6 - Release
**Type**: delivery  
**Target**: **2027-02-09** (working day 43.38, one person); 28.34 (two people); 28.34 (unlimited)  
**Tasks**: T13, T14, T15, T16  
**Depends on**: M2, M4, M5  
**Stakeholders**: Project owner, Map users

**Criterion**: All success criteria SC-001 to SC-008 pass in the validation report; update step and guide delivered

**Deliverables**:
- Polished page
- Update script or command
- Update instructions
- Validation report
- Guide in artifacts/Documentation

**Risks**:
- Polish expands without end — *Limit to the effects listed in T08*
- Someone edits the orgModel and forgets the update — *Run the update from orgmodel-update (T04) or document it in the orgModel workflow*
- Subjective criteria are disputed — *Use the checks agreed in T01*

---
**Generated**: 2026-12-10T00:00:00Z
