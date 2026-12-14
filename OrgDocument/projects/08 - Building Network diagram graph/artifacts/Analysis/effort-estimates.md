# Project Effort Estimates

**Project**: PRJ-08 - Building Network diagram graph  
**Generated**: 2026-12-10T00:00:00Z

## Executive Summary
- **Total Expected Effort**: 43.38 person-days (risk-adjusted PERT, 16 tasks)
- **Confidence Range (80%)**: 39.28 - 47.48 person-days
- **Confidence Range (95%)**: 37.11 - 49.65 person-days
- **Critical Path**: 28.34 person-days (T02 → T03 → T05 → T07 → T10 → T11 → T12 → T13 → T15)
- **Work off the critical path**: 15.04 person-days that can run in parallel
- **Estimation Approach**: PERT + complexity scoring + risk multipliers; no historical data (intervals widened 1.5x)

## Estimation Context
- **Team Experience**: Assumed intermediate (1.0x); one person with AI assistance, not measured
- **Technology Stack**: Familiar for the skill work (Python scripts, Markdown, JSON); interactive visualization is newer
- **Project Complexity**: Moderate
- **Requirements Certainty**: Moderate; OQ-2 to OQ-5 are still open (resolved in T01)

## Task Estimates Detail

| Task | Title | O | M | P | PERT | Risk × | Estimate | Points | Confidence |
|---|---|---|---|---|---|---|---|---|---|
| T01 | Resolve Remaining Open Questions | 0.75 | 1 | 2 | 1.12 | 1.0 | **1.12** | 2.25 | 68% |
| T02 | Extend hierarchy-metadata.json Schema (v1.3) | 0.5 | 1 | 1.5 | 1.0 | 1.0 | **1.0** | 2.25 | 84% |
| T03 | Add Build/Refresh Operation to hierarchy-management | 3 | 4 | 8 | 4.5 | 1.15 | **5.17** | 3.5 | 71% |
| T04 | Update Related Skills for Schema 1.3 | 2 | 3 | 6 | 3.33 | 1.0 | **3.33** | 3.0 | 76% |
| T05 | Generate Metadata for Existing orgModel Processes | 1.5 | 2 | 4 | 2.25 | 1.1 | **2.48** | 2.75 | 71% |
| T06 | Design the Map Data Format | 1 | 1.5 | 3 | 1.67 | 1.0 | **1.67** | 2.5 | 76% |
| T07 | Build the Map Data Builder | 2 | 3 | 6 | 3.33 | 1.0 | **3.33** | 2.75 | 76% |
| T08 | Design the Map Interaction and Look | 2 | 3 | 6 | 3.33 | 1.2 | **4.0** | 2.75 | 63% |
| T09 | Build Page Shell and Hierarchy View | 1.5 | 2 | 4 | 2.25 | 1.0 | **2.25** | 2.25 | 84% |
| T10 | Build the Relationship View | 3 | 4 | 8 | 4.5 | 1.1 | **4.95** | 3.0 | 71% |
| T11 | Build Focus and Exploration | 2.5 | 3.5 | 7 | 3.92 | 1.05 | **4.11** | 3.0 | 71% |
| T12 | Build Entity Properties and Cross-Boundary Highlighting | 1.5 | 2 | 4 | 2.25 | 1.0 | **2.25** | 2.25 | 84% |
| T13 | Polish the Game-like Feel and Ease of Use | 1.5 | 2 | 4.5 | 2.33 | 1.2 | **2.8** | 2.5 | 63% |
| T14 | Make Map Updates Routine | 1 | 1.5 | 3 | 1.67 | 1.0 | **1.67** | 2.25 | 84% |
| T15 | End-to-End Validation | 1.5 | 2 | 4 | 2.25 | 1.0 | **2.25** | 2.25 | 84% |
| T16 | Write User and Maintainer Guide | 0.5 | 1 | 1.5 | 1.0 | 1.0 | **1.0** | 1.0 | 92% |

All figures are person-days. Estimate = PERT expected × risk multiplier.

### Rationale
- **T01**: Decision work with the project owner: four open questions plus the delivery form. Most time goes to agreeing simple checks for the quality goals.
- **T02**: A documentation change to one schema reference plus a compatibility fixture; the fields are already identified in the gap analysis.
- **T03**: The largest skill change: a new script that reads every collaboration.md and sub-folder, writes schema 1.3, and is idempotent, with fixtures and tests.
- **T04**: Four to five skills touched, mostly small edits, but each needs its tests and the integration-testing run.
- **T05**: Running the operation is quick; reviewing the entity-to-class mismatches across three processes and deciding each one takes most of the time.
- **T06**: One specification with a field table and an example; depends on T01's answer on related models.
- **T07**: A builder that joins metadata with parsed class diagrams, plus validation and tests across all domain-model.md files.
- **T08**: Layout and behaviour design plus a clickable mockup and one walkthrough with feedback.
- **T09**: Page shell, data loading and a level-grouped tree with selection.
- **T10**: The hardest rendering task: nested shapes, entities inside boxes and lines across them, tested on the largest diagram.
- **T11**: Animated focus with context kept visible and selection shared between views.
- **T12**: Properties panel and line hit-testing with boundary highlighting; builds on T11's selection model.
- **T13**: Transitions and visual feedback limited to the effects listed in T08, checked against T01's agreed checks.
- **T14**: Chaining refresh, builder and page update into one documented step, demonstrated end to end.
- **T15**: Checking eight success criteria and tracing 21 requirements with evidence.
- **T16**: Short user and maintainer guide; most content comes from T08 and T14.

### By Category

| Category | Tasks | Person-days |
|---|---|---|
| research | 1 | 1.12 |
| design | 4 | 9.47 |
| development | 6 | 22.06 |
| integration | 2 | 5.81 |
| deployment | 1 | 1.67 |
| testing | 1 | 2.25 |
| documentation | 1 | 1.0 |

## Risk Factors & Mitigation

| Task | Risk | Impact | Probability | Multiplier |
|---|---|---|---|---|
| T03 | Parsing Mermaid box blocks and participants from Markdown is fragile | medium | medium | 1.15 |
| T05 | Existing diagrams and domain models disagree on entity names | medium | medium | 1.1 |
| T08 | Game-like feel is subjective and may need more than one mockup round | medium | medium | 1.2 |
| T10 | Laying out nested boundaries, bubbles and crossing lines readably | medium | medium | 1.1 |
| T11 | Meaning of related models (OQ-3) changes the shrink behaviour | medium | low | 1.05 |
| T13 | Polish expands beyond the agreed effects | medium | medium | 1.2 |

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
**Generated**: 2026-12-10T00:00:00Z
