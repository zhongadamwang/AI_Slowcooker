# Add State Machine — Owner's Description

**Project**: PRJ-14 Add state machine
**From**: Project owner, in conversation
**Date**: 2026-12-25
**Status**: Original source; kept unchanged. Requirements derived from it will be in the Analysis folder.

## 1. Description (verbatim)

> Kick off a new project "Add state machine"

## 2. Intake decisions (2026-12-25)

- **Scope**: asked what the state machine should cover, the owner chose **entity lifecycles**: a state diagram for each business entity in the orgModel (for example Project Record: Draft → Active → Closed), kept beside its domain model, built and checked by the skills. Not chosen for now: showing the lifecycles on the map and in the navigator, and states of processes or workflows themselves.
- **Name**: "Add state machine", as given by the owner.
- **Branch**: `iteration-9`, created and pushed by the owner's request from `main` after PR #8 was merged.
- **Project structure**: flat (no orgModel process of its own), chosen by the owner; the work changes the skills and adds lifecycles to the existing orgModel.
- **Collaboration mode**: solo, chosen by the owner.
