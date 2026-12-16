# EDPS Compliance Report — Whole orgModel Tree

**Date**: 2026-12-15  
**Scope**: `OrgDocument/orgModel`, after the hierarchy validation passed ([hierarchy-validation-report.md](hierarchy-validation-report.md), the skill's pre-condition)  
**Commit**: `4ff5b96`, after the T13 remediation  
**Skill**: `edps-compliance` 1.2.0 scoring (Group D and EP-5 added in PRJ-11 T08), strict mode  
**Replaces**: [PRJ-10 compliance-report.md](../../../10%20-%20Building%20Skills%20Iteration%207/artifacts/Testing/compliance-report.md) as the latest  
**Result**: ✅ **COMPLIANT**, 15 of 15 with one accepted exception: VR-1 on the GitHub external-system box, carried forward from PRJ-10 ([SKILL-CHG-002](../../../10%20-%20Building%20Skills%20Iteration%207/artifacts/Changes/2026-12-13-SKILL-CHG-002-vr1-external-system-box.md); owner decision for PRJ-11, 2026-12-15, DD-010). Without the exception: 14 of 15 (93.3 %), NEEDS_ATTENTION. Every PRJ-11 rule passes, and EP-5 disposition coverage is 100 %.

| Group | Rule | Name | Result | Findings |
|---|---|---|---|---|
| A | VR-1 | Single External Interface | ⚠️ accepted | 1: the GitHub external-system box in 01/01, accepted exception (see below) |
| A | VR-2 | Boundary-First Reception | ✅ | 0 |
| A | VR-3 | Control-Only Decomposition | ✅ | 0 |
| A | VR-4 | Cohesive Responsibility | ✅ | 0 (each box still holds one skill group's skills and artifacts) |
| B | HR-2 | Decomposed Participant Exists | ✅ | 0 |
| B | HR-6 | Metadata Currency | ✅ | 0 (`build_metadata.py --check` UNCHANGED for 01, 02, 03) |
| C | EP-1 | Traceability Presence | ✅ | 0 |
| C | EP-2 | Abstraction Level Separation | ✅ | 0 |
| C | EP-3 | Evolution Metadata | ✅ | 0 |
| C | EP-4 | Incremental Refinement Traceability | ✅ | 0 |
| D | HC-1 | Control Disposition Coverage | ✅ | 0 (46 in the [before-remediation run](acceptance-before-remediation.md)) |
| D | HC-2 | Disposition Rationale | ✅ | 0 |
| D | HE-1 | Entity Participant Resolves | ✅ | 0 |
| D | HE-2 | Entity Ownership | ✅ | 0 (87 before) |
| D | HE-3 | Entity Carry-Down | ✅ | 0 |

## Score and Status

| Count | Value |
|---|---|
| Total checks | 15 (A 4, B 2, C 4, D 5) |
| Passed | 14 |
| Errors | 1 (VR-1) |
| Warnings | 0 |
| Score | 93.3 % |
| Status with the accepted VR-1 exception (reported) | **COMPLIANT** (15 of 15; HC-1, HE-1 and HE-3 pass) |
| Status without the exception | NEEDS_ATTENTION (errors > 0 and ≤ 3) |

Before the remediation the same tree was NON_COMPLIANT (46 HC-1 errors).

## EP-5 Decomposition Coverage

| Model | Level | Controls | Decomposed | Leaf-by-decision | Planned or out-of-scope | Disposition coverage | Depth coverage |
|---|---|---|---|---|---|---|---|
| 01 | 0 | 8 | 8 | 0 | 0 | 100 % | 100 % (8/8) |
| 01/01 | 1 | 5 | 0 | 5 | 0 | 100 % | n/a |
| 01/02 | 1 | 6 | 0 | 6 | 0 | 100 % | n/a |
| 01/03 | 1 | 3 | 0 | 3 | 0 | 100 % | n/a |
| 01/04 | 1 | 3 | 0 | 3 | 0 | 100 % | n/a |
| 01/05 | 1 | 3 | 3 | 0 | 0 | 100 % | 100 % (3/3) |
| 01/05/01 | 2 | 5 | 0 | 5 | 0 | 100 % | n/a |
| 01/05/02 | 2 | 3 | 0 | 3 | 0 | 100 % | n/a |
| 01/05/03 | 2 | 6 | 0 | 6 | 0 | 100 % | n/a |
| 01/06 | 1 | 6 | 0 | 6 | 0 | 100 % | n/a |
| 01/07 | 1 | 3 | 0 | 3 | 0 | 100 % | n/a |
| 01/08 | 1 | 3 | 0 | 3 | 0 | 100 % | n/a |
| 03 | 0 | 3 | 0 | 3 | 0 | 100 % | n/a |

| Level | Controls | Decomposed | Leaf-by-decision | Disposition coverage | Depth coverage |
|---|---|---|---|---|---|
| 0 | 11 | 8 | 3 | 100 % | 100 % (8/8) |
| 1 | 32 | 3 | 29 | 100 % | 100 % (3/3) |
| 2 | 14 | 0 | 14 | 100 % | n/a |
| **All** | **57** | **11** | **46** | **100 % (57/57)** | **100 % (11/11)** |

Before the remediation, disposition coverage was 19 % (11/57). Nothing is planned, so depth coverage counts only the 11 decompositions; the 46 controls are leaves by the owner's decision (DD-006).

## The VR-1 Finding

Unchanged from PRJ-10. In [01/01](../../../../orgModel/01/01/collaboration.md) the `GitHub` box stands for an external system. It is entered only from the Project Initialization and Tracking box, through its boundary participant `GitHubAPI`; no actor outside every box sends into it, so a strict reading of VR-1 (exactly one external actor) fails, while VR-2 passes. The owner accepted it as an exception for PRJ-10 (SKILL-CHG-002, option A), and VR-1's handling of external-system boxes was left for a later skill iteration. PRJ-11 did not change VR-1 or this box, and on 2026-12-15 the owner carried the exception forward to PRJ-11 (DD-010).

## How It Was Checked

- Group A, B and C: the same rule script as PRJ-10's report (VR-1 to VR-3, HR-2, EP-1, EP-3, EP-4), `build_metadata.py --check` for HR-6. VR-4 and EP-2 were reviewed as in PRJ-10: T13 changed only disposition comments, Sub-Processes tables, Owner columns and exclusion tables, which do not change a box's responsibility or a model's level of abstraction.
- Group D: `check_decomposition_coverage.py --json` on 01, 02 and 03 (Step 4b).
- EP-5: every `control` node of the three `hierarchy-metadata.json` files, by its `source_diagram` and `level`.
