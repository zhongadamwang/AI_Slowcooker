# Task Tracking - Building Process Navigator

**Project**: 12 - Building Process Navigator
**Last Updated**: 2026-12-24
**Total Tasks**: 26
**Completed**: 26
**In Progress**: 0
**Not Started**: 0
**Blocked**: 0

## Task List

| Task | Title | Phase | Priority | Status | Depends On |
|---|---|---|---|---|---|
| [T01](T01-documentation-automation-step-6.md) | edps-documentation-automation writes self-contained domain models | 0 | P1 | Complete | — |
| [T02](T02-placement-script.md) | edps-hierarchy-management moves classes to their home | 0 | P1 | Complete | — |
| [T03](T03-metadata-schema-1-5.md) | Metadata reads the exposed table and retires carry-down exclusions | 0 | P2 | Complete | T02 |
| [T04](T04-orgmodel-update-placement.md) | edps-orgmodel-update puts new classes in their home | 0 | P1 | Complete | T01, T02 |
| [T05](T05-alignment-skills-name-home.md) | edps-domain-alignentities and edps-model-integration name a class's home | 0 | P2 | Complete | T01 |
| [T06](T06-map-class-home.md) | edps-org-model-map reads a class from its home and labels it correctly | 0 | P2 | Complete | — |
| [T07](T07-alignment-validator-references.md) | edps-model-validatealignment resolves master data and other homes | 0 | P2 | Complete | — |
| [T08](T08-models-02-03-master-data.md) | Review orgModel 02 and 03 for master data | 0 | P2 | Complete | T02 |
| [T09](T09-tests-independent-of-orgmodel.md) | Skill tests no longer depend on this repository's orgModel | 0 | P2 | Complete | — |
| [T10](T10-index-and-packaging.md) | Fix INDEX.md path and package without caches | 0 | P3 | Complete | — |
| [T11](T11-phase-0-closeout.md) | Phase 0 close-out: checks, change summary, owner sign-off | 0 | P1 | Complete | T01, T02, T03, T04, T05, T06, T07, T08, T09, T10 |
| [T12](T12-navigator-skill-scaffold.md) | Create the edps-process-navigator skill | 1 | P0 | Complete | — |
| [T13](T13-scene-data-builder.md) | Build scene data from every process | 1 | P0 | Complete | T12 |
| [T14](T14-roles-and-items.md) | Derive participant roles and the items passed | 1 | P0 | Complete | T13 |
| [T15](T15-scene-design.md) | Design the scene with the owner | 2 | P0 | Complete | T12 |
| [T16](T16-figure-and-icon-set.md) | Figure sets: core, contract, default and this organization's set | 2 | P0 | Complete | T15 |
| [T17](T17-page-builder.md) | Assemble the single-page navigator | 3 | P0 | Complete | T12, T13 |
| [T18](T18-stage-rendering.md) | Render a scene on the stage | 3 | P0 | Complete | T14, T16, T17 |
| [T19](T19-step-through-playback.md) | Step through a scene | 3 | P0 | Complete | T18 |
| [T20](T20-animation.md) | Animate a scene | 3 | P1 | Complete | T19 |
| [T21](T21-level-navigation.md) | Move between levels and processes | 3 | P0 | Complete | T18 |
| [T22](T22-model-access.md) | Open a model's flow, domain model and sub-processes | 3 | P1 | Complete | T21 |
| [T23](T23-map-links.md) | Link the navigator and the org model map both ways | 3 | P1 | Complete | T21 |
| [T24](T24-tests-and-gate.md) | Test the navigator and complete its gate | 4 | P0 | Complete | T19, T20, T21, T22, T23 |
| [T25](T25-owner-walkthrough.md) | Walk through the navigator with the owner | 4 | P1 | Complete | T24 |
| [T26](T26-docs-and-closeout.md) | Document the navigator and close the project | 4 | P0 | Complete | T25 |

Phase 0 fixed the entity placement issues before any navigator feature was built; the owner signed it off on 2026-12-24. Phases 1 to 4 build the navigator ([task breakdown](../artifacts/Analysis/task-breakdown.md)); estimates and the schedule are in [effort estimates](../artifacts/Analysis/effort-estimates.md) and the [schedule](../artifacts/Analysis/project-schedule.md).

## Progress Against Schedule
Schedule set 2026-12-24 ([schedule](../artifacts/Analysis/project-schedule.md)), calendar uncommitted: 34.88 working days for one person on the PERT estimates (34.88 person-days), plus a 3.98-day buffer. At the pace recorded on PRJ-08 and Phase 0, 4–7 calendar days.

| Date | Task | Estimate (person-days) | Actual |
|---|---|---|---|
| 2026-12-24 | T12 | 0.54 | under 1 hour |
| 2026-12-24 | T15 | 2.75 | about 1.5 hours |
| 2026-12-24 | T16 | 2.92 | about 2.5 hours, including the CHG-003 rework |
| 2026-12-24 | T13 | 3.92 | about 1.5 hours |
| 2026-12-24 | T14 | 1.67 | about 1 hour |
| 2026-12-24 | T17 | 1.67 | about 45 minutes |
| 2026-12-24 | T18 | 3.33 | about 1 hour |
| 2026-12-24 | T19 | 3.33 | about 1.5 hours |
| 2026-12-24 | T21 | 2.75 | about 30 minutes |
| 2026-12-24 | T20 | 2.33 | about 45 minutes |
| 2026-12-24 | T22 | 2.25 | about 1 hour |
| 2026-12-24 | T23 | 1.67 | about 45 minutes |
| 2026-12-24 | T24 | 2.25 | about 45 minutes |
| 2026-12-24 | T25 | 1.83 | about 15 minutes, plus the owner's walkthrough |
| 2026-12-24 | T26 | 1.67 | about 30 minutes |

**Totals for T12–T26**: 34.88 person-days estimated (PERT); about 15 hours actual, within one calendar day, plus the owner's reviews. All 26 tasks complete; the owner signed off the project on 2026-12-24.

## Blockers
None
