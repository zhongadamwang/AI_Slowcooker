# Map Levels and Focused-Model View After the M3 Walkthrough

**Change ID**: SCOPE-CHG-001  
**Date Created**: 2026-12-11  
**Status**: Implemented (2026-12-11)  
**Priority**: High  
**Requested By**: Project owner (M3 mockup walkthrough)

## Summary
Add a single Organisation model at Level 0, and change what surrounds a focused model: named rings for its parent, siblings and related branches, one line per entity and target, and no other models.

## Change Details

### Current State
- Each orgModel process is a Level 0 model (DD-005); the overview at Level 0 shows the processes side by side.
- A focused model is surrounded by its parent and linked models; every other model collapses into a "+N" bubble per level (DD-006).
- Each relationship is its own line.
- Map data format 1.0 (T06) and the `org-model-map` builder (T07) implement this numbering.

### Proposed State
- **DD-010**: one root model, *Organisation*, at Level 0 holds the processes as submodels. Processes are Level 1; a decomposed participant is node `level` + 2.
- **DD-011**: a focused model shows its parent and siblings always, plus the branch below the closest common ancestor for each relationship into another branch. All are named rings; no "+N" bubble. One line per entity–target pair; its card lists every relationship it stands for.
- **Map data format 2.0**: the Organisation model is added (`id` `organisation`, `process` null, `diagram` null); levels shift by one. Breaking for any 1.0 reader, but no page reads 1.0 yet.

### Rationale
Walkthrough feedback (Source Materials: [map-design-feedback-answered.md](../Source%20Materials/map-design-feedback-answered.md)): I-1 and I-2 marked Change, and R-019 failed because "not related model bubbles should not show". Clarifications on 2026-12-11: other-branch entities show the branch below the common ancestor; the parent ring always shows; the root is named "Organisation".

## Impact Analysis

| Affected | Impact |
|---|---|
| DD-005, DD-006 | Superseded in part by DD-010 and DD-011 |
| R-002, R-010, R-019 | Wording unchanged; DD-010/DD-011 now say how they are met |
| T06 map data format (completed) | Format 2.0; the T06 document stays as the 1.0 record |
| T07 builder (completed) | `build_map_data.py`, `map_format.py`, tests and gate move to 2.0 |
| T08 design and mockup (in progress) | Design notes, sample data and mockup revised; M3 waits for the owner to re-check I-1, I-2 and R-019 |
| T09–T13 (not started) | Build to DD-010 and DD-011 |
| Schedule | No change; the rework is inside T08 |

## Implementation Plan
1. Record DD-010 and DD-011.
2. Move the format, builder, checker, tests and gate to 2.0; rebuild the real map data.
3. Regenerate the sample data; revise the mockup and design notes.
4. Owner re-checks I-1, I-2 and R-019 on the revised mockup.

## Acceptance Criteria
- The builder output and the sample data validate as format 2.0, with exactly one Level 0 model.
- In the mockup, a focused model shows only its parent, siblings and related branches, each as a named ring, with one line per entity–target pair.
- The owner records Keep for I-1 and I-2 and Pass for R-019 on the revised mockup. *Met in round 2, 2026-12-11.*
