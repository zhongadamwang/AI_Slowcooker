# T22 - Open a model's flow, domain model and sub-processes

**Task ID**: T22  
**Phase**: Phase 3 - The Page  
**Priority**: P1-High  
**Estimated Effort**: 2.25 person-days (PERT 1.5/2/4, confidence 76%)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-24  
**Last Updated**: 2026-12-24

## Description

From a scene, give access to the rest of its model: the flow (process.md), the domain model and the list of sub-processes, each linking to the scenes and documents it names.

## Objectives

- A scene is the entry to everything its model describes

## Detailed Requirements

Covers R-013 (goals SC-005).

- **FR-22.1**: Panel or tab per kind: flow, domain model, sub-processes
- **FR-22.2**: Links between them and to the scenes
- **FR-22.3**: Content taken from the model files at build time; links to the source files

## Acceptance Criteria

- [ ] For every scene, its flow, domain model and sub-processes are reachable and link to each other
- [ ] A sub-process link plays that sub-process's scene

## Dependencies

- T21 (Move between levels and processes)
