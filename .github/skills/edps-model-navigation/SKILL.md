---
name: edps-model-navigation
description: Build the Model navigation folder - an Org Model Map page and a Process Navigator page for every model level of OrgDocument/orgModel, written into OrgDocument/Model navigation in folders that mirror the model folders, each page showing only its own level and linking to its parent, children and siblings, so a change to one model rebuilds only the pages it affects. Writes the shared page scripts, the organization's figure set and a model index once into shared/, one level-data file per level, and never writes into the orgModel. Pages open from disk with no server, and browsing can start at any level. Use when the user wants the map and navigator built or refreshed per level after orgModel edits, wants to know which pages a change rewrote, or wants to browse the org model from a particular level.
license: MIT
metadata:
  version: 0.1.0
  last-updated: "2026-12-25"
---

# Model Navigation

Build the org model's map and navigator one level at a time. Every model folder of the orgModel gets its own map page and navigator page in `OrgDocument/Model navigation`, in a folder with the same number, and the organization level's pages sit at its root. Each page draws only its level and links up, down and across, so a viewer can open any level and browse from there, and a change to one model rewrites only that level's files.

> **Status**: early. The shared files are written by `scripts/shared_files.py`; the level data comes from `edps-org-model-map` (`level_data.py`) and `edps-process-navigator` (`level_scenes.py`). The build command, the page shells and the fingerprints that decide what to rebuild follow in later versions.

## Inputs

- `OrgDocument/orgModel/hierarchy-index.json` and each process's `hierarchy-metadata.json`, written by `edps-hierarchy-management`.
- Each model's `collaboration.md`, `domain-model.md` and `process.md`, and the organization's `domain-model.md`.
- The organization's figure set, `OrgDocument/orgModel/navigator-figure-set.js` (the neutral set of `edps-process-navigator` when absent), and its verb settings, `navigator-settings.json`.

## Outputs

```
OrgDocument/Model navigation/
├── shared/                    page scripts, figure set, model-index.js
├── org-model-map.html         organization level
├── process-navigator.html
├── level-data.js
└── 01/ …                      the same three files for every model folder, all the way down
```

## Shared Files

`shared/` holds what every page loads, as classic scripts so pages opened from `file://` can load them:

| File | From |
|---|---|
| `map-scene.js`, `map-page.js` | `edps-org-model-map` assets |
| `figure-core.js`, `navigator-stage.js`, `navigator-play.js`, `navigator-docs.js`, `navigator-page.js` | `edps-process-navigator` assets |
| `navigator-figure-set.js` | the orgModel's figure set, copied (the orgModel is only read) |
| `model-index.js` | every model's folder, id, name, level, parent and children ([format](references/model-index-format.md)) |

A file is written only when its content changed, and files no longer produced are removed. Pages take other models' names from the model index, so renaming a model rewrites the index and that model's own data, not the pages below it.

## Tests

```bash
python3 -m unittest discover -s .github/skills/edps-model-navigation/scripts -p "test_*.py"
```

The browser test loads the shared scripts from `file://` in a headless Chrome or Chromium and skips when none is found; set `NAVIGATOR_BROWSER` to choose one.

## Integration

**Upstream**: `edps-hierarchy-management` (metadata and index), `edps-org-model-map` (level data, map page scripts), `edps-process-navigator` (level scene data, navigator page scripts, figure sets)

**Related**: `edps-orgmodel-update` runs the build after an orgModel change.
