# What Changed in the orgModel — PRJ-10

**Date**: 2026-12-13  
**Project**: PRJ-10 Building Skills Iteration 7  
**Scope**: `OrgDocument/orgModel` models 01, 02 and 03

## In Short

Before PRJ-10, model 01 described the skills as a learning path in 17 steps, with gaps, old names and a few entities without classes; model 02 was an empty placeholder; model 03 was a placeholder for the network diagram software. Now model 01 describes how the organization develops work with its EDPS skills, in eight stages and 11 child models; model 02 points to where UI prototyping is modeled; and model 03 describes how the org model is kept current and viewed.

## Model by Model

| Model | Before | After |
|---|---|---|
| [01](../../../../orgModel/01/main.md) | "Skill Development Process": learning path, 17 steps, 10 diagrams, no children | **EDPS Skill Development Process**: 8 stages, 8 children, Design and Visualization split into 3 more; 12 diagrams on 3 levels |
| [02](../../../../orgModel/02/main.md) | "UI Prototype Skill Development Process": placeholder diagram, UI model classes | **Pointer** to [01/05/03 UI Prototyping](../../../../orgModel/01/05/03/main.md) and [01/05/02](../../../../orgModel/01/05/02/main.md); keeps its UI model classes and vocabulary, which three skills read (DD-001) |
| [03](../../../../orgModel/03/main.md) | "Network Diagram Graph Process": every file a placeholder | **Org Model Maintenance and Viewing**: the update-then-map cycle at one level, 4 test cases |

## Model 01's Children

| Folder | Stage | Skills modeled |
|---|---|---|
| [01](../../../../orgModel/01/01/main.md) | Project Initialization and Tracking | project documents, planning and tracking, status reports, GitHub issues |
| [02](../../../../orgModel/01/02/main.md) | Requirements Processing | sanitize, ingest, merge, goals, W5H, scope |
| [03](../../../../orgModel/01/03/main.md) | Domain Analysis | extract, align, propose concepts |
| [04](../../../../orgModel/01/04/main.md) | Planning | tasks, estimates, schedule |
| [05](../../../../orgModel/01/05/main.md) | Design and Visualization | [05/01 process modeling and hierarchy](../../../../orgModel/01/05/01/main.md), [05/02 use-case and UI models](../../../../orgModel/01/05/02/main.md), [05/03 UI prototyping](../../../../orgModel/01/05/03/main.md) |
| [06](../../../../orgModel/01/06/main.md) | Process, Change and Model Integration | change, impact, process merge, top requirements, integration, orgmodel-update |
| [07](../../../../orgModel/01/07/main.md) | Compliance and Validation | hierarchy validation, EDPS compliance, the suite |
| [08](../../../../orgModel/01/08/main.md) | Orchestration and Meta | navigator, orchestrator, skill creator |

## In Numbers

| | Before | After |
|---|---|---|
| Models in the map | 3 | 15, on 4 levels |
| Boundaries | — | 14 |
| Entities in the map, all with a same-named class | some without a class (R-029) | 50, all with a class |
| Relationships in the map | — | 82, of which 31 join entities in different models |
| Test cases in model 01 | 74 (17 removed as learning-path content) | 107 (57 carried, 50 new) |
| Test cases in model 03 | 0 | 4 |
| Map warnings | — | 0 |

## What Was Removed

The learning-path framing (training steps, the "HR / Learning Dept" participant, related classes, terms and test cases) is gone from model 01, as listed in the [model inventory](../Analysis/model-inventory.md). Nothing about how the skills work was lost: every carried item is mapped to its new folder there.

## The Map

The map of the improved models is saved at [`OrgDocument/orgModel/org-model-map.html`](../../../../orgModel/org-model-map.html). Open it in a browser; no server is needed. [Model 03](../../../../orgModel/03/main.md) gives the command to rebuild it after a change.

## Decisions Behind the Changes

[DD-001 to DD-009](../Analysis/design-decisions.md), the approved [target structure](../Analysis/target-structure.md), and two skill change records: [SKILL-CHG-001](../Changes/2026-12-13-SKILL-CHG-001-map-tests-tied-to-old-model-01.md) (map tests, implemented) and [SKILL-CHG-002](../Changes/2026-12-13-SKILL-CHG-002-vr1-external-system-box.md) (VR-1, deferred).

## Left for Later

- Use-case models for model 01's 11 software boundaries (DD-009).
- VR-1's treatment of external-system boxes (SKILL-CHG-002).
- 146 older broken links in other projects' records (DD-007).
