# Critical Path Analysis

**Project**: PRJ-08  
**Calendar**: from 2026-12-10, one person, Mon–Fri (holidays not deducted)

## Critical Path
**T02 → T03 → T05 → T07 → T10 → T11 → T12 → T13 → T15** — 28.34 working days with unlimited parallel work.

| Task | Title | Duration |
|---|---|---|
| T02 | Extend hierarchy-metadata.json Schema (v1.3) | 1.0 |
| T03 | Add Build/Refresh Operation to hierarchy-management | 5.17 |
| T05 | Generate Metadata for Existing orgModel Processes | 2.48 |
| T07 | Build the Map Data Builder | 3.33 |
| T10 | Build the Relationship View | 4.95 |
| T11 | Build Focus and Exploration | 4.11 |
| T12 | Build Entity Properties and Cross-Boundary Highlighting | 2.25 |
| T13 | Polish the Game-like Feel and Ease of Use | 2.8 |
| T15 | End-to-End Validation | 2.25 |
| | **Total** | **28.34** |

## Near-Critical Paths

| Path | Length | Gap to critical |
|---|---|---|
| T02 → T03 → T05 → T07 → T09 → T11 → T12 → T13 → T15 | 25.64 | 2.7 |
| T02 → T03 → T05 → T07 → T10 → T11 → T12 → T15 | 25.54 | 2.8 |
| T02 → T03 → T05 → T07 → T09 → T11 → T12 → T15 | 22.84 | 5.5 |
| T01 → T06 → T07 → T10 → T11 → T12 → T13 → T15 | 22.48 | 5.86 |
| T02 → T06 → T07 → T10 → T11 → T12 → T13 → T15 | 22.36 | 5.98 |

## Effect of One Person
With one person the tasks run one after another, so the finish is the total effort, 43.38 working days, and every task is critical. The order above still matters: following it keeps the critical-path tasks moving first.

## Compression Options (not applied)
1. **Add a second person** — 28.34 working days (15.04 saved). The second person takes T01/T06/T08 (design) or T04 (skill updates) alongside the critical chain. Cost: coordination on shared decisions.
2. **Fast-track T10 with T09** — they are already independent; with two people both run at once.
3. **Start T08 design before T01 is fully closed** — saves up to ~1 day; risk of redoing the mockup if OQ-3/OQ-4 answers change.
4. **Reduce scope** through process-scopemin — defer T13 polish or T16 guide; saves up to 3.8 days.

---
**Generated**: 2026-12-10T00:00:00Z
