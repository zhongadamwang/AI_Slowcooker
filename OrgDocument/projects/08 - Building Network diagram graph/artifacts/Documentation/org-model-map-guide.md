# Org Model Map — User and Maintainer Guide

**Project**: PRJ-08
**Task**: T16
**Last Updated**: 2026-12-13

The Org Model Map is a single web page that shows the organisation's models: how they nest, which business entities each one holds, and how those entities relate across boundaries. This guide has two parts: [Using the map](#using-the-map) for anyone exploring it, and [Keeping the map up to date](#keeping-the-map-up-to-date) for whoever maintains it.

---

## Using the Map

### Opening it

Open `org-model-map.html` in any web browser by double-clicking it. It needs no internet connection, server or sign-in. Everything the map shows is inside that one file.

The page opens on the **Organisation**, one large bubble with every process inside it.

### What you see

| On screen | What it means |
|---|---|
| **Model tree** (left) | Every model, with the Organisation at the top, processes under it, and smaller models indented beneath the model they belong to. The badge (`L0`, `L1`, …) is the model's level; the number is how many business entities it holds |
| **Bubble** (right) | A model. The focused one is large, in the middle |
| **Coloured rounded boxes** inside a bubble | The boundaries of that model: the areas that own part of the work |
| **White pills** inside a box | Business entities: the things the model keeps and works with, such as an order or a report |
| **Small bubbles** inside a box | Smaller models that belong to this one |
| **Small rings** around the focused bubble | The models next to it: the one it belongs to (at the top), its neighbours, and any model one of its entities is related to. Their names are underneath |
| **Grey lines** | Relationships between entities. A thicker line stands for several relationships |
| **Dashed grey chips** | A related thing that is not yet an entity anywhere on the map |
| **Level tabs** (top right) | Show every model at one level side by side |

### Selecting models

- **Click a model**, whether a bubble, a small bubble, a ring or a row in the tree. It moves to the middle and grows, and the tree highlights the same model. The tree and the map always show the same selection.
- **Click a level tab** to see every model at that level. Click one of them to focus it.
- **Press Esc** to clear what you selected. Press it again to go back to the level overview.

### Selecting entities

Click a white pill. It is outlined, and a card at the bottom right lists:

- its **properties**, each with its kind in small grey text (for example *status* — Order Status);
- its **relationships**, in words (for example *Order Store — fulfilled by → Shipment*).

"No properties recorded yet" means the model does not describe that entity yet.

### Following links across boundaries

Click a line.

- If it joins entities in **different boxes**, both boxes get a bold pink outline, so you can see which boundaries the relationship crosses. The card lists every relationship the line stands for.
- If it joins entities in **the same box**, only the line is highlighted, and the card says they share that boundary.
- If it goes to a **ring**, the ring is outlined and the card names the boundary and model at the other end. Click the ring to go there.
- A **dashed chip**'s card says which entity it relates to and that it is not yet an entity on the map.

Click empty space or press Esc to clear the selection.

### What the map leaves out on purpose

The map shows names, boundaries, properties and relationships only. It does not show the people and systems that take part in the work, the order of steps, technical notation, file names or IDs. Those are in the model documents themselves (`OrgDocument/orgModel`).

---

## Keeping the Map Up to Date

The page is a snapshot of `OrgDocument/orgModel` at the moment it was built. After anyone edits the orgModel, rebuild it.

### What you need

- The repository, checked out.
- Python 3.9 or later. Nothing else is needed to build the page. Node.js is used only by the tests.

### The update step

Run this from the repository root after any orgModel edit:

```bash
python3 .github/skills/edps-org-model-map/scripts/build_map_page.py --refresh \
    --out OrgDocument/orgModel/org-model-map.html
```

It does two things, in order:

1. **Refreshes the hierarchy metadata**: every process's `hierarchy-metadata.json` and `hierarchy-index.md`, and the orgModel's `hierarchy-index.json` and `hierarchy-index.md` (the `hierarchy-management` skill's build/refresh). These files record the models, boundaries and entities found in each `collaboration.md`.
2. **Builds the page** from the refreshed files and each model's `domain-model.md`, then writes the single HTML file.

It ends with `WROTE <file>`. Open the file to check your change. Commit the refreshed metadata files together with your orgModel edit and the page.

The page lives beside the models it shows, at `OrgDocument/orgModel/org-model-map.html` (since 2026-12-14). The pages in this project's `artifacts/Testing` are dated test evidence and are not kept up to date. To build somewhere else, change `--out`. To build from another orgModel folder, add `--orgmodel <folder>`.

### What the map reads

| To change on the map | Edit in the model folder |
|---|---|
| A model's name | The heading of its `main.md` (`# 02 - Order Handling` gives "Order Handling") |
| Boundaries | `box … end` blocks in its `collaboration.md` |
| Business entities | Participants with `"type": "entity"` in its `collaboration.md` (inside the box they belong to) |
| An entity's properties | Attributes of the class with the **same name as the participant** in its `domain-model.md`, or in a parent model's |
| Relationships | Relationships between those classes in a `domain-model.md` class diagram |

### Reading the output

| Output | Meaning | What to do |
|---|---|---|
| `WARN … skipped template placeholder participant` | A template participant left in a diagram | Nothing, or remove the placeholder |
| `WARNING <entity>: no domain-model class named 'X'` | The entity has no class with its name, so it shows "No properties recorded yet" | Add class `X` to the domain model, or rename the participant to match an existing class |
| `WARNING … could not read class-diagram line` | A class-diagram line the builder does not understand | Fix the line |
| `REFRESH FAILED` | The metadata could not be refreshed (for example an invalid diagram, or folders still using the old naming). **No page was written** | Fix the errors printed above it, then run the step again. Old folder names are converted with the `migration-tools` skill |
| `INVALID …` | The map data broke the format. No page was written | Report it; this points to a builder fault |

Warnings do not stop the build; the page is still written.

### Other pages

| Page | Command (from the repository root) |
|---|---|
| eService Express test models | `build_map_page.py --refresh --orgmodel "OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel" --out "…/artifacts/Testing/org-model-map-test.html"` |
| Invented sample data | `build_map_page.py --data "…/artifacts/Sample Data/sample-map-data.json" --out "…/artifacts/Testing/org-model-map-sample.html"` (no refresh: it does not come from an orgModel) |

### Checking the code

```bash
python3 -m unittest discover -s .github/skills/edps-org-model-map/scripts -p "test_*.py"
```

The page's layout code is in `.github/skills/edps-org-model-map/assets/` (`map-scene.js` for layout, `map-page.js` for drawing). The map data format is described in the skill's [map-data-format reference](../../../../../.github/skills/edps-org-model-map/references/map-data-format.md), and the design in [map-design.md](map-design.md).
