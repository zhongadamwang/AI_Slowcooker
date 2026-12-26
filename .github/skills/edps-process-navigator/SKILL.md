---
name: edps-process-navigator
description: Build the Process Navigator for an organization - one self-contained HTML page that plays each process level in OrgDocument/orgModel as a scene for people who do not read sequence diagrams. Each collaboration diagram becomes a stage of flat, game-style SVG figures, played message by message with next/back controls, a caption, and the input or deliverable each step moves (entity Read is an input, Write/Update/Create a deliverable). Stepping into a decomposed control plays its sub-model's scene. The figures and item icons are designed for each organization from its own context and model, kept with its org model as navigator-figure-set.js and checked against a contract; a neutral default set is used until then. Covers every process in hierarchy-index.json, opens from disk with no server, and links both ways with the Org Model Map. Use when the user wants a process explained or presented as a story, wants the navigator built or refreshed, or wants the organization's figure set designed or updated.
license: MIT
metadata:
  version: 2.0.0
  last-updated: "2026-12-25"
---

# Process Navigator

Play an organization's processes as scenes. Where the Org Model Map is the structural overview of every model, the navigator tells the story of one process level: who takes part, which messages pass between them, and which inputs and deliverables move at each step. The scenes come from the organization's model, and the figures are designed for the organization itself.

## Quick Start

```bash
# 1. Bring the hierarchy metadata up to date and build a navigator page (and a map) for every model level
python3 .github/skills/edps-model-navigation/scripts/build_navigation.py --refresh

# 2. Open any level in a browser: no server is needed
open "OrgDocument/Model navigation/process-navigator.html"        # macOS; xdg-open on Linux, start on Windows
```

The per-level pages are built by `edps-model-navigation` into `OrgDocument/Model navigation`, beside the orgModel; this skill provides the navigator page, its scene data and its figures. The pages use the organization's figure set when `OrgDocument/orgModel/navigator-figure-set.js` exists, and the neutral default otherwise; step 1 of the [Workflow](#workflow) designs the organization's own set. A single page of every process can still be built with `build_navigator_page.py --out FILE`.

## Inputs

- `OrgDocument/orgModel/hierarchy-index.json` and each process's `hierarchy-metadata.json`, written by `edps-hierarchy-management`. Every process the index lists is played, so a new process appears without changes here.
- Each model's `collaboration.md`: its participants, stereotypes and messages, in order, with `alt`/`opt`/`loop` blocks.
- The `domain-model.md` beside each collaboration diagram, and the organization's `OrgDocument/orgModel/domain-model.md`: the items (entities) shared by every process.
- `OrgDocument/orgModel/navigator-figure-set.js`, the organization's figure set, when it has one (see [Figure Sets](#figure-sets)).
- `OrgDocument/orgModel/navigator-settings.json`, when the organization's diagrams use verbs the defaults do not know (see [Verbs and Settings](references/scene-data-format.md#verbs-and-settings)).

## Outputs

- The scene data: one JSON document in [scene data format 1.3](references/scene-data-format.md) with every process, every scene, its participants (with figure and class), boxes, steps (with the items they move) and blocks, the sub-scene links, the organization's master data classes and warnings.
- One self-contained HTML page (`process-navigator.html`, by default in `OrgDocument/orgModel/` beside the Org Model Map) with the scene data, the figure set and the page script embedded. It opens from disk with no server and loads nothing from the network.
- The organization's figure set, `OrgDocument/orgModel/navigator-figure-set.js`, and a figure sheet for the owner to review.

## How the orgModel Becomes a Scene

| Navigator | orgModel |
|---|---|
| Scene | One model's collaboration diagram, played message by message |
| Figure | A participant, drawn by stereotype and role: `person` (an actor who is a person), `team` (an actor that is the parent process calling down), `boundary`, `control` and `entity`. What each looks like comes from the organization's figure set |
| Step | One message, with its sender, receiver and caption |
| Item | An entity message: `Read X` is an input coming from X; `Write X`, `Update X` and `Create X` are deliverables going into X. Each item is drawn with its entity's icon |
| Level change | Stepping into a decomposed control plays its sub-model's scene; stepping back returns to the parent |

The models are read as they are; the navigator never changes them.

## Figure Sets

The figures and item icons are not fixed by this skill. Each organization gets its own set, designed from its context and model and kept with its org model, so a parcel depot sees couriers, a loading dock and parcels, and an office sees desks and documents. The contract, the file format and the design steps are in [references/figure-set.md](references/figure-set.md).

