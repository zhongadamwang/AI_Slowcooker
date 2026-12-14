# VR-1 Does Not Cover External-System Boxes

**Change ID**: SKILL-CHG-002  
**Date Created**: 2026-12-13  
**Status**: Approved — option A (owner, 2026-12-13); skill clarification deferred to a later iteration  
**Priority**: Low  
**Requested By**: PRJ-10 T09 (whole-tree compliance check)  
**Requirement**: R-042 (a skill that gets in the way of good modeling is recorded and decided)

## Summary
`edps-compliance` rule VR-1 says each `box` must have exactly one external actor sending into it. In [01/01 Project Initialization and Tracking](../../../../orgModel/01/01/collaboration.md), the `GitHub` box marks an external system. Nothing outside every box sends into it: its only senders are the two GitHub issue controls in the Project Initialization and Tracking box, and each first reaches the box's boundary, `GitHubAPI`. A strict reading of VR-1 reports this as an error (zero external actors).

## Change Details

### Current State
VR-1 and VR-2 were written for process boundaries, which a single external actor enters through a boundary participant. Neither `edps-compliance` nor `diagram-generatecollaboration` says how to treat a box that stands for an external system reached from inside another box. The box is how the map shows GitHub as its own boundary.

### Proposed State
- **Option A (recommended):** keep the model. Accept this one VR-1 result as an exception for PRJ-10, and propose for a later skill iteration that VR-1 treat a box whose senders all come from one other box, through its boundary participant, as passing.
- **Option B:** move `GitHubAPI` and `GitHubIssue` out of the box. VR-1 then has nothing to check, but the map no longer shows GitHub as a separate boundary, and the model loses that information.

### Rationale
R-042 keeps skill changes out of PRJ-10 unless decided here. VR-1's purpose, a single entry point through a boundary participant, holds for the GitHub box: its one entry is `GitHubAPI`, and VR-2 passes.

## Impact
- **Models:** none under option A; under option B, 01/01's diagram and metadata.
- **Skills:** none now; a VR-1 clarification in a later iteration under option A.
- **PRJ-10:** T09's criterion "edps-compliance passes" is met with this one accepted exception.

## Decision
Owner, 2026-12-13: "Option A". The model keeps the GitHub box; VR-1's handling of external-system boxes is left for a later skill iteration.
