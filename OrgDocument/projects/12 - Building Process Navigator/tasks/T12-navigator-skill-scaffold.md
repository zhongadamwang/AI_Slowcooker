# T12 - Create the edps-process-navigator skill

**Task ID**: T12  
**Phase**: Phase 1 - Scene Data  
**Priority**: P0-Critical  
**Estimated Effort**: 0.54 person-days (PERT 0.25/0.5/1, confidence 96%)  
**Status**: Complete  
**Assigned**: Developer  
**Created**: 2026-12-24  
**Last Updated**: 2026-12-24

## Description

Set up the navigator as a skill beside edps-org-model-map, so it is built, tested and gated the same way: SKILL.md, gate.json, scripts/, assets/, references/, and its entry in the orchestrator's Skill Catalogue, INDEX.md and README.md.

## Objectives

- The skill exists and passes the suite's structure and catalogue checks

## Detailed Requirements

Covers R-016, R-011 (goals SC-004).

- **FR-12.1**: Folder `.github/skills/edps-process-navigator/` with SKILL.md (frontmatter name, description within 1,024 characters, license), gate.json and an empty scripts/assets/references layout
- **FR-12.2**: Skill ID in the orchestrator's Skill Catalogue; rows in INDEX.md and the skills README
- **FR-12.3**: No reference to this project in the skill's files

## Acceptance Criteria

- [x] `run_suite.py` passes with the new skill: structure and catalogue checks list it
- [x] `run_gate.py --lint` accepts its gate.json

## Dependencies

- None

## Completion Notes (2026-12-24)

**Actual effort**: under 1 hour (estimate 0.54 person-days).

- `.github/skills/edps-process-navigator/`: SKILL.md (description 976 characters, MIT, version 0.1.0, marked as a scaffold), gate.json and empty `scripts/`, `assets/`, `references/` folders (each holds a `.gitkeep` so git keeps it).
- Skill ID **S43** (Visualization, utility run on demand, prerequisite S10) in the orchestrator's Skill Catalogue (orchestrator 2.1.0); rows in INDEX.md (2.10.0) and the skills README; skill-ID range S00–S43 updated in all three.
- Gate: the orgModel index exists, and a `process-navigator.html` is under the project's `artifacts/`. The second check fails until T17 builds the page.
- Verification: `run_gate.py --lint` 44/44 gates clean; `run_suite.py` 107/107 (structure and catalogue checks list `edps-process-navigator`, S43). No reference to this project in the skill's files.

