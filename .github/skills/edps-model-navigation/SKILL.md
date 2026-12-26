---
name: edps-model-navigation
description: Build the Model navigation folder - an Org Model Map page and a Process Navigator page for every model level of OrgDocument/orgModel, written into OrgDocument/Model navigation in folders that mirror the model folders, each page showing only its own level and linking to its parent, children and siblings, so a change to one model rebuilds only the pages it affects. Writes the shared page scripts, the organization's figure set and a model index once into shared/, one level-data file per level, and never writes into the orgModel. Pages open from disk with no server, and browsing can start at any level. Use when the user wants the map and navigator built or refreshed per level after orgModel edits, wants to know which pages a change rewrote, or wants to browse the org model from a particular level.
license: MIT
metadata:
  version: 0.5.0
  last-updated: "2026-12-25"
---

# Model Navigation

Build the org model's map and navigator one level at a time. Every model folder of the orgModel gets its own map page and navigator page in `OrgDocument/Model navigation`, in a folder with the same number, and the organization level's pages sit at its root. Each page draws only its level and links up, down and across, so a viewer can open any level and browse from there, and a change to one model rewrites only that level's files.

> **Status**: the build writes the level data, the shared files and each level's two pages (`edps-org-model-map`'s and `edps-process-navigator`'s level shells). `edps-orgmodel-update` runs the build after an orgModel change.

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

## Build

```bash
python3 .github/skills/edps-model-navigation/scripts/build_navigation.py --refresh
```

| Option | Default | Meaning |
|---|---|---|
| `--orgmodel DIR` | `OrgDocument/orgModel` | orgModel folder |
| `--out DIR` | `Model navigation` beside the orgModel | The folder to build |
| `--refresh` | off | First refresh the hierarchy metadata and the orgModel index (`edps-hierarchy-management`) |
| `--folder F` | none | Rebuild level `F` (`01/05`; `.` for the organization level) whatever its inputs; repeatable |
| `--quiet` | off | Print only the summary |

It prints `WROTE` and `REMOVED` for every file it changed, then a summary such as `1 files written, 0 removed; 4 levels built from 1 processes read, 2 unchanged`.

### What a change rebuilds

- **Which processes are read.** Each process's inputs (every `.md` and `.json` under its folder) are hashed and the hashes kept in `build-state.json`. A process whose hash is unchanged is not read at all. A change to the organization's inputs (the processes and models the orgModel index lists, the organization's `domain-model.md`, `navigator-settings.json`) or to the builder's scripts reads every process.
- **Which files are written.** Every level of a process read is rebuilt, but its `level-data.js` is written only when its text changed; the level data has no timestamp, so this is exact. A change inside one model therefore rewrites that level's file only; a change to where a class is defined rewrites its home only.
- **What is removed.** The files of levels whose model no longer exists, then empty folders.
- **What is never written**: anything under the orgModel.

| Change | Files rewritten |
|---|---|
| A message, participant or box in one model | that level's `level-data.js` |
| A class's members at its home | the home level's `level-data.js` |
| Renaming a model | `shared/model-index.js` and that level's `level-data.js` (not the levels below) |
| Adding or removing a model | the index, the parent's `level-data.js`, and the new level's files (or their removal) |

## Links from Model Folders

Each model folder's `main.md` links to its level's pages with a **Browse** line under its heading, and the orgModel's `hierarchy-index.md` links to the organization level's ([rules](../edps-hierarchy-management/references/navigation.md#7e-links-to-the-model-navigation-pages)). The skills that create model folders write the line; for folders made before, or by hand:

```bash
python3 .github/skills/edps-model-navigation/scripts/model_links.py          # list folders without the line (exit 1 if any)
python3 .github/skills/edps-model-navigation/scripts/model_links.py --add    # add it, once
```

`--add` is the only command of this skill that writes into the orgModel, and only that one line; the build never does. The links resolve once the build has written the pages, so a link checker skips links into `Model navigation/` before then.

## Shared Files

`shared/` holds what every page loads, as classic scripts so pages opened from `file://` can load them:

| File | From |
|---|---|
| `map-scene.js`, `map-page.js` | `edps-org-model-map` assets |
| `figure-core.js`, `navigator-stage.js`, `navigator-play.js`, `navigator-docs.js`, `navigator-page.js` | `edps-process-navigator` assets |
| `navigator-figure-set.js` | the orgModel's figure set, copied (the orgModel is only read) |
| `model-index.js` | every model's folder, id, name, level, parent and children ([format](references/model-index-format.md)) |

A file is written only when its content changed, and files no longer produced are removed. Pages take other models' names from the model index, so renaming a model rewrites the index and that model's own data, not the pages below it.

**Opening a level page from disk in Safari.** Safari lets a page opened from `file://` load files only from its own folder and the folders below it. A level page loads `shared/` from above its folder, so opened directly in Safari (for example by double-clicking it) it shows an empty page. Browsing down from the root page works, as does opening a level page directly in Chrome, Edge or Firefox, or in Safari with Develop → Developer Settings → "Disable local file restrictions" turned on.

## Tests

```bash
python3 -m unittest discover -s .github/skills/edps-model-navigation/scripts -p "test_*.py"
```

The browser test loads the shared scripts from `file://` in a headless Chrome or Chromium and skips when none is found; set `NAVIGATOR_BROWSER` to choose one.

## Integration

**Upstream**: `edps-hierarchy-management` (metadata and index), `edps-org-model-map` (level data, map page scripts), `edps-process-navigator` (level scene data, navigator page scripts, figure sets)

**Related**: `edps-orgmodel-update` runs the build after an orgModel change.
