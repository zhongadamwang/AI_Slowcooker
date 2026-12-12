# Estimation Confidence

**Project**: PRJ-08  
**Generated**: 2026-12-10T00:00:00Z

## Overall
- Expected total: **43.38 person-days**; 80% range 39.28–47.48; 95% range 37.11–49.65.
- Overall confidence: **medium-low**. The estimates are made without team velocity or recorded actual effort, so the intervals were widened by 1.5×.

## Assumptions
1. One person working, with AI assistance; days are focused person-days, not calendar days.
2. Team experience is assumed intermediate (multiplier 1.0); no velocity data exists.
3. T01 resolves OQ-2 to OQ-5 without reopening the decisions DD-001 to DD-005.
4. The skill changes (T02–T05) stay within hierarchy-management and the listed related skills; no orchestrator catalogue redesign.
5. The page is a single web page using an off-the-shelf diagram or graph library; no backend service.
6. orgModel content stays roughly its current size (three processes).

## Confidence by Task

Confidence = 100 − 8 × uncertainty factor − 5 × number of identified risks (floor 40%). This adapts the skill's formula, whose product form exceeds 100 on these scales.

| Task | Confidence | Main uncertainty |
|---|---|---|
| T01 | 68% | Task is well defined |
| T02 | 84% | Task is well defined |
| T03 | 71% | Parsing Mermaid box blocks and participants from Markdown is fragile |
| T04 | 76% | Task is well defined |
| T05 | 71% | Existing diagrams and domain models disagree on entity names |
| T06 | 76% | Task is well defined |
| T07 | 76% | Task is well defined |
| T08 | 63% | Game-like feel is subjective and may need more than one mockup round |
| T09 | 84% | Task is well defined |
| T10 | 71% | Laying out nested boundaries, bubbles and crossing lines readably |
| T11 | 71% | Meaning of related models (OQ-3) changes the shrink behaviour |
| T12 | 84% | Task is well defined |
| T13 | 63% | Polish expands beyond the agreed effects |
| T14 | 84% | Task is well defined |
| T15 | 84% | Task is well defined |
| T16 | 92% | Task is well defined |

## Lowest-Confidence Tasks

- **T01 Resolve Remaining Open Questions** (68%): re-estimate after T01.
- **T08 Design the Map Interaction and Look** (63%): re-estimate after T01.
- **T13 Polish the Game-like Feel and Ease of Use** (63%): re-estimate after T01.

## Calibration Notes
- **Historical data**: PRJ-01 and PRJ-07 have effort estimates (12.8 and 19.17 expected days), but no actual effort was recorded, so they cannot be used as analogies. PRJ-06 (11 tasks) and PRJ-07 (7 tasks) were marked complete within one to two calendar days of starting, which suggests AI-assisted work runs far faster than these person-day estimates; without effort actuals that cannot be quantified.
- **Recommendation**: record actual effort in each task file as tasks finish (project-planning-tracking), then recalibrate before Phase 3.

## Re-estimation Triggers
- After T01 answers OQ-3 (affects T06, T11) and OQ-5 (affects T08, T13).
- After T03 if Mermaid parsing proves harder than expected (affects T04, T05, T07).
- If the orgModel grows substantially before T05.
