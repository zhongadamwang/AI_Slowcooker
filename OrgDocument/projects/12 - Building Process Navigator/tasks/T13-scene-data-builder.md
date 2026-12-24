# T13 - Build scene data from every process

**Task ID**: T13  
**Phase**: Phase 1 - Scene Data  
**Priority**: P0-Critical  
**Estimated Effort**: 3.92 person-days (PERT 2.5/3.5/7, confidence 64%)  
**Status**: Not Started  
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

- [ ] For the current orgModel, the data has one scene per collaboration.md (14) and 268 messages in their written order
- [ ] A fixture with alt/else, opt and loop blocks yields messages tagged with their block and branch
- [ ] Every decomposed control links to its sub-scene and back
- [ ] The validator rejects a document that breaks the format

## Dependencies

- T12 (Create the edps-process-navigator skill)
