# 06 - Process, Change and Model Integration Boundary — Rules

The business rules and constraints that govern this model and every model below it. Sources are for tracing only: each statement is meant to be enough on its own.

**Generated**: 2026-12-30T00:00:00Z

## BR-040 Only Org Model Update writes the orgModel *(business rule, must)*
Only the Org Model Update step writes to the orgModel; the other steps produce plans.

**Applies to**: Org Model Update (participant) · Org Model (entity)  
**Source**: `.github/skills/edps-orgmodel-update/SKILL.md`, Intent: "This is the only skill that writes organizational model documents from project analysis."

## BR-041 No plan applied before acceptance *(business rule, must)*
No plan is applied to the orgModel before it is accepted: by the process owner, or in solo mode by the developer, stated explicitly.

**Applies to**: Org Model Update (participant) · Org Model Update Plan, Integration Plan, Process Merge Plan (entities)  
**Source**: `.github/skills/edps-orgmodel-update/SKILL.md`, Intent: "apply a plan only once it is accepted (in `traditional` collaboration mode by the process owner; in `solo` mode by the developer, stated explicitly)"

## BR-042 Impact analysis previews first *(business rule, must)*
Impact analysis first runs without changing anything; repairs are made only after the user confirms them.

**Applies to**: Impact Analysis (participant) · Impact Report (entity)  
**Sources**:
- `.github/skills/edps-change-impact-analysis/SKILL.md`, Step 5, What-If vs Apply Mode: "Generate reports (Step 6) without modifying any files."
- `.github/skills/edps-change-impact-analysis/SKILL.md`, Step 5, Apply Mode: "Apply the following safe navigational fixes **only** after user confirmation."

## BR-043 Critical risk reported as high with a flag *(entity constraint, must)*
A CRITICAL risk is reported as HIGH with the critical flag set.

**Applies to**: Impact Report (entity)  
**Source**: `.github/skills/edps-change-impact-analysis/SKILL.md`, Risk levels table: "capped at High with `critical_flag: true` to preserve visibility"

## BR-044 Change records keep their IDs *(entity constraint, must)*
A change record keeps its ID, and a rejected change stays recorded.

**Applies to**: Change Record (entity) · ChangeRecord: Proposed --> Rejected (transition)  
**Sources**:
- `.github/skills/edps-change-management/SKILL.md`, Change ID Management: "Verify ID uniqueness before document creation"
- Unknown: For the rejected change: searched edps-change-management/SKILL.md and PRJ-10's target structure; first written in 01/06's domain model by PRJ-10 (owner decision 9).

## Changelog

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-30 | Migrated from the domain model's Business Rules section (BR-040 to BR-043 restated to match their sources; half of BR-044 has no source): add BR-040, add BR-041, add BR-042, add BR-043, add BR-044 |
