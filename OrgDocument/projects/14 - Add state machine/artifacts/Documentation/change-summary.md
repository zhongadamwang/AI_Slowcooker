# Change Summary — PRJ-14 Add state machine

**Project**: PRJ-14
**Sources**: [state-machine-description.md](../Source%20Materials/state-machine-description.md), [open-question-answers.md](../Source%20Materials/open-question-answers.md), [entity-decisions.md](../Source%20Materials/entity-decisions.md), [lifecycle design](../Design/lifecycle-design.md)
**Branch**: `iteration-9`, from `main` at 119cb01; pushed, not merged
**Prepared**: 2026-12-26, for the owner's sign-off in T12
**Signed off**: 2026-12-26 by the owner

## What the project built

Each business entity of the orgModel whose state changes now has a **lifecycle**: the states it moves through and the transitions between them, kept beside its class and checked against the collaboration diagrams.

- **Where it lives.** A Mermaid `stateDiagram-v2` under `### <Class>` in a `## Lifecycles` section of the `domain-model.md` that defines the class, right after Entities (and Exposed from Sub-Domains). It renders as a diagram on GitHub. Entities ruled out are listed with a reason in a `### Without a lifecycle` table in the same section.
- **Linked to the messages.** Each transition is labelled with the collaboration-diagram message that causes it (several joined by ` / `), or a cause in brackets that is not a message. Messages that change an entity's data but not its state are listed under the diagram.
- **Checked.** Errors for an unreadable block, a lifecycle away from its class's home, a missing or repeated initial state and unreachable states (LC-1 to LC-4); warnings, both ways, where the lifecycle and the messages disagree, for unlabelled transitions, and for an entity that needs a lifecycle and has no decision (LC-5 to LC-8). Warnings never fail the check.
- **Which entities need one.** A class with a `status` or `state` property, or one changed by a message whose verb is a deliverable verb other than a creating one. The skill lists them; the owner decides.
- **Drafted.** The skill drafts a lifecycle from the messages, as a starting point to refine.
- **Kept.** The skills that write domain models keep the section and run the check; moving a class to a new home moves its lifecycle with it.

## Skill changes

| Skill | Version | Tasks | Change |
|---|---|---|---|
| `edps-entity-lifecycle` | new, 1.0.0 (S45, Domain) | T02–T05, T07, T09, T10, T12 | Lifecycle format 1.0 ([reference](../../../../../.github/skills/edps-entity-lifecycle/references/lifecycle-format.md)); `lifecycle_format.py` (structure, LC-1 to LC-4, LC-7), `check_lifecycles.py` (LC-5, LC-6, LC-8; `--needs`, `--json`, `--report`), `propose_lifecycle.py` (`--class`, `--undecided`, `--apply`); gate 1.0.0 (report format 1.0 and no errors hard, every entity decided soft); 65 tests |
| `edps-documentation-automation` | 1.4.0 → 1.5.0 | T06 | Domain-model template has the Lifecycles section; regenerating carries it over unchanged and runs the check |
| `edps-orgmodel-update` | 1.5.1 → 1.6.0 | T06 | Keeps the section; a Lifecycles step runs the check and reports under `### Entity Lifecycles` in its summary |
| `edps-hierarchy-management` | 2.3.0 → 2.4.0 | T06 | `place_classes.py` moves a lifecycle, or a Without row, with its class when the class's home changes (2 new tests) |
| `edps-workflow-orchestrator` | 2.2.0 → 2.3.0 | T07 | Catalogues `edps-entity-lifecycle` as S45, run on demand |
| Skills `INDEX.md`, `README.md` | INDEX 2.12.0 → 2.13.0 | T07 | Entries for `edps-entity-lifecycle` |

## orgModel and Model navigation changes

| Path | Change | Task |
|---|---|---|
| `orgModel/domain-model.md` | Lifecycle for ProjectRecord; Without rows for HierarchyMetadata, OrgModel | T08, T09 |
| `orgModel/01/01/domain-model.md` | Lifecycles for TaskFile, GitHubIssue | T09 |
| `orgModel/01/05/domain-model.md` | Lifecycle for ModelFolder | T09 |
| `orgModel/01/05/01/domain-model.md` | Lifecycle for ProcessNode | T09 |
| `orgModel/01/06/domain-model.md` | Lifecycle for ChangeRecord | T09 |
| `orgModel/01/06/collaboration.md`, `process.md` | New message "Record the decision", from the Developer to the Change Record, so the owner's decision is recorded on the change; step 2 says so | T09 |
| `orgModel/01/08/domain-model.md`, `02/domain-model.md` | Without rows for ProjectState, SkillRegistry; FeedbackItem | T08 |
| `orgModel/01/hierarchy-metadata.json`, hierarchy indexes | Refreshed for the new messages (counts and timestamps) | T09 |
| `Model navigation/` | Level data rebuilt for 01/01, 01/05, 01/05/01, 01/06, 01/08 and 02, whose Domain model tab shows the new sections as text | T08, T09 |