| File | Holds |
|---|---|
| [assets/figure-core.js](assets/figure-core.js) | What every organization shares: drawing helpers, colour tokens (light and dark), the badges an item travels in (an input in a circle, a deliverable in a square with a + tab, what a reply carries in a dashed square, so shape and not only colour tells them apart), request and reply tokens, the **new** badge and the step-inside sign. `load(set)` checks a set and returns its drawing functions |
| [assets/default-figure-set.js](assets/default-figure-set.js) | The neutral default set: plain figures with no organization's context, used until the organization has its own |
| `OrgDocument/orgModel/navigator-figure-set.js` | The organization's own set: five figures, its item icons, an icon for each entity of the model, optional rules and colour overrides |
| [assets/figure-sheet.html](assets/figure-sheet.html) | The figure sheet template |

## Workflow

### 1. Design or update the organization's figure set

When `OrgDocument/orgModel/navigator-figure-set.js` does not exist, or the owner asks for figures that fit the organization, design a set following [references/figure-set.md](references/figure-set.md): read the organization's models, choose one setting that fits its work, draw the five figures and the item icons, and list every entity. Then check it:

```bash
python3 .github/skills/edps-process-navigator/scripts/check_figures.py \
    OrgDocument/orgModel/navigator-figure-set.js --orgmodel OrgDocument/orgModel --strict
```

| Option | Meaning |
|---|---|
| `SET` | The figure set file. Without it, the neutral default is checked |
| `--orgmodel DIR` | Also report how each entity in the model gets its icon: listed, by a rule, or the default |
| `--strict` | Exit 1 when an entity in the model is not listed in `entityIcons` |

Exit status 0 means the set meets the contract; 1 lists each problem as `ERROR ...`; 2 means Node.js is missing.

After the model changes, run the same check: each entity reported as `WARNING not listed in entityIcons` needs an entry, and a new kind of thing may need a new icon.

### 2. Show the owner the figure sheet

```bash
python3 .github/skills/edps-process-navigator/scripts/build_figure_sheet.py \
    --figures OrgDocument/orgModel/navigator-figure-set.js --orgmodel OrgDocument/orgModel --out "<folder>/figure-sheet.html"
```

The sheet shows each figure at full size and at 80 % (the size for scenes of 12 to 17 participants), each item icon as input, deliverable and carried item, the shared marks, and every entity with its icon and how it was chosen. A set that breaks the contract is refused. Change the set until the owner accepts it.

### 3. Build the scene data

```bash
python3 .github/skills/edps-process-navigator/scripts/build_scene_data.py --out "<folder>/scene-data.json"
```

| Option | Default | Meaning |
|---|---|---|
| `--orgmodel DIR` | `OrgDocument/orgModel` | orgModel folder |
| `--repo-root DIR` | two levels above `--orgmodel` | Paths in the output are relative to it |
| `--out FILE` | print to stdout | File to write. It is not rewritten when only `generated_at` would change |
| `--check` | off | Write nothing. Exit 1 when `--out` is missing or out of date |

Every process in `hierarchy-index.json` and every model the index lists under it becomes a scene, so a new process needs no change here. Participants are read with `edps-hierarchy-management`'s parser; messages keep their caption, arrow (`request`, `reply` or `async`) and the `alt`/`opt`/`loop`/`par`/`critical`/`break` block and branch they sit in. `%% Decomposition:` lines link each decomposed participant to its sub-scene and back.

Each participant gets its figure: an actor is a `person`, or a `team` when it is the participant the model above decomposes into this one. Each entity gets its class (`domain_class` in `hierarchy-metadata.json`, else its id). Each step gets the items it moves:

| Message | Item |
|---|---|
| To an entity, caption starting with an input verb (Read, Run, Check, Explore, Review, ...) | `in`: an input from that entity |
| To an entity, caption starting with a deliverable verb (Write, Update, Create, Record, Store, Save, Add, ...) | `out`: a deliverable into that entity |
| A reply | `carry`: each entity written since the reply's request, with the step that wrote it |

The verb lists are general English defaults. When the organization's diagrams use other verbs, add them (or move a default to the other list, or replace the defaults) in `OrgDocument/orgModel/navigator-settings.json`; the format is in [Verbs and Settings](references/scene-data-format.md#verbs-and-settings). An invalid settings file stops the build with `ERROR`.

The builder validates its result with `scene_format.py` and exits 1 if it breaks the format.

