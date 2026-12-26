# Goals Analysis

## Business Goal
Describe how each business entity of the organization changes over time: every entity whose state changes has a lifecycle, a state diagram kept beside its class and linked to the messages that change it, proposed and checked by the skills so it stays in step with the model.

## Success Criteria
- SC-001: Every entity of the orgModel that needs a lifecycle has one, as a Mermaid state diagram in the Lifecycles section of its class home's domain-model.md that renders on GitHub; every other entity is recorded as needing none. *(Ref: R-002, R-004, R-007, R-008, R-009, R-015, R-016)*
- SC-002: The check reports whether each lifecycle is well formed, and warns, both ways, where lifecycles and the messages of the collaboration diagrams disagree. *(Ref: R-010, R-011, R-012, R-013, R-014, R-018)*
- SC-003: The new skill proposes which entities need a lifecycle and a draft lifecycle for each from the model, and the owner confirms them. *(Ref: R-016, R-017)*
- SC-004: After edps-documentation-automation or edps-orgmodel-update changes a model, its Lifecycles section is kept and the check runs. *(Ref: R-019, R-021)*
- SC-005: The new skill is organization-generic, has a completion gate, is catalogued in the workflow orchestrator and covered by the integration suite, which passes. *(Ref: R-003, R-020)*
- SC-006: An owner review confirms the lifecycles read correctly and help explain the entities. *(Ref: R-001, R-002, R-009)*

## Key Performance Indicators
- Entities needing a lifecycle that have one: target All of them; the rest recorded as needing none; Checked in T09. *(Ref: R-002, R-004, R-015)*
- Changing messages matched by a transition: target All, or each remaining warning explained; Checked in T09. *(Ref: R-011)*
- Transitions naming a message that does not exist: target None; Checked in T09. *(Ref: R-012)*
- Lifecycles kept when a model is rewritten: target Every one, in a test of each writing skill; Tested in T06 and T10. *(Ref: R-019, R-021)*

## Constraints
- Lifecycles live in the domain-model.md where the class is defined; the rest of the file is not changed. *(Ref: R-007, R-021)*
- Mismatches with the collaboration diagrams are warnings, not errors. *(Ref: R-013)*
- Showing lifecycles on the map or navigator, and states of processes themselves, are out of scope. *(Ref: R-005, R-006)*
- The skills stay organization-generic and do not refer to this project; this organization's lifecycles are written into its own orgModel. *(Ref: R-020)*

## Assumptions
- A level that uses an entity defined elsewhere points to the home's lifecycle rather than repeating it (R-008 follows from OQ-1 and awaits the owner's confirmation in T01). *(Ref: R-008)*
- The rest of a domain-model.md stays unchanged (R-021 follows from OQ-1 and awaits confirmation in T01). *(Ref: R-021)*
- Status and state properties are free text today, so their values come from the messages and the owner, not from an enumeration. *(Ref: R-015, R-017)*
- The deliverable verbs the Process Navigator uses are a good test of whether a message changes an entity; Read and other input verbs do not. *(Ref: R-014)*

## Open Questions
- None: OQ-1 to OQ-4 are answered, and the remaining design choices are made with the owner in T01.

---
**Traceability:** Extracted from requirements: R-001 to R-021
**Generated:** 2026-12-25T00:00:00Z
