# Hierarchy Validation Report — Whole orgModel Tree

**Date**: 2026-12-15  
**Scope**: `OrgDocument/orgModel`, models 01, 02 and 03: 14 process folders, 13 collaboration diagrams (model 02 is a pointer with no diagram)  
**Commit**: `4ff5b96`, after the T13 remediation  
**Skill**: `hierarchy-validation`, with the decomposition coverage and entity allocation rules added in PRJ-11 (HC-1, HC-2, HE-1 to HE-3)  
**Result**: ✅ PASS: 0 errors, 0 warnings  
**Replaces**: [PRJ-10 hierarchy-validation-report.md](../../../10%20-%20Building%20Skills%20Iteration%207/artifacts/Testing/hierarchy-validation-report.md) as the latest

| Rule | Name | Result | Findings |
|---|---|---|---|
| HV-1 | Decomposed-Participant Is Control | ✅ | 0 |
| HV-2 | Parent Actor Appearance | ✅ | 0 |
| HV-3 | Actor Label Consistency | ✅ | 0 |
| HV-4 | Entry-Point Type Integrity | ✅ | 0 |
| HV-5 | No Internal Leakage | ✅ | 0 |
| HX-1 | Parent Link Resolves | ✅ | 0 |
| HX-2 | Child Links Resolve | ✅ | 0 (the rebuilt Sub-Processes tables) |
| HX-3 | Breadcrumb Path Integrity | ✅ | 0 |
| HX-4 | Decomposition Comment Matches Folder | ✅ | 0 |
| HX-5 | Hierarchy Index Currency | ✅ | 0 |
| HX-6 | Box Boundary Consistency | ✅ | 0 (`check_box_boundaries.py` on 01, 02 and 03) |
| HN-1 | Folder Name Convention | ✅ | 0 |
| HN-2 | Required Files Present | ✅ | 0 |
| HN-3 | Ordinal Uniqueness | ✅ | 0 |
| HN-4 | Level Number Consistency | ✅ | 0 |
| HN-5 | Path Length | ✅ | 0 (`check_path_length.py OrgDocument/orgModel`; longest path 161 characters) |
| HC-1 | Control Disposition Coverage (strict) | ✅ | 0 (46 before T13) |
| HC-2 | Disposition Rationale | ✅ | 0 |
| HE-1 | Entity Participant Resolves | ✅ | 0 (73 entity participants) |
| HE-2 | Entity Ownership | ✅ | 0 (87 before T13); model 02 skipped with an INFO note, as it has no participants |
| HE-3 | Entity Carry-Down | ✅ | 0 (two recorded exclusions: UIPrototype in 01/05/03, OrgModel in 01/05/01) |

## How It Was Checked

- HC-1, HC-2 and HE-1 to HE-3: `check_decomposition_coverage.py OrgDocument/orgModel/01 OrgDocument/orgModel/02 OrgDocument/orgModel/03` (strict).
- HX-6 and HN-5: their scripts.
- The HV, HX-1 to HX-5 and HN-1 to HN-4 rules: the same rule script as PRJ-10's report, applied to every folder.
- `build_metadata.py --check` reports UNCHANGED for 01, 02 and 03.

The before-remediation results are in [acceptance-before-remediation.md](acceptance-before-remediation.md).
