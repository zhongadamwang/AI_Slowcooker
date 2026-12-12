# Estimation Confidence

**Project**: PRJ-09  
**Generated**: 2026-12-11T00:00:00Z

## Overall
- Expected total: **19.08 person-days**; 80% range 16.54–21.62; 95% range 15.19–22.97.
- Overall confidence: **medium-low**. The estimates are made without team velocity or recorded actual effort, so the intervals were widened by 1.5×.

## Assumptions
1. One person working, with AI assistance; days are focused person-days, not calendar days.
2. Team experience is assumed intermediate (multiplier 1.0); no velocity data exists.
3. The T01 inventory finds no surprise beyond the skills listed in the first survey; DD-001 to DD-006 are not reopened.
4. OrgDocument has little model content to convert: three process folders and one sample sub-model.
5. PRJ-08's org-model-map changes only where it derives ids or labels from folder names.

## Confidence by Task

Confidence = 100 − 8 × uncertainty factor − 5 × number of identified risks (floor 40%). This adapts the skill's formula, whose product form exceeds 100 on these scales.

| Task | Confidence | Main uncertainty |
|---|---|---|
| T01 | 63% | Folder names are used in more places than the first survey found |
| T02 | 84% | Task is well defined |
| T03 | 71% | Recognising folders by two digits clashes with other two-digit folders |
| T04 | 71% | org-model-map ids change and PRJ-08 pages need rework |
| T05 | 92% | Task is well defined |
| T06 | 71% | Links in unusual forms are not rewritten correctly |
| T07 | 79% | Name clashes and fixtures need case-by-case decisions |
| T08 | 84% | Task is well defined |
| T09 | 92% | Task is well defined |

## Lowest-Confidence Tasks

- **T01 Inventory Naming Dependencies** (63%): re-estimate after T01.

## Calibration Notes
- **Historical data**: earlier projects have estimates but no recorded actual effort, so they cannot be used as analogies.
- **PRJ-08**: 16 tasks estimated at 43.38 person-days; tasks T01 to T12 were completed in about three calendar days of AI-assisted work. Effort actuals were not recorded, so this is a signal, not a calibration.
- **Recommendation**: record actual effort in each task file as tasks finish (project-planning-tracking), then recalibrate before Phase 3.

## Re-estimation Triggers
- After T01 if the inventory finds more dependent skills or folder-derived ids than the first survey (affects T04, T06, T07).
- After T06 if link rewriting needs more cases than expected (affects T07).