Each problem is printed as `WARNING ...` and kept in `warnings`; nothing is dropped silently:

| Warning | Meaning |
|---|---|
| `no sequence diagram; the scene is empty` | The model's `collaboration.md` has no diagram yet |
| `names X, not declared as a participant; the message is not played` | Declare X, or fix the message |
| `has no caption` | A message line with no text after `:` |
| `note is not played` / `could not be read` | A line the navigator does not play |
| `which the index does not list; no sub-scene` | A decomposition link to a folder the index does not have; refresh the index |
| `no participant of the model above decomposes into it` | A sub-model with no `%% Decomposition:` line above it |
| `goes to entity X but 'verb' is neither an input nor a deliverable verb` | The step is shown with its caption and no item; add the verb to `navigator-settings.json`, or reword the caption |
| `reply ... has no request ... before it` | A reply that answers no earlier request; it carries no items |

Check a file with `python3 .github/skills/edps-process-navigator/scripts/scene_format.py "<folder>/scene-data.json"`.

### 4. Build the page

```bash
python3 .github/skills/edps-process-navigator/scripts/build_navigator_page.py --refresh --out "<folder>/process-navigator.html"
```

This writes one page of every process. The per-level pages, one navigator per model level, are built by `edps-model-navigation` from this skill's page and [level scene data](references/level-scene-format.md).

| Option | Default | Meaning |
|---|---|---|
| `--out FILE` | required | HTML file to write; never inside the orgModel |
| `--orgmodel DIR` | `OrgDocument/orgModel` | orgModel folder to build the scene data from |
| `--refresh` | off | First run `edps-hierarchy-management`'s `build_metadata.py --index`, so one command brings the page up to date after an orgModel edit. Cannot be combined with `--data` |
| `--data FILE` | build from the orgModel | Embed an existing scene data file |
| `--figures FILE` | `OrgDocument/orgModel/navigator-figure-set.js`, else the neutral default | Figure set to embed |
| `--repo-root DIR` | two levels above `--orgmodel` | Paths in the data are relative to it |
| `--map HREF` | `org-model-map.html` when it exists beside `--out` | The Org Model Map page, relative to this page, for **Show on the map**. `--no-map` leaves the link out |

The scene data is checked with `scene_format.py` and the figure set with `check_figures.py` before they are embedded; if either is invalid, or the refresh fails, nothing is written and the exit code is 1. Without Node.js the figure set is embedded unchecked, with a warning.

The page is assembled from [assets/navigator-page.html](assets/navigator-page.html), [assets/figure-core.js](assets/figure-core.js), the figure set, [assets/navigator-stage.js](assets/navigator-stage.js) and [assets/navigator-page.js](assets/navigator-page.js). It applies the figure set's colour tokens, lists every process in a picker, shows the path from the process to the current scene, and draws the scene on the stage:

- **Lanes** in declaration order, all the same width (at most 120 units); participants outside every box stand in the open, each box is a room with its name on a sign, and rooms stand side by side.
- **Figures** from the figure set, scaled to the lane so no two overlap (down to 60 %; below that the stage grows wider and scrolls). Names wrap to two lines; in crowded scenes alternate names sit lower.
- Each figure can take keyboard focus and has a text alternative ("Domain Analysis, the parent process"); a decomposed participant carries a **Step inside** sign that opens its sub-scene.
- A model with no diagram shows "This model has no flow yet".

The scene is played step by step ([assets/navigator-play.js](assets/navigator-play.js) decides the frames):

- **Next**, **Back** and **↺ Restart**, the arrow keys and Home, and one dot per frame (a dot opens it). Back shows exactly what was shown before.
- **▶ Play** (or Space) plays the scene by itself at ½×, 1× or 2×: each frame stays long enough to read its caption, a choice takes its highlighted card, and the scene stops at its last step. **❚❚ Pause**, or any Next, Back, dot or card, stops on the current step, from which stepping goes on.
- Going forward, the item rides its arrow from the sender to the top of the arc, where it rests. With the system's reduced-motion setting, items appear there without travelling.
- At each step the two participants stand in a spotlight and the rest fade; an arched arrow shows where the item travels (out of the entity on an input), with the item's badge on it; the caption gives the message, a plain sentence ("Entity Alignment takes this from Org Model") and the item (**Input** or **Deliverable**, or what a reply carries). An entity that has received a deliverable keeps a **new** badge.
- An `alt` pauses on one card per branch, and an `opt` (or `break`) on **play it** or **Skip**; Next takes the highlighted card (the last branch of an `alt`, playing an `opt`), and clicking another card plays that instead. A `loop` plays once with a "⟳ Repeats" badge; `par` and `critical` play every branch in turn. A reply carries only what was written on the path played.

