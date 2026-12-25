# Split Map and Navigator to Depth — Owner's Description

**Project**: PRJ-13 Split map and navigator to depth
**From**: Project owner, in conversation
**Date**: 2026-12-25
**Status**: Original source; kept unchanged. Requirements derived from it will be in the Analysis folder.

## 1. Description (verbatim)

> Currently both orgModel map and process navigator are built under the root level, every time when a change in a deeper sub model, the whole map needs to be generated again. It consumes both time and computing resources. I would like to build them in each sub model to only cover current level models and processes. The maps and navigators are linked to parent and children which makes the navigation smoothly. I will be able to open them in any level to start browsing.

## 2. Intake decisions (2026-12-25)

- **Name**: "Split map and navigator to depth", as given by the owner.
- **Branch**: `split-map-navigator`, created by the owner's request from `main` after PR #7 was merged.
- **Project structure**: flat (no orgModel process of its own) and solo mode, as for PRJ-12; the work changes the skills that build the pages. Applied as defaults; the owner can change them.
