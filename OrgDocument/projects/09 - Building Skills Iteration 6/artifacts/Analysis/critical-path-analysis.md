# Critical Path Analysis

**Project**: PRJ-09  
**Calendar**: uncommitted; dates assume a start on 2026-12-11, one person, Mon–Fri (holidays not deducted)

## Critical Path
**T01 → T02 → T03 → T06 → T07 → T08 → T09** — 14.58 working days with unlimited parallel work.

| Task | Title | Duration |
|---|---|---|
| T01 | Inventory Naming Dependencies | 1.83 |
| T02 | Specify the Index-Only Naming Convention | 1.0 |
| T03 | Update hierarchy-management for Index-Only Folders | 3.5 |
| T06 | Extend migration-tools to Convert Older Trees | 3.83 |
| T07 | Convert OrgDocument to the New Naming | 1.75 |
| T08 | End-to-End Validation | 1.67 |
| T09 | Write the Conversion Guide and Release Notes | 1.0 |
| | **Total** | **14.58** |

## Near-Critical Paths

| Path | Length | Gap to critical |
|---|---|---|
| T01 → T02 → T03 → T04 → T07 → T08 → T09 | 14.25 | 0.33 |
| T01 → T02 → T03 → T06 → T09 | 11.16 | 3.42 |
| T01 → T02 → T05 → T08 → T09 | 6.5 | 8.08 |

## Effect of One Person
With one person the tasks run one after another, so the finish is the total effort, 19.08 working days, and every task is critical. The order above still matters: following it keeps the critical-path tasks moving first.

## Compression Options (not applied)
1. **Add a second person** — 14.58 working days (4.5 saved). The second person takes T04 and T05 while the first builds the converter (T06).
2. **Start T06 before T03 is finished** — the converter's rename and link logic does not need T03; only its final output check does. Saves up to ~2 days; risk of rework if T03 changes the layout.
3. **Reduce scope** — move T05 or T09 after release; saves up to 2.0 days.

---
**Generated**: 2026-12-11T00:00:00Z
