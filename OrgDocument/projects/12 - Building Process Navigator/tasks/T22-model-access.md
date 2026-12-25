# T22 - Open a model's flow, domain model and sub-processes

**Task ID**: T22  
**Phase**: Phase 3 - The Page  
**Priority**: P1-High  
**Estimated Effort**: 2.25 person-days (PERT 1.5/2/4, confidence 76%)  
**Status**: Complete  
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

- [x] For every scene, its flow, domain model and sub-processes are reachable and link to each other
- [x] A sub-process link plays that sub-process's scene

## Dependencies

- T21 (Move between levels and processes)

## Completion Notes (2026-12-24)

**Actual effort**: about 1 hour (estimate 2.25 person-days).

- `edps-process-navigator` 0.12.0, scene data format 1.3: each scene carries its model's `process.md` and `domain-model.md` (`documents`, taken at build time; 73 KB for the current orgModel). The page has four tabs: **Scene**, **Flow**, **Domain model** and **Sub-processes**. `assets/navigator-docs.js` renders the Markdown (headings, paragraphs, lists, tables, quotes, code, emphasis, links) without any library; a link to another model's file opens that model's scene or tab, other links open the file (the builder embeds the repository root relative to the page); Mermaid diagrams are shown as their source, since the page carries no diagram renderer. Each tab links to the others and to its source file; Sub-processes lists each decomposed participant with ▶ to play its scene, and the model it is part of.
- Tests: `scripts/test_navigator_docs.py` (5: paths and links, Markdown, folders to scenes, the tabs and their links, the sub-processes tab), plus documents in the scene data and the page's repository root.
- Current orgModel, in headless Chrome from `OrgDocument/orgModel/process-navigator.html`: 01/03's Flow renders with links to its test cases (`../../OrgDocument/orgModel/01/03/test-cases/...`) and to the other tabs; its Domain model renders its table, shows its diagram as source, and its link to model 06 opens that scene; 01's Sub-processes lists 8, and ▶ plays the first; a leaf model says it has none and links to its parent.
- **Limit**: flows and class diagrams are shown as Mermaid source, not drawn. Drawing them offline would mean embedding a diagram renderer of several megabytes; the source file link opens them where Mermaid is rendered.
- `run_suite.py`: 113 of 113.

