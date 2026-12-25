# Links from Model Folders — Owner's Decision

**Project**: PRJ-13 Split map and navigator to depth
**From**: Project owner, in conversation
**Date**: 2026-12-25
**Status**: Original source; kept unchanged. It adds R-031 to R-033 in [requirements.md](../Analysis/requirements.md).

## 1. Decision (verbatim)

> In each model folder, add the link to it's corresponding map and navigator for better usability

Given after the [navigation folder decision](navigation-folder-decision.md).

## 2. How it was applied (2026-12-25)

- **Where**: in each model folder's `main.md`, near the top, a line linking to that level's map and navigator in `OrgDocument/Model navigation`.
- **Written once, not on every build**: the link's path depends only on where the model folder sits, so it never changes when the pages are rebuilt. It is written when a model folder is created, by the skills that create model folders, and once for the existing folders. The page builders still never write into the orgModel (R-028).
- **Organization level**: the orgModel root has no `main.md`; its hierarchy index (`hierarchy-index.md`) links to the organization level's pages instead. Applied as a default; the owner can change it.
