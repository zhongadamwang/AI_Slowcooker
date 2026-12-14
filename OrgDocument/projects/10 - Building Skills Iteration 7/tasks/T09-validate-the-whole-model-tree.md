# T09 - Validate the Whole Model Tree

**Task ID**: T09  
**Phase**: Phase 4 - Validation & Sign-off  
**Priority**: P0  
**Estimated Effort**: 2.83 person-days (PERT 2/2.5/5, confidence 62%)  
**Status**: Not Started  
**Assigned**: Unassigned  
**Category**: testing  
**Created**: 2026-12-13  
**Last Updated**: 2026-12-13

## Description

Refresh the hierarchy metadata and index, then run hierarchy-validation, edps-compliance, build_metadata.py --index and the org model map build on the whole tree. Fix what they find. Record any skill that blocked good modeling with change-management instead of changing the skill.

## Detailed Requirements

- **Requirements**: R-003, R-004, R-034, R-035, R-036, R-037, R-038, R-039, R-040, R-042 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-006, SC-007 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] hierarchy-validation reports no errors on the whole tree — *Done when: Report saved in artifacts/Testing*
- [ ] edps-compliance passes — *Done when: Report saved in artifacts/Testing*
- [ ] build_metadata.py --index reports no invalid or old-naming models — *Done when: Output recorded in the validation report*
- [ ] The org model map builds with 0 no-class warnings, shows at least 3 levels, and has relationships joining entities across models — *Done when: Map page rebuilt with --refresh; counts recorded in the validation report*
- [ ] Any skill obstacle is recorded as a change document, not fixed in the skill — *Done when: Changes/ entries, or 'none' stated*

## Deliverables

- artifacts/Testing/validation-report.md
- Check reports

## Dependencies

- T04 - Model the Initialization, Requirements, Domain and Planning Children
- T05 - Model the Change, Compliance and Orchestration Children
- T07 - Turn Model 02 into a Pointer
- T08 - Model 03 as Org Model Maintenance and Viewing

## Risks

- The number of cross-model relationships needed is not stated (open question) — *Mitigation: Record the count; ask the owner if it looks thin*
