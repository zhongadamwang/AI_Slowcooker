# T23 - Link the navigator and the org model map both ways

**Task ID**: T23  
**Phase**: Phase 3 - The Page  
**Priority**: P1-High  
**Estimated Effort**: 1.67 person-days (PERT 1/1.5/3, confidence 76%)  
**Status**: Not Started  
**Assigned**: Developer  
**Created**: 2026-12-24  
**Last Updated**: 2026-12-24

## Description

The map gains a link to a model's scene in the navigator, and opens on a model given in its address; the navigator links each scene to the same model on the map. The map stays the structural overview.

## Objectives

- Users move between overview and story for the same model

## Detailed Requirements

Covers R-014, R-017 (goals SC-005).

- **FR-23.1**: Map: open on a model from the page address (it has no deep link today), and a 'play in the navigator' action
- **FR-23.2**: Navigator: 'show on the map' for the current scene
- **FR-23.3**: Both pages built into the same folder, so relative links work

## Acceptance Criteria

- [ ] From the map, a model opens the navigator on that model's scene
- [ ] From the navigator, a scene opens the map on that model
- [ ] The map's existing tests still pass

## Dependencies

- T21 (Move between levels and processes)
