# Hierarchy Validation Report — Whole orgModel Tree

> **Superseded.** PRJ-11 replaced this as the latest report on 2026-12-15: see [PRJ-11 hierarchy-validation-report.md](../../../11%20-%20Building%20Skills%20Iteration%208/artifacts/Testing/hierarchy-validation-report.md). This report is kept as the PRJ-10 record.

**Date**: 2026-12-13  
**Scope**: `OrgDocument/orgModel` — models 01, 02 and 03; 14 process folders, 13 collaboration diagrams (model 02 is a pointer with no diagram)  
**Skill**: `hierarchy-validation`  
**Result**: ✅ PASS — 0 errors, 0 warnings

| Rule | Name | Result | Findings |
|---|---|---|---|
| HV-1 | Decomposed-Participant Is Control | ✅ | 0 |
| HV-2 | Parent Actor Appearance | ✅ | 0 (11 fixed, DD-008) |
| HV-3 | Actor Label Consistency | ✅ | 0 |
| HV-4 | Entry-Point Type Integrity | ✅ | 0 |
| HV-5 | No Internal Leakage | ✅ | 0 |
| HX-1 | Parent Link Resolves | ✅ | 0 |
| HX-2 | Child Links Resolve | ✅ | 0 |
| HX-3 | Breadcrumb Path Integrity | ✅ | 0 |
| HX-4 | Decomposition Comment Matches Folder | ✅ | 0 |
| HX-5 | Hierarchy Index Currency | ✅ | 0 |
| HX-6 | Box Boundary Consistency | ✅ | 0 (`check_box_boundaries.py` on 01, 02 and 03) |
| HN-1 | Folder Name Convention | ✅ | 0 |
| HN-2 | Required Files Present | ✅ | 0 |
| HN-3 | Ordinal Uniqueness | ✅ | 0 |
| HN-4 | Level Number Consistency | ✅ | 0 |
| HN-5 | Path Length | ✅ | 0 (`check_path_length.py OrgDocument/orgModel`) |

## Fixed During T09

- **HV-2 (11 errors before the fix).** No child diagram of model 01 showed its parent skill group as an actor outside the box; the Developer sent into each box directly. Each child now declares the parent participant as an actor (same id and label as in the parent, so HV-3 holds); the Developer asks it and it sends into the AI Assistant ([DD-008](../Analysis/design-decisions.md)). Participants lists, Stereotypes lines and vocabularies were updated with it.

## How It Was Checked

HX-6 and HN-5 ran with their scripts. The other rules were applied to every folder by a script that parses each `participant Id@{...}` line, `box` block, message and `%% Decomposition:` comment, following the rule table in `hierarchy-validation`'s SKILL.md. It first reported one HV-5 hit, which was the word "Ingest" in a message's wording, not a participant; the check was corrected to compare participant ids and message ends.
