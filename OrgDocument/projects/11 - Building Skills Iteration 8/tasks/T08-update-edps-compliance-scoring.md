# T08 - Update edps-compliance Scoring

**Task ID**: T08
**Phase**: Phase 3 - Checks, Gates and Consumers
**Priority**: P0
**Estimated Effort**: 1.13 person-days (PERT 0.75/1/2, confidence 75%)
**Status**: Not Started
**Assigned**: Unassigned
**Category**: development
**Created**: 2026-12-14
**Last Updated**: 2026-12-14

## Description

Add EP-5: disposition coverage and decomposition depth coverage per model and level, as metrics. Include the HC and HE rules in the score's denominator, and never report COMPLIANT while HC-1, HE-1 or HE-3 fails.

## Detailed Requirements

- **Requirements**: R-026, R-027, R-028, R-029 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-006 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [ ] EP-5 is defined with both formulas — *Done when: SKILL.md*
- [ ] The status rule and the denominator include HC and HE — *Done when: SKILL.md scoring section*
- [ ] A worked example shows a tree with one of four controls decomposed scoring below COMPLIANT — *Done when: Example in SKILL.md*

## Deliverables

- `.github/skills/edps-compliance/SKILL.md`

## Dependencies

- T07 - Add the HC and HE Rules to hierarchy-validation

## Risks

- Score changes confuse readers of older reports — *Mitigation: State the rule change and date in the skill*
