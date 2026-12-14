# Project Effort Estimates

**Project**: PRJ-09 - Building Skills Iteration 6  
**Generated**: 2026-12-11T00:00:00Z

## Executive Summary
- **Total Expected Effort**: 19.08 person-days (risk-adjusted PERT, 9 tasks)
- **Confidence Range (80%)**: 16.54 - 21.62 person-days
- **Confidence Range (95%)**: 15.19 - 22.97 person-days
- **Critical Path**: 14.58 person-days (T01 → T02 → T03 → T06 → T07 → T08 → T09)
- **Work off the critical path**: 4.5 person-days that can run in parallel
- **Estimation Approach**: PERT + complexity scoring + risk multipliers; no historical data (intervals widened 1.5x)

## Estimation Context
- **Team Experience**: Assumed intermediate (1.0x); one person with AI assistance, not measured
- **Technology Stack**: Familiar: Python scripts, Markdown and JSON in the existing skills
- **Project Complexity**: Moderate
- **Requirements Certainty**: High; decisions DD-001 to DD-006 are made; one assumption (R-004) is verified in T01

## Task Estimates Detail

| Task | Title | O | M | P | PERT | Risk × | Estimate | Points | Confidence |
|---|---|---|---|---|---|---|---|---|---|
| T01 | Inventory Naming Dependencies | 1 | 1.5 | 3 | 1.67 | 1.1 | **1.83** | 2.5 | 63% |
| T02 | Specify the Index-Only Naming Convention | 0.5 | 1 | 1.5 | 1.0 | 1.0 | **1.0** | 2.0 | 84% |
| T03 | Update hierarchy-management for Index-Only Folders | 2 | 3 | 6 | 3.33 | 1.05 | **3.5** | 2.75 | 71% |
| T04 | Update Other Skills for the New Naming | 2 | 3 | 6 | 3.33 | 1.05 | **3.5** | 2.75 | 71% |
| T05 | Add the Path-Length Check | 0.5 | 1 | 1.5 | 1.0 | 1.0 | **1.0** | 1.5 | 92% |
| T06 | Extend migration-tools to Convert Older Trees | 2 | 3 | 6 | 3.33 | 1.15 | **3.83** | 3.0 | 71% |
| T07 | Convert OrgDocument to the New Naming | 1 | 1.5 | 3 | 1.67 | 1.05 | **1.75** | 2.25 | 79% |
| T08 | End-to-End Validation | 1 | 1.5 | 3 | 1.67 | 1.0 | **1.67** | 2.25 | 84% |
| T09 | Write the Conversion Guide and Release Notes | 0.5 | 1 | 1.5 | 1.0 | 1.0 | **1.0** | 1.0 | 92% |

All figures are person-days. Estimate = PERT expected × risk multiplier.

### Rationale
- **T01**: Systematic search of OrgDocument and 40-plus skills by several patterns, plus checking which metadata holds each piece of folder-name information.
- **T02**: One convention document; most choices are already made in DD-001 to DD-006, so this fixes details and closes the T01 gaps.
- **T03**: Core skill change: folder creation, build_metadata.py recognition, main.md heading and the generated index, with fixtures and tests.
- **T04**: About ten skills, mostly documentation and examples, a few scripts and fixtures; each needs its tests and the suite run.
- **T05**: One rule in hierarchy-validation plus two fixtures; the target is already fixed by DD-005.
- **T06**: The converter: rename plan, metadata folder fields, link rewriting, main.md headings and the index, with preview, apply, idempotency and no-loss tests.
- **T07**: Running the converter on the repository and reviewing its report; little model content exists yet (three processes, one sample sub-model).
- **T08**: Before-and-after comparison of tests, gates and PRJ-08 map pages against SC-001 to SC-007.
- **T09**: Short guide and release notes; content comes from T02, T06 and the T04 checklist.

### By Category

| Category | Tasks | Person-days |
|---|---|---|
| research | 1 | 1.83 |
| design | 1 | 1.0 |
| development | 4 | 11.83 |
| integration | 1 | 1.75 |
| testing | 1 | 1.67 |
| documentation | 1 | 1.0 |

## Risk Factors & Mitigation

| Task | Risk | Impact | Probability | Multiplier |
|---|---|---|---|---|
| T01 | Folder names are used in more places than the first survey found | medium | medium | 1.1 |
| T03 | Recognising folders by two digits clashes with other two-digit folders | low | medium | 1.05 |
| T04 | org-model-map ids change and PRJ-08 pages need rework | medium | low | 1.05 |
| T06 | Links in unusual forms are not rewritten correctly | medium | medium | 1.15 |
| T07 | Name clashes and fixtures need case-by-case decisions | low | medium | 1.05 |

Mitigations are listed per task in [task-breakdown.md](task-breakdown.md).

## Estimation Methodology
1. Three-point PERT per task: E = (O + 4M + P) / 6, variance = ((P − O) / 6)²; every task's P is 1.5–3× its O.
2. Complexity scored 1–5 on technical, business, integration and uncertainty; points = average. Used as a consistency check, not converted to days, since no team velocity exists.
3. Risk multipliers (1.05–1.2) applied to tasks with a specific identified risk.
4. Totals: sum of risk-adjusted estimates; standard deviation = √(sum of variances); intervals widened 1.5× because no historical data was used.
5. Critical path recomputed on risk-adjusted days.

## Confidence Analysis
See [estimation-confidence.md](estimation-confidence.md) for assumptions, confidence per task, and calibration notes.

---
**Generated**: 2026-12-11T00:00:00Z
