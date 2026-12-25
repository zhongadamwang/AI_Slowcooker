# Effort Estimates — PRJ-11 Building Skills Iteration 8

**Source**: [task-breakdown.json](task-breakdown.json) (15 tasks)  
**Generated**: 2026-12-14T20:00:00Z  
**Methods**: PERT three-point, complexity points (1–5 on four factors). No historical analogy (see [estimation-confidence.md](estimation-confidence.md)).

## Summary

| Measure | Value |
|---|---|
| Expected effort | **26.58 person-days** |
| Optimistic / most likely / pessimistic | 16.25 / 24.0 / 47.0 |
| Standard deviation (project) | 1.51 |
| 80% interval (widened ×1.5) | 23.68 – 29.48 |
| 95% interval (widened ×1.5) | 22.15 – 31.01 |
| Critical path effort | 17.56 (T01 → T02 → T07 → T09 → T11 → T12 → T13 → T14 → T15) |

## Task Estimates

| Task | Title | O | M | P | Expected | SD | Points | Confidence |
|---|---|---|---|---|---|---|---|---|
| T01 | Extend the Metadata Schema to 1.4 | 0.75 | 1 | 2 | 1.13 | 0.21 | 2.0 | 80% |
| T02 | Read Dispositions and Owners in build_metadata.py | 1.5 | 2.5 | 4.5 | 2.67 | 0.5 | 2.75 | 70% |
| T03 | Add the Backfill Preview | 1.25 | 2 | 3.5 | 2.13 | 0.38 | 2.5 | 70% |
| T04 | Update hierarchy-management's Instructions | 0.75 | 1 | 2 | 1.13 | 0.21 | 1.75 | 80% |
| T05 | Update documentation-automation for Ownership and Carry-Down | 1 | 1.5 | 3 | 1.67 | 0.33 | 2.25 | 70% |
| T06 | Update orgmodel-update and diagram-generatecollaboration | 0.5 | 0.75 | 1.5 | 0.83 | 0.17 | 1.5 | 80% |
| T07 | Add the HC and HE Rules to hierarchy-validation | 2 | 3 | 6 | 3.33 | 0.67 | 3.0 | 65% |
| T08 | Update edps-compliance Scoring | 0.75 | 1 | 2 | 1.13 | 0.21 | 2.0 | 75% |
| T09 | Gate S10 on HC-1, Navigator Suggestion and Lint | 1 | 1.5 | 3 | 1.67 | 0.33 | 2.5 | 70% |
| T10 | Show Dispositions and Owners in the Org Model Map | 1.25 | 2 | 3.5 | 2.13 | 0.38 | 2.5 | 70% |
| T11 | Acceptance Run Before Remediation | 0.75 | 1 | 2 | 1.13 | 0.21 | 1.5 | 80% |
| T12 | Owner Decisions on Dispositions and Ownership | 1 | 1.5 | 3 | 1.67 | 0.33 | 2.25 | 60% |
| T13 | Apply the Remediation to the orgModel | 2.5 | 3.5 | 7.5 | 4.0 | 0.83 | 3.0 | 55% |
| T14 | Recheck the orgModel and Replace the Compliance Report | 0.75 | 1 | 2 | 1.13 | 0.21 | 1.5 | 80% |
| T15 | Owner Review and Close | 0.5 | 0.75 | 1.5 | 0.83 | 0.17 | 1.25 | 80% |

## Rationale

- **T01**: Three new fields and their rules in metadata_schema.py (about 60 lines today), tests, and the schema reference. Small and well bounded. Main risk: validator change ripples into build_metadata tests.
- **T02**: build_metadata.py is about 560 lines; adds parsing of two new sources, refresh preservation, a --check comparison and index counts, each with tests. Main risk: parsing comments and the owner column misses real-world variants.
- **T03**: A new --op with a preview, a confirm step and a writer for diagram comments and metadata, with tests on fixtures. Main risk: applying a confirmed preview edits diagrams in the wrong place.
- **T04**: Text changes to SKILL.md and three references; the rules are already decided in the source. Main risk: instructions grow hard to follow.
- **T05**: Rewrite of Step 6, the domain-model template and the checklist; depends on the shared-class question. Main risk: the ownership rule for shared classes is unsettled.
- **T06**: Define one section of orgmodel-update and one rule and advisory in diagram-generatecollaboration. Main risk: could items are ruled out late.
- **T07**: A new script applying five rules with strict and relaxed modes, pending allocation, fixtures (a) to (c), tests and the SKILL.md rules. The largest development task. Main risk: parser disagreements with build_metadata.py cause false findings.
- **T08**: edps-compliance is instructions only; EP-5, the status rule and a worked example. Main risk: the scoring change is hard to explain against older reports.
- **T09**: A new gate check in hierarchy-management/gate.json, likely a new check type in run_gate.py with a test, the navigator text and the lint. Main risk: run_gate.py has no check type that runs a script.
- **T10**: Map data and format changes, scene drawing, tests and a browser check. Main risk: layout of placeholder and owned entities clutters the map.
- **T11**: Run the checks, compare with the baseline and write the report. Main risk: counts differ from the baseline and need explaining.
- **T12**: Prepare the preview and a decision list, then the owner's review. Effort depends on the owner's availability. Main risk: owner decisions on 46 controls and the shared classes take several rounds.
- **T13**: Write dispositions, Sub-Processes rows, Owner columns and carry-down across 13 models; each agreed decomposition adds a full child model. Widest range in the project. Main risk: the owner chooses to decompose several controls now.
- **T14**: Rerun validation, compliance, the map, lint and suite, and write the reports. Main risk: late findings send work back to t13.
- **T15**: Change summary and walkthrough. Main risk: sign-off waits on the owner.

## By Category

| Category | Tasks | Effort |
|---|---|---|
| development | 6 | 12.52 |
| documentation | 4 | 4.46 |
| integration | 2 | 5.67 |
| testing | 2 | 2.26 |
| research | 1 | 1.67 |

## Assumptions

- One person does the work, with the owner available for decisions at T12 and sign-off at T15 (staffing not yet confirmed).
- T13 assumes the owner decomposes few or none of the 46 controls in this project; each decomposed control adds roughly a child model's work (PRJ-10's child models took 1–3 person-days each by estimate).
- The could items (stereotype advisory, navigator suggestion) are inside T06 and T09; dropping them saves well under half a day.
- Estimates are in person-days on the same basis as PRJ-09 and PRJ-10.
