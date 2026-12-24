# T12 - Create the edps-process-navigator skill

**Task ID**: T12  
**Phase**: Phase 1 - Scene Data  
**Priority**: P0-Critical  
**Estimated Effort**: 0.54 person-days (PERT 0.25/0.5/1, confidence 96%)  
**Status**: Not Started  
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

- [ ] `run_suite.py` passes with the new skill: structure and catalogue checks list it
- [ ] `run_gate.py --lint` accepts its gate.json

## Dependencies

- None
