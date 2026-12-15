# T08 - Update edps-compliance Scoring

**Task ID**: T08
**Phase**: Phase 3 - Checks, Gates and Consumers
**Priority**: P0
**Estimated Effort**: 1.13 person-days (PERT 0.75/1/2, confidence 75%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: development
**Created**: 2026-12-14
**Last Updated**: 2026-12-15  
**Started**: 2026-12-15  
**Completed**: 2026-12-15

## Description

Add EP-5: disposition coverage and decomposition depth coverage per model and level, as metrics. Include the HC and HE rules in the score's denominator, and never report COMPLIANT while HC-1, HE-1 or HE-3 fails.

## Detailed Requirements

- **Requirements**: R-026, R-027, R-028, R-029 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-006 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] EP-5 is defined with both formulas — *Done when: SKILL.md*
- [x] The status rule and the denominator include HC and HE — *Done when: SKILL.md scoring section*
- [x] A worked example shows a tree with one of four controls decomposed scoring below COMPLIANT — *Done when: Example in SKILL.md*

## Outcome

- edps-compliance 1.2.0 defines EP-5 as a metric (disposition coverage = controls with any disposition ÷ controls; depth coverage = decomposed ÷ (decomposed + planned), `n/a` when 0), per model and per level, reported under `metrics.ep5` and not counted in the score.
- New Group D imports HC-1, HC-2, HE-1, HE-2 and HE-3 from hierarchy-validation's `check_decomposition_coverage.py --json` (Step 4b), passing `--relaxed` in relaxed mode. Each rule counts in `total_checks` (R-029).
- `COMPLIANT` now also needs HC-1, HE-1 and HE-3 to pass, in either mode (R-028). The pre-condition counts only the structural groups (HV, HX, HN), so HC/HE findings lower the score instead of blocking the report.
- Worked example: one of four controls decomposed scores 14/15 = 93.3 % `MOSTLY_COMPLIANT` in relaxed mode (100 % `COMPLIANT` before 1.2.0) and `NEEDS_ATTENTION` in strict mode; EP-5 shows 25 % disposition coverage beside 100 % depth coverage.
- The scoring change and its date are stated at the top of the skill; the report's `schema_version` is now 1.1.
- EP-5 on this branch: 57 controls, disposition coverage 19 % (11/57), depth coverage 100 % (nothing planned). By level: 0 — 73 % (11 controls), 1 — 9 % (32), 2 — 0 % (14, depth n/a). Only models 01 and 01/05 have 100 %; the other 12 models with controls have 0 %.
- No script: the deliverable is SKILL.md only. Suite 103/103, lint 43/43; the skill's links resolve.

## Deliverables

- `.github/skills/edps-compliance/SKILL.md`

## Dependencies

- T07 - Add the HC and HE Rules to hierarchy-validation

## Risks

- Score changes confuse readers of older reports — *Mitigation: State the rule change and date in the skill*