No other part of a domain model changed; the hierarchy checks report the same findings as before.

## The lifecycles

| Entity | Home | States |
|---|---|---|
| ChangeRecord | 01/06 | Proposed → Approved or Rejected (Record the decision) → Implemented (Mark implemented) → Verified |
| TaskFile | 01/01 | Not Started → In Progress ⇄ Blocked → Completed; issue sync can complete or reopen a task |
| GitHubIssue | 01/01 | Open ⇄ Closed |
| ProjectRecord | organization | Initialized → Planned → Development → Complete |
| ProcessNode | 01/05/01 | Available → Decomposed or Leaf; a Leaf can still be decomposed |
| ModelFolder | 01/05 | Stubbed → Documented |

Ruled out: HierarchyMetadata, OrgModel, ProjectState, SkillRegistry, FeedbackItem, each with its reason.

## Decisions along the way

| Decision | Where recorded |
|---|---|
| Entity lifecycles in scope (not process states, not shown on the map or navigator); flat archetype, solo | [state-machine-description.md](../Source%20Materials/state-machine-description.md) |
| Lifecycle in the class's home domain-model.md; linked to messages and checked with warnings; entities that change; a new skill plus the existing writing skills | [open-question-answers.md](../Source%20Materials/open-question-answers.md) (OQ-1 to OQ-4) |
| Format, check codes, the rule for which entities, the new skill's scripts | [lifecycle design](../Design/lifecycle-design.md), approved in T01 |
| Six entities get a lifecycle, five are ruled out | [entity-decisions.md](../Source%20Materials/entity-decisions.md), T08 |
| A "Record the decision" message added to 01/06; Verified added to ChangeRecord; the ProjectRecord states; a Leaf ProcessNode can be decomposed | T09 (owner's answers) |
| The six lifecycles read correctly | T11 (owner: "Everything looks good") |

## Requirements and goals

All 21 requirements are covered by completed tasks ([task breakdown](../Analysis/task-breakdown.md)). The six success criteria are met:

| Goal | Evidence |
|---|---|
| SC-001 Every entity that needs a lifecycle has one at its class home, rendering on GitHub; the others recorded | 6 lifecycles, 5 Without rows; 0 undecided; all six render in Mermaid (T08, T09) |
| SC-002 Structure checked; message mismatches warned both ways | LC-1 to LC-8, each with unit tests (T02, T03, T10); this orgModel: 0 errors, 0 warnings |
| SC-003 The skill proposes the list and drafts; the owner confirms | `--needs` and `propose_lifecycle.py` (T04, T05); owner's decisions (T08, T09) |
| SC-004 Writing skills keep the section and run the check | Rules in both SKILL.md files, guarded by test_writing_skills.py; place_classes.py moves lifecycles (T06) |
| SC-005 Generic, gated, catalogued, in the suite | No organization names in the skill; gate 1.0.0; S45; suite passes with and without this orgModel (T07, T10) |
| SC-006 The owner confirms the lifecycles read correctly | "Everything looks good" (T11) |

## Known limits

- **Causes that are not messages.** Ten transitions are bracketed, since no message in the model causes them (for example ChangeRecord's Verified, GitHubIssue closing on GitHub, ProjectRecord's sign-off). They are never checked against the diagrams.
- **The rule is a starting point.** Which entities need a lifecycle comes from status properties and deliverable verbs; "Close", for one, is not a deliverable verb unless the organization's settings add it.
- **Not on the pages.** The map and navigator show the Lifecycles section as text in the Domain model tab, not as diagrams.

## Effort

| | |
|---|---|
| Estimated (PERT, T01–T12) | 16.07 person-days; about 5–10 hours at the recorded pace |
| Actual (T01–T12) | about 4 hours over 2026-12-25 and 2026-12-26, plus the owner's reviews |

## Checks at close

- `run_suite.py`: 130/130; gate lint 46/46; the `edps-entity-lifecycle` gate passes on this project.
- `check_lifecycles.py` on this orgModel: 6 lifecycles, 0 errors, 0 warnings, 11 entities listed, 0 undecided.
- Every command in the `edps-entity-lifecycle` SKILL.md runs; two that did not were fixed in T12 (an example class name, and `--undecided` with nothing left to draft).
