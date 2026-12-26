# Which Entities Get a Lifecycle — Owner's Decision

**Project**: PRJ-14 Add state machine
**From**: Project owner, in conversation
**Date**: 2026-12-26
**Status**: Original source; kept unchanged. Recorded in the orgModel in T08; the lifecycles are written in T09.

`check_lifecycles.py --needs` listed 11 entities. The recommendation below was put to the owner, who answered **"Yes"**.

## Give a lifecycle

| Entity | Home | Why |
|---|---|---|
| ChangeRecord | 01/06 | Recorded → Accepted or Rejected → Implemented |
| TaskFile | 01/01 | Not Started / In Progress / Blocked / Complete |
| ProjectRecord | organization | Project status: Initialized → Analysis → Planning → Development → Complete |
| GitHubIssue | 01/01 | Open / Closed, changed on GitHub |
| ProcessNode | 01/05/01 | Has a status; a control is available, then decomposed or planned |
| ModelFolder | 01/05 | Created with stubs → documented (stubs replaced); renamed when migrated |

## Without a lifecycle

| Entity | Home | Reason |
|---|---|---|
| OrgModel | organization | The whole model, a collection always being updated; its parts have their own |
| HierarchyMetadata | organization | Rebuilt from the diagrams each time, never edited |
| SkillRegistry | 01/08 | A catalogue that only grows |
| ProjectState | 01/08 | Workflow progress, a process state (out of scope, R-006) |
| FeedbackItem | 02 | Logged once and handed on; nothing in the model changes it afterwards |
