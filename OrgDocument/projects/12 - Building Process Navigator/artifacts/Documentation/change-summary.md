# Change Summary — PRJ-12 Building Process Navigator

**Project**: PRJ-12
**Sources**: [process-navigator-description.md](../Source%20Materials/process-navigator-description.md), [open-question-answers.md](../Source%20Materials/open-question-answers.md), [item-verb-answers.md](../Source%20Materials/item-verb-answers.md); Phase 0 from the entity placement feedback (rounds 1 to 6)
**Branches**: `process-navigator` (Phase 0 and the skill prefix), `navigator-development` (the navigator, T12 to T26); both pushed, not merged to `main`
**Prepared**: 2026-12-24, for the owner's sign-off in T26

## What the project built

The **Process Navigator**: a new skill, `edps-process-navigator`, that turns an organization's orgModel into one self-contained HTML page for people who do not read sequence diagrams. Each collaboration diagram becomes a scene on a stage of figures, played message by message:

- **Who takes part**: participants stand in lanes, boxes are rooms, and each figure follows its stereotype and role (a person, the parent process as an office, a boundary, a worker for a control, an entity with its item). The figures are designed for each organization from its own model; a neutral set is used until then.
- **What moves**: a message to an entity is an input (Read, Run, Check, …) or a deliverable (Write, Update, Record, …), drawn with the entity's icon riding the arrow; a reply carries what was written since its request.
- **How it plays**: step by step (Next, Back, Restart, keys, dots) or by itself (Play, Pause, three speeds); alt blocks pause on a card per branch, opt blocks on play-or-skip, loops play once with a badge; motion follows the reduced-motion setting.
- **Where it leads**: stepping inside a decomposed control plays its sub-process and Back returns to the step left; tabs open the model's flow, domain model and sub-processes; the page and the Org Model Map link to each other for the same model.

Before Phase 1 the project fixed entity placement in the skills (Phase 0, [CHG-001](../Changes/CHG-001-entity-placement.md), signed off 2026-12-24) and prefixed the owner's skills with `edps-` ([CHG-002](../Changes/CHG-002-skill-prefix.md)).

## Skill changes (navigator work)

| Skill | Version | Tasks | Change |
|---|---|---|---|
| `edps-process-navigator` | new, 1.0.0 (S43) | T12–T24, T26 | Scene data builder and validator (format 1.3: scenes, participants with figure and class, steps with block, branch and items, documents, verbs), figure core, neutral figure set, figure-set contract, checker and review sheet, page builder (scene data, figure set and scripts inlined; links to the map), stage layout, playback, model tabs; gate 1.0.0; 97 tests in seven files, including headless-browser tests that skip without a browser |
| `edps-org-model-map` | 2.7.0 → 2.8.0 | T23 | Opens on `#model=<folder>`, keeps the address in step, and offers ▶ Play in the navigator when the navigator page is beside it; map data format unchanged; 3 tests added (53 in all) |
| `edps-orgmodel-update` | 1.3.1 → 1.4.0 | T26 | Its metadata refresh step also rebuilds the navigator page after the map, and checks the figure set for new entities |
| `edps-workflow-orchestrator` | 2.0.0 → 2.1.0 | T12 | Catalogues `edps-process-navigator` as S43 (Visualization) |
| Skills `INDEX.md`, `README.md` | INDEX 2.9.0 → 2.11.0 | T12, T26 | Entries for the navigator |

## orgModel changes

| File | Change | Task |
|---|---|---|
| `OrgDocument/orgModel/navigator-figure-set.js` | New: this organization's figure set, "AI-assisted skill development", with an icon for each of the 45 entities | T16 |
| `OrgDocument/orgModel/process-navigator.html` | New: the navigator page | T17–T23 |
| `OrgDocument/orgModel/org-model-map.html` | Rebuilt with the navigator link | T23 |

No model was changed for the navigator (R-018): the diagrams, domain models and metadata are read as they are.

## Decisions along the way

| Decision | Where recorded |
|---|---|
| Figures by stereotype and role; one scene per collaboration diagram; step-through playback; SVG figures; one page for stakeholders; the map stays the overview; entity messages are the items; every process plus the organization's data | [open-question-answers.md](../Source%20Materials/open-question-answers.md) (OQ-1 to OQ-7) |
| Alt/opt/loop played as the viewer picks, with defaults; lanes; flat side-on diorama style | [scene design note](../Design/scene-design.md), T15 |
| Figures designed for each organization, kept with its org model; neutral default in the skill | [CHG-003](../Changes/CHG-003-figure-sets-per-organization.md) |
| More input and deliverable verbs; default list with an organization override | [item-verb-answers.md](../Source%20Materials/item-verb-answers.md), R-018 revised, R-022 |
| Equal lanes with figures scaled to the lane, instead of fixed outside lanes | Design note, changed in T18 |

## Requirements

All 22 requirements are covered by completed tasks ([task breakdown](../Analysis/task-breakdown.md#requirement-coverage)); the six success criteria are met:

| Goal | Evidence |
|---|---|
| SC-001 Every process and level can be played; the organization's data are the shared items | 14 scenes from 3 processes, all reached by stepping inside (T21); master data tagged shared |
| SC-002 Every message stepped through with caption and item | 268 of 268 messages reachable; every input and deliverable shown matches the data (T19) |
| SC-003 Figures by stereotype and role from the organization's set | 172 figures, none overlapping (T18); 45 of 45 entities with icons (T16) |
| SC-004 One page, no server | Page opens from `file://`, loads nothing from elsewhere; gate check (T17, T24) |
| SC-005 Access to flow, domain model, sub-processes; links with the map | Tabs (T22); map links both ways (T23) |
| SC-006 A real-life feel, confirmed by the audience | Owner walkthrough: "Everything looks good" (T25) |

## Known limits

- Flow charts and class diagrams are shown as their Mermaid source in the Flow and Domain model tabs, not drawn; drawing them offline would mean embedding a diagram library of several megabytes.
- Model 02 has no collaboration diagram yet, so its scene says "This model has no flow yet".
- The page and the map link to each other only when both are built into the same folder, and each page adds its link only if the other exists when it is built: after a first navigator build, rebuild the map.

## Effort

| | |
|---|---|
| Estimated (PERT, T12–T26) | 34.88 person-days; calibrated forecast 4–7 calendar days |
| Actual (T12–T26) | about 15 hours, within one calendar day (2026-12-24), plus the owner's reviews |
| Phase 0 (T01–T11) | 2 calendar days |

The per-task actuals are in [task tracking](../../tasks/task-tracking.md#progress-against-schedule). They suggest the conventional estimates run about 15 times the actual effort for this kind of work with an AI assistant.

## Verification at close

- `edps-integration-testing`'s `run_suite.py`: 114 of 114 checks.
- `run_gate.py edps-process-navigator` on this project: PASSED, 6 of 6 checks.
- `check_figures.py OrgDocument/orgModel/navigator-figure-set.js --orgmodel OrgDocument/orgModel --strict`: 45 of 45 entities listed.
- The navigator's tests pass from a copy of the skills with no orgModel.
- `build_navigator_page.py --refresh` (the quick start in SKILL.md) leaves the hierarchy metadata unchanged and writes the page.