Moving between levels:

- The **process picker** opens any process's top scene; from there every scene is reached by its participant's **Step inside** sign.
- **↑ Back to parent** and each name in the **breadcrumb** (the path from the process to the current scene) return to a scene above **at the step, and with the choices, it was left at**.
- Tabs give the rest of the model: **Flow** (its `process.md`) and **Domain model** (its `domain-model.md`), rendered from the Markdown carried in the scene data with a link to the source file, and **Sub-processes** (each decomposed participant, whose ▶ plays its scene, and the model it is part of). Each tab links to the others; a link in a document to another model's file opens that model in the navigator, and any other link opens the file. Mermaid diagrams are shown as their source, since the page carries no diagram renderer ([assets/navigator-docs.js](assets/navigator-docs.js)).
- The address names the scene: `process-navigator.html#scene=01/03` opens model `01/03` (its folder relative to the orgModel), and the address follows as the viewer moves. **Show on the map** opens the Org Model Map on the same model (`org-model-map.html#model=01/03`); the map's **▶ Play in the navigator** comes back. Build both pages into the same folder (the default, `OrgDocument/orgModel/`) so the links work; each page links to the other only when the other's file is there at build time, so after building the navigator for the first time, rebuild the map.
- Entities whose class is organization master data (the organization's `domain-model.md`, Owner `Organization`) carry a **shared** tag, and the caption names them "(shared)".

### 5. Gate

```bash
python3 .github/skills/edps-workflow-orchestrator/scripts/run_gate.py edps-process-navigator \
    --project "OrgDocument/projects/[NN] - [Project Name]"
```

The gate checks the project's `artifacts/` for a `scene-data.json` in format 1.3 with every top-level section (and processes, scenes and sources not empty), and a `process-navigator.html` that embeds its scene data, figure set and scripts and loads nothing from elsewhere. Build both there:

```bash
python3 .github/skills/edps-process-navigator/scripts/build_scene_data.py --out "<project>/artifacts/<folder>/scene-data.json"
python3 .github/skills/edps-process-navigator/scripts/build_navigator_page.py --out "<project>/artifacts/<folder>/process-navigator.html"
```

## Quality Checks

- `scene_format.py` reports the scene data valid, and every warning the builder prints is read: nothing it cannot read is dropped silently.
- `check_figures.py --orgmodel --strict` passes for the organization's figure set: every entity in the model has its own icon.
- The page opens from disk, lists every process, and every scene can be reached by stepping inside from its process.
- The gate passes on the project (`run_gate.py edps-process-navigator`).
- After any orgModel change, the page and the map are rebuilt (`edps-orgmodel-update` does this in its refresh step).

## Tests

Every test builds its own small orgModel in a temporary folder, so none depends on the repository's orgModel. `edps-integration-testing`'s `run_suite.py` runs them all.

| File | Checks |
|---|---|
| `test_scene_data.py` | Scene data: scenes from the index, participants, steps, blocks, sub-scene links, figures, items, verbs and settings, documents, warnings, and the validator |
| `test_figures.py` | Figure core, the neutral default set, `check_figures.py` and the figure sheet |
| `test_navigator_stage.py` | Stage layout (no overlap from 1 to 31 participants, rooms, scaling) and drawing (text alternatives, focus, shared tags) |
| `test_navigator_play.py` | Frames and choices, what each frame shows, travel and timing |
| `test_navigator_docs.py` | Markdown, links into the navigator and to files, the model tabs |
| `test_navigator_page.py` | The page builder: embedding, no network reference, figure set, repository root, map link, refusals |
| `test_navigator_browser.py` | The built page in a headless Chrome or Chromium: picker, stepping, choices, step inside and back, play to the end, reduced motion, address and tabs. Skips when no browser is found; set `NAVIGATOR_BROWSER` to choose one |

The JavaScript tests run under Node.js and skip when `node` is not installed.

## Integration

**Upstream**: `edps-hierarchy-management` (metadata and index), `edps-diagram-generatecollaboration`, `edps-orgmodel-update` and `edps-documentation-automation` (they write the diagrams and domain models it reads). `edps-orgmodel-update` rebuilds the page in its metadata refresh step, after the map.

**Related**: `edps-org-model-map` — the map is the overview, the navigator the story; each page links to the other.
