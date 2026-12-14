# T09 - Validate the Whole Model Tree

**Task ID**: T09  
**Phase**: Phase 4 - Validation & Sign-off  
**Priority**: P0  
**Estimated Effort**: 2.83 person-days (PERT 2/2.5/5, confidence 62%)  
**Status**: Completed  
**Assigned**: Unassigned  
**Category**: testing  
**Created**: 2026-12-13  
**Last Updated**: 2026-12-13  
**Started**: 2026-12-13  
**Completed**: 2026-12-13

## Description

Refresh the hierarchy metadata and index, then run hierarchy-validation, edps-compliance, build_metadata.py --index and the org model map build on the whole tree. Fix what they find. Record any skill that blocked good modeling with change-management instead of changing the skill.

## Detailed Requirements

- **Requirements**: R-003, R-004, R-034, R-035, R-036, R-037, R-038, R-039, R-040, R-042 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-006, SC-007 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] hierarchy-validation reports no errors on the whole tree — *Done when: Report saved in artifacts/Testing*
- [x] edps-compliance passes — *Done when: Report saved in artifacts/Testing*
- [x] build_metadata.py --index reports no invalid or old-naming models — *Done when: Output recorded in the validation report*
- [x] The org model map builds with 0 no-class warnings, shows at least 3 levels, and has relationships joining entities across models — *Done when: Map page rebuilt with --refresh; counts recorded in the validation report*
- [x] Any skill obstacle is recorded as a change document, not fixed in the skill — *Done when: Changes/ entries, or 'none' stated*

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

## Result

- **Hierarchy validation: pass.** HV-2 failed in all 11 children of model 01 and was fixed by adding the parent skill group as the actor outside each box ([DD-008](../artifacts/Analysis/design-decisions.md)). [Report](../artifacts/Testing/hierarchy-validation-report.md).
- **EDPS compliance: pass, one accepted exception.** VR-1 on the GitHub external-system box in 01/01, recorded as [SKILL-CHG-002](../artifacts/Changes/2026-12-13-SKILL-CHG-002-vr1-external-system-box.md); EP-1 (model 02) and EP-3 (models 01, 03) fixed. [Report](../artifacts/Testing/compliance-report.md).
- **Metadata and index:** no invalid or old-naming model.
- **Map:** 15 models, 4 levels, 50 entities all with a class, 82 relationships (31 across models), 0 warnings.
- **Skill obstacles:** SKILL-CHG-002, not fixed in the skill.
- **Other checks:** lint 43/43; suite 102/102; 0 broken links. The use-case-model finding is recorded for later ([DD-009](../artifacts/Analysis/design-decisions.md)).
- [Validation report](../artifacts/Testing/validation-report.md).

**Decision:** the owner accepted the VR-1 exception (SKILL-CHG-002, option A) on 2026-12-13, so edps-compliance passes with that one exception.
