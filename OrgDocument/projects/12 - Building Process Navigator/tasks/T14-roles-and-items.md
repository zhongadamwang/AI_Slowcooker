# T14 - Derive participant roles and the items passed

**Task ID**: T14  
**Phase**: Phase 1 - Scene Data  
**Priority**: P0-Critical  
**Estimated Effort**: 1.67 person-days (PERT 1/1.5/3, confidence 84%)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-24  
**Last Updated**: 2026-12-24

## Description

Add to the scene data what the figures and items need. Roles: an actor that is the parent process calling down is marked as such, any other actor is a person. Items: a message from a control to an entity that starts Read is an input from that entity, one that starts Write, Update or Create is a deliverable into it, and a reply carries what the steps since its request wrote. Each item names its entity's class, through domain_class where set, so it can be drawn with that entity's icon.

## Objectives

- Each step knows which figure moves and what it carries

## Detailed Requirements

Covers R-006, R-007, R-015, R-018 (goals SC-002, SC-003).

- **FR-14.1**: Parent-process actor: the actor whose id is the control that the parent model decomposes into this model
- **FR-14.2**: Verbs Read (input) and Write, Update, Create (deliverable); the models are read as they are
- **FR-14.3**: A reply's items: what was written between its request and the reply
- **FR-14.4**: A message to an entity with another verb is shown with its caption and no item, and reported

## Acceptance Criteria

- [x] In model 01/03, the actor Domain Analysis is a parent process and Developer is a person
- [x] In model 01/03, 'Write the proposals' gives a deliverable item for New Concept Proposal
- [x] A fixture reply carries exactly the items written since its request
- [x] Every entity message in the current orgModel yields an item or a reported exception

## Dependencies

- T13 (Build scene data from every process)

## Completion Notes (2026-12-24)

**Actual effort**: about 1 hour (estimate 1.67 person-days).

- `edps-process-navigator` 0.5.0, scene data format 1.1: each participant has a `figure` (an actor is `person`, or `team` when it is the participant the model above decomposes into this one) and an entity its `class` (`domain_class`, else its id); each step has `items` with role `in` (Read), `out` (Write, Update, Create) or `carry` (a reply: each entity written since its request, with `written_at` so the page can drop what came from a branch not played). The validator checks all of it; 11 more tests (32 in `test_scene_data.py`).
- Current orgModel ([scene-data.json](../artifacts/Testing/scene-data.json)): 19 people and 11 parent-process teams; 48 inputs, 55 deliverables, 86 carried items. In 01/03 Domain Analysis is a team, Developer a person, "Write the proposals" a deliverable into New Concept Proposal, and both final replies carry Domain Concepts, Domain Alignment and New Concept Proposal. No entity sets `domain_class`, so each class is its participant id.
- Of 119 messages to entities, 103 give an item and 16 use another verb; each of those is shown with its caption and no item, and warned (FR-14.4):

| Scene | Step | From | To | Caption |
|---|---|---|---|---|
| 01 | 25 | Design and Visualization | Org Model | Draft diagrams and model folders |
| 01 | 30 | Compliance and Validation | Org Model | Check the models |
| 01 | 31 | Compliance and Validation | AI Agent Skill | Run each skill's checks |
| 01/01 | 11 | GitHub REST API | GitHub Issue | Store the issue |
| 01/01 | 12 | Issue Create and Update | Task File | Record the issue number |
| 01/05 | 5 | Process Modeling and Hierarchy | Org Model | Refresh metadata and build the map |
| 01/05/01 | 8 | Hierarchy Management | Hierarchy Metadata | Record the node and refresh the index |
| 01/05/01 | 11 | Documentation Automation | Model Folder | Replace the stubs |
| 01/05/01 | 13 | Migration Tools | Model Folder | Rename folders and rewrite links |
| 01/05/03 | 22 | Feedback Discussion | Feedback Item | Log each item with its screen |
| 01/06 | 24 | Org Model Update | Change Record | Mark implemented |
| 01/07 | 10 | Suite Testing | AI Agent Skill | Run each skill's checks |
| 01/08 | 10 | Workflow Orchestration | AI Agent Skill | Run the skill and its gate |
| 01/08 | 11 | Workflow Orchestration | Project State | Save progress |
| 01/08 | 16 | Skill Creation | Skill Registry | Add it to the catalogue |
| 03 | 13 | Developer | Org Model Map Page | Explore the updated model |

  Whether verbs such as Record, Store, Save, Log, Add, Replace, Rename, Mark or Refresh should also count as deliverables (and Run, Check or Explore as inputs) was left to the owner; the models are not changed.

**Owner's answers (2026-12-24, [item-verb-answers.md](../artifacts/Source%20Materials/item-verb-answers.md))**: the change verbs are deliverables, Run, Check and Explore are inputs, and the verb lists are a general default in the skill that an organization extends or replaces in `OrgDocument/orgModel/navigator-settings.json` (R-018 revised, R-022 added). Applied in `edps-process-navigator` 0.6.0, scene data format 1.2 (top-level `verbs`, source kind `settings`; 37 tests). The question counted 10 change verbs and 6 use verbs; the data has 11 (Record twice, Store, Save, Log, Add, Replace, Rename, Mark, Refresh, Draft) and 5 (Run three times, Check, Explore). All 16 now give an item: 53 inputs, 66 deliverables and 94 carried items, and the only warning left is model 02's missing diagram. This organization needs no settings file, since the defaults cover its verbs.
- `run_suite.py`: 109 of 109.

