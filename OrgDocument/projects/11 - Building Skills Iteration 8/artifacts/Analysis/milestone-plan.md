# Milestone Plan — PRJ-11

Calendar uncommitted: targets are working days from the start (one person). Finish at day 26.58, **day 29.48 with buffer**.

| Milestone | Name | Criterion | Tasks | Working day | Target date | Type |
|---|---|---|---|---|---|---|
| M1 | Metadata and scripts ready | Schema 1.4 validates, build_metadata.py reads dispositions and owners, and the backfill preview writes nothing until confirmed | T01, T02, T03 | 10.93 | Uncommitted | phase-end |
| M2 | Skills and checks ready | Skill instructions updated; HC/HE rules, compliance scoring, S10 gate, map and lint in place with tests passing | T04, T05, T06, T07, T08, T09, T10 | 17.82 | Uncommitted | phase-end |
| M3 | Acceptance before remediation | On the unchanged orgModel, HC-1 reports the 46 controls, HE-2 the unowned classes, and the status is not COMPLIANT (SC-009) | T11 | 18.95 | Uncommitted | quality-gate |
| M4 | Owner decisions recorded | Every control has an owner-chosen disposition and every business class an owner | T12 | 20.62 | Uncommitted | decision |
| M5 | orgModel remediated and rechecked | HC-1, HE-1 and HE-3 report nothing, EP-5 coverage is 100%, and the new compliance report is written (SC-010) | T13, T14 | 25.75 | Uncommitted | quality-gate |
| M6 | Owner sign-off | The owner reviews the change summary and signs off | T15 | 26.58 | Uncommitted | sign-off |

Project buffer: 2.9 days after M6.

The owner decides at M4 and signs off at M6; M3 is a good point for an early look at the new checks.
