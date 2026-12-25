# Scene Design — How a Scene Looks and Plays

**Task**: T15 (FR-15.1 to FR-15.4)
**Date**: 2026-12-24
**Status**: Approved by the owner, 2026-12-24
**Mock**: [scene-mock-01-03.html](scene-mock-01-03.html), model 01/03 (Domain Analysis Boundary), its 11 participants and 14 messages copied by hand from its `collaboration.md`
**Covers**: R-002, R-003, R-008, R-015, R-016, R-018, R-019, R-020, R-021 (goals SC-006)

## Owner Decisions (2026-12-24)

| Question | Decision |
|---|---|
| How are alt/else, opt and loop blocks played? (open question in goals.md) | **The viewer picks, with defaults.** See [Branches and Repeats](#branches-and-repeats) |
| Stage layout | **Lanes.** Figures stand in a row in diagram order, like lifelines, and items travel between them |
| Game style | **Flat, side-on diorama.** Flat shapes seen from the front, like a cut-away dollhouse |

## The Page

From top to bottom:

1. **Breadcrumb**: the path of models down to this scene (`EDPS Skill Development Process › Domain Analysis Boundary`); each earlier name opens that scene. **Back to parent** and **Open on the map** sit beside it (R-017, T21, T23).
2. **Stage**: the scene (below).
3. **Caption**: step number (`Step 8 of 14`), the message text in large type, a plain sentence saying who does what, and the item.
4. **Controls**: Back, Play (animation, T20), one dot per step (a dot opens that step), Next. The arrow keys work as Back and Next.

## The Stage

### Layout rules (FR-15.1)

- **Lanes in diagram order.** Each participant gets one lane, in the order its `participant` line appears. A dashed lifeline runs down each lane to the floor, and the figure stands on the floor at the foot of its lane.
- **Boxes are rooms.** Each `box` is drawn as a room (a back wall with its name on a sign) around its lanes. Participants outside every box (the callers) stand outside, to the left. Two boxes, as in 01/01 (its own room and GitHub), are two rooms side by side.
- **Lane width.** Every lane has the same width: the 1,200-unit stage, less margins and the gaps around rooms, divided by the number of participants, and at most 120 units so a small scene does not spread out. The stage is SVG with a `viewBox`, so it scales to the window. *(Changed in T18: the first rule gave outside lanes 100 units, which left 62 units for room lanes in a 17-participant scene; equal lanes fit more evenly.)*

| Lane width | Rule |
|---|---|
| 85 units and more (up to about 13 participants) | Figures up to full size (they scale to the lane), names on up to two lines in 14-point type |
| 62 to 85 units (up to about 18 participants) | Figures scale to the lane, from 60 % to 85 %, so no two figures overlap; names in 12-point type, alternate names two lines lower so neighbours do not touch |
| Under 62 units | Lanes stay at 62 units and the stage grows wider than the window and scrolls sideways (none of today's 14 diagrams needs this; the largest, 17 participants, gets 67-unit lanes and figures at 65 %) |

- **A diagram with no messages** (model 02 today) shows its room and figures and the caption "This model has no flow yet".

### Figures (R-015, R-021)

Figures come from the organization's own figure set, designed from its context and model and kept in `OrgDocument/orgModel/navigator-figure-set.js`; the skill ships a neutral default for organizations without one ([CHG-003](../Changes/CHG-003-figure-sets-per-organization.md)). The kinds below are fixed; what they look like belongs to the organization. The mock uses this organization's set:

| Participant | Figure |
|---|---|
| Actor that is a person | A person |
| Actor that is the parent process calling down | A small office building with people at the windows |
| Boundary | A front desk with a screen |
| Control (one skill) | A worker in a cap at a workbench, a gear on the chest |
| Entity | A filing cabinet with a document on top |

**Item icons**: the set names an icon for each entity, so an entity and the items it sends or receives share one icon. This organization's set uses these icons; its rules (the words below) only cover entities added before the set is regenerated:

| Icon | Words in the entity's name (tried in this order) | Today's entities, for example |
|---|---|---|
| Page (browser window) | page, mockup, layout | Org Model Map Page, Interactive Mockup, Layout Spec |
| Report (page with bars) | report, analysis | Status Report, Scope Analysis |
| List (page with ticks) | task, schedule, estimate, breakdown, inventory, registry, requirements | Requirements Set, Task File, Project Schedule |
| Ticket | issue, ticket, feedback, change, request | GitHub Issue, Feedback Item, Change Record |
| Folder | folder, record, state, metadata, index | Project Record, Hierarchy Metadata, Model Folder |
| Toolbox | skill, tool | AI Agent Skill |
| Document | plan, proposal, spec, script, document; and anything not matched | Process Merge Plan, Use-Case Script, Source Material |
| Diagram (page with linked boxes) | model, diagram, flow, concepts, alignment, map | Org Model, UI Model, Collaboration Diagram |

**Badges**: an input rides in a circle, a deliverable in a square with a **+** tab, and what a reply carries in a dashed square, so the three differ by shape as well as colour.

A control that is decomposed into a sub-model carries a **Step inside ▸** sign; opening it plays the sub-model's scene, and **Back to parent** returns to the same step (R-019, T21).

### One step

- **Spotlight**: the two participants of the message stand in a spotlight with bold names; the others fade to 40 %.
- **Arrow**: an arched arrow above the figures. **It shows where the item travels, not who calls**:

| Message | Arrow | Caption sentence | Item |
|---|---|---|---|
| `Read X` to an entity | From the entity to the worker, solid green | "Entity Alignment takes this from Org Model" | **Input**: X, with its icon |
| `Write X`, `Update X`, `Create X` to an entity | From the worker into the entity, solid orange | "Entity Alignment puts this into Domain Alignment" | **Deliverable**: X, with its icon |
| Any other call (`->>`) | From sender to receiver, solid dark | "AI Assistant asks Concept Extraction" | A request (`!` badge) |
| Reply (`-->>`) | From sender to receiver, dashed dark | "AI Assistant answers Domain Analysis" | **Carries** every entity this scene has written so far, up to three icons on the arrow and all names in the caption |

- **Written so far**: an entity that has received a deliverable keeps a small **new** badge for the rest of the scene.

### Readable without colour; light and dark (FR-15.3)

- Input and deliverable are told apart by the arrow's direction and the words **Input** and **Deliverable**, not by colour alone; replies are dashed.
- Stereotypes differ by shape (person, building, desk, worker, cabinet) as well as colour.
- All colours are tokens with a light and a dark set; the page follows the system setting.
- For a projector: message text 22 px, names 14 px at full stage width, strong outlines on the moving items.

## Branches and Repeats

The 14 blocks in today's diagrams: 8 `opt`, 5 `loop`, 1 `alt`/`else` (01/05/02); two are nested in another (an `opt` in a `loop` in 01/01, an `opt` in the `else` branch in 01/05/02).

| Block | How it plays |
|---|---|
| `alt` / `else` | The stage pauses on one card per branch, each with its condition and number of steps. The main branch, the last (`else`) one, is highlighted, so **Next** takes it; clicking a card plays that branch instead. When the branch ends the scene goes on after the block; **Back** from its first step returns to the cards |
| `opt` | The same, with two cards: **Play it** (highlighted, the default) and **Skip** |
| `loop` | Played once. A dashed badge, "⟳ Repeats: *condition*", stays above the stage while its steps play |
| Nested blocks | Each block pauses where it starts; a loop's badge stays up while an `opt` inside it asks its question |

With the defaults, pressing Next all the way through plays every `opt`, the `else` branch of every `alt`, and every loop once. The step dots count the steps of the path being played and change when a branch is picked.

## What the Page Tasks Build From This

| Task | Takes from this note |
|---|---|
| T13, T14 | Scene data must keep diagram order, boxes and the participants outside them, the block tree (kind, condition, branches), and for each message its verb, item direction and the entities written before it |
| T16 | The figure core (badges, marks, tokens), the figure-set contract, checker and sheet, the neutral default, and this organization's set, in the flat side-on style |
| T18 | Layout rules, spotlight, arrows and items |
| T19 | Caption, controls, step dots, keys, branch cards and loop badge |
| T21, T23 | Breadcrumb, Back to parent, Step inside, Open on the map |

## Open Points

None. The mock leaves out Play (T20), Step inside (no control in 01/03 is decomposed) and the 12-to-17-participant rules, which T18 applies.
