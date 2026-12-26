# Rebuild Cost — Per-Level Pages against the Single Pages

**Project**: PRJ-13 Split map and navigator to depth
**Task**: [T13](../../tasks/T13-measure-the-cost.md)
**Date**: 2026-12-25
**Measured by**: [measure_rebuild.py](measure_rebuild.py); raw results in [rebuild-cost.json](rebuild-cost.json)

## Method

For each orgModel, in a copy kept in its own git repository, both approaches are built once and committed:

- **Single pages**: `edps-org-model-map`'s `build_map_page.py` and `edps-process-navigator`'s `build_navigator_page.py`, one map and one navigator for the whole orgModel (the approach before this project).
- **Per level**: `edps-model-navigation`'s `build_navigation.py`, the Model navigation folder.

Then one leaf model's diagram gets one changed message and one new entity, the metadata is refreshed, and the pages are rebuilt. Recorded for that rebuild: time (median of 3 runs), files and bytes written, and the git diff of the pages. Three orgModels: this repository's (14 models) and two generated ones of 10 processes with 3 controls per model, 4 and 5 levels deep (400 and 1,210 models). Times are on one Apple Silicon machine and include starting Python.

## Results: One Leaf Model Changed

| orgModel | Approach | Rebuild | Files written | Bytes written | Git diff |
|---|---|---|---|---|---|
| This orgModel, 14 models | single pages | 0.100 s | 2 | 399,550 | 6 lines, 536,230 bytes |
| | **per level** | **0.066 s** | 2 | **36,471** | 36 lines, **3,205 bytes** |
| Generated, 400 models | single pages | 0.316 s | 2 | 3,164,679 | 6 lines, 6,076,796 bytes |
| | **per level** | **0.114 s** | 2 | **12,198** | 42 lines, **3,055 bytes** |
| Generated, 1,210 models | single pages | 0.991 s | 2 | 9,825,797 | 6 lines, 19,399,026 bytes |
| | **per level** | **0.292 s** | 2 | **12,621** | 42 lines, **3,121 bytes** |

The per-level build writes the changed level's `level-data.js` and `build-state.json`; no page file changes. The single pages rewrite both pages whole, and their data sits on one line of each, so their diff is few lines but the whole size.

## Against the Goals' KPIs

| KPI | Target | Measured | Met |
|---|---|---|---|
| Pages rewritten after a change to one leaf model | Only that model's map and navigator (2 files) | Only that level's data file (and the build state); its two page files are unchanged | Yes, better than the target |
| Build time after a change to one model, large organization | Rises with the pages affected, not with the number of models | 0.07, 0.11, 0.29 s for 14, 400, 1,210 models, against 0.10, 0.32, 0.99 s: 3.4× faster at 1,210 models, growing far more slowly. It still grows: every input file is hashed, and every level of the changed process is rebuilt in memory (written only if changed) | Mostly: far less growth, but not none |
| Size of the version-control change after a small model change | Smaller than rewriting both root pages | About 3 KB at every size, against 0.5, 6.1 and 19.4 MB | Yes |
| Assisted refresh time | One build command, reporting the pages it rewrote | One command instead of two (`edps-orgmodel-update` names it), and about half the output to read (224–238 against 423–526 characters) | Yes |

## Found and Fixed While Measuring

- **Relationship ids depended on which processes were read.** A relationship of the organization's domain model is repeated once per process, and its copies were numbered across all processes read. A build that read one process numbered them differently from a full build, so every level showing such a relationship changed for nothing: five level files for one leaf change in this orgModel. The ids now name their process (`…@<process key>`); a new test checks that an incremental build ends with the same files as a full build.
- **Cutting a level read the whole document each time.** `level_data` rebuilt its lookups for every level. The document is now indexed once, which brought the first build of 1,210 models from 3.8 s to 2.2 s.
- **The build scanned the whole folder on every run.** Removing stale levels now looks only inside the processes read, and hashing uses plain file walking. With the index, the rebuild at 1,210 models went from 0.62 s to 0.29 s.

## What Costs More

| orgModel | Approach | First build | Files | Total size |
|---|---|---|---|---|
| This orgModel, 14 models | single pages | 0.105 s | 2 | 0.40 MB |
| | per level | 0.062 s | 56 | 0.80 MB |
| Generated, 1,210 models | single pages | 0.896 s | 2 | 9.8 MB |
| | per level | 2.162 s | 3,644 | 34.1 MB |

The per-level folder is larger in total, because each level carries its own two page files (the page templates, with their styles) and its scene's documents. It is written once and then changes only where models change. Moving the page styles into `shared/` would shrink each page file; it is left as an option, since the pages change only when the skills change.
