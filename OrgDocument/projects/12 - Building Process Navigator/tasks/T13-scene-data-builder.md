# T13 - Build scene data from every process

**Task ID**: T13  
**Phase**: Phase 1 - Scene Data  
**Priority**: P0-Critical  
**Estimated Effort**: 3.92 person-days (PERT 2.5/3.5/7, confidence 64%)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-24  
**Last Updated**: 2026-12-24

## Description

Read the orgModel into a versioned scene-data document: every process in hierarchy-index.json and every level below it, each model's participants (id, label, stereotype, box) and its messages in order with label, kind (request, reply, async) and the alt/opt/loop block they sit in, plus the decomposition links between levels and the organization's domain model. The existing participant parser is reused; messages need a reader that keeps labels and arrow kinds.

## Objectives

- One data document describes every scene the page can play

## Detailed Requirements

Covers R-001, R-011, R-012, R-019 (goals SC-001).

- **FR-13.1**: Process list from hierarchy-index.json, so a new process appears without changes
- **FR-13.2**: Message reader keeps label, arrow kind and block (alt/else, opt, loop); the current pattern keeps only sender and receiver
- **FR-13.3**: Decomposition links (`%% Decomposition:`) give each decomposed control its sub-scene, and each sub-scene its parent
- **FR-13.4**: Data format documented in references/ with a version and a validator, like the map's map_format.py
- **FR-13.5**: Warnings for anything it cannot read; never a silent drop

## Acceptance Criteria

- [x] For the current orgModel, the data has one scene per collaboration.md (14) and 268 messages in their written order
- [x] A fixture with alt/else, opt and loop blocks yields messages tagged with their block and branch
- [x] Every decomposed control links to its sub-scene and back
- [x] The validator rejects a document that breaks the format

## Dependencies

- T12 (Create the edps-process-navigator skill)

## Completion Notes (2026-12-24)

**Actual effort**: about 1.5 hours (estimate 3.92 person-days).

- `edps-process-navigator` 0.4.0: `scripts/build_scene_data.py` (builder, `--out` and `--check` like the map's), `scripts/scene_format.py` (validator), [`references/scene-data-format.md`](../../../../.github/skills/edps-process-navigator/references/scene-data-format.md) (format 1.0) and `scripts/test_scene_data.py` (21 tests on temporary orgModels).
- Participants come from `edps-hierarchy-management`'s `parse_collaboration`; a new message reader keeps caption, arrow and kind (`request`, `reply`, `async`) and tags each message with its innermost block and branch; branch ranges cover nested blocks.
- Current orgModel ([scene-data.json](../artifacts/Testing/scene-data.json)): 3 processes, 14 scenes (one per `collaboration.md`), 172 participants, 268 steps in written order (231 requests, 37 replies; the sender and receiver order matches `build_metadata.py`'s parser in every scene), 14 blocks, 11 sub-scene links, each with its parent link back, and 9 organization master data classes. One warning: model 02 has no sequence diagram yet.
- `run_suite.py`: 109 of 109.

