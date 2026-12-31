# Goals Analysis

## Business Goal
Make the orgModel enough for an agent to work from: each model's business rules and constraints kept beside its other models, each usable on its own and traced to its source for tracing only, extracted by a skill, cited by the other models and checked, so the project's source materials and analysis are opened only when tracing is allowed.

## Success Criteria
- SC-001: Each orgModel model's business rules and constraints are in rules.md and rules.json beside its other models, each with an ID, a plain statement, a kind, what it applies to and a source reference, in the lowest model it applies to. *(Ref: R-003, R-004, R-005, R-006, R-017, R-019)*
- SC-002: A new organization-generic skill extracts rules from a project's analysis with their sources and stable IDs, edps-orgmodel-update applies the accepted ones, and the skill is gated, catalogued and covered by the suite. *(Ref: R-008, R-009, R-010, R-016, R-023)*
- SC-003: Use-case scripts and API model errors cite rules by ID and the alignment round checks rules and their references; lifecycle transitions may cite rules, checked by the lifecycle check. *(Ref: R-011, R-012, R-022)*
- SC-004: The orgModel's source references are trace-only and checked as such, and a stated context rule tells agents to work from the orgModel and open project sources only when tracing is allowed. *(Ref: R-002, R-007, R-013, R-014, R-020)*
- SC-005: All 14 existing Business Rules sections are migrated: rules moved to the new format with sources traced or stated unknown, design decisions reclassified or left out; the other models keep their shape and the suite passes. *(Ref: R-001, R-015, R-018, R-021, R-024)*
- SC-006: An owner review confirms the migrated rules read correctly and that an agent can answer questions about a process's rules from the orgModel alone. *(Ref: R-007, R-021)*

## Key Performance Indicators
- Existing Business Rules statements migrated or reclassified: target All 63; Checked in T10. *(Ref: R-015, R-021)*
- Rules with a source reference, or a stated unknown source: target All; Checked in T05 and T10. *(Ref: R-006, R-019)*
- Rule citations that resolve: target All, in the worked example and the orgModel; Checked in T06 and T12. *(Ref: R-011, R-012)*
- Rule statements that need a project file to be understood: target None; Reviewed in T13. *(Ref: R-007, R-013)*

## Constraints
- Rules live in rules.md and rules.json in each model folder; the domain model's Business Rules section becomes a pointer. *(Ref: R-017)*
- Only the organization's process and data rules are kept; project-only constraints stay in the project's goals. *(Ref: R-018)*
- edps-orgmodel-update stays the only writer to the orgModel, after the owner accepts. *(Ref: R-009)*
- Existing Source Requirements lines are not rewritten in this project. *(Ref: R-020)*
- Rules are statements, not executable logic; the other models change only to allow rule citations. *(Ref: R-024)*
- The skills stay organization-generic. *(Ref: R-016)*

## Assumptions
- Most existing rules can be traced through the projects' requirements and git history; those that cannot are marked as of unknown source. *(Ref: R-006, R-015)*
- This orgModel has no use-case or API models, so rule citations are proved on the skills' worked example and fixtures. *(Ref: R-011, R-022)*
- The rule ID scheme, the citation syntax and the findings are settled with the owner in the design (T01). *(Ref: R-004, R-011, R-012)*
- Lifecycle transitions and API errors already name conditions that rules can replace without changing those models' shapes. *(Ref: R-022, R-024)*

## Open Questions
- None: OQ-1 to OQ-7 are answered, and the remaining design choices are made with the owner in T01.

---
**Traceability:** Extracted from requirements: R-001 to R-024
**Generated:** 2026-12-30T00:00:00Z
