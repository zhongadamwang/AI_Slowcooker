# Process Navigator — Level Scene Format 2.0

**Status**: Normative for `scripts/level_scenes.py` and `scene_format.validate_level`
**Last Updated**: 2026-12-25

The navigator can be built one model level at a time: one page per model folder, each playing only that level's scene. A level's page reads its **level scene data**, cut from the whole scene data ([scene data format 1.3](scene-data-format.md)) by [`scripts/level_scenes.py`](../scripts/level_scenes.py). Names of other levels are not in it: the page takes them from the model index built beside the pages. A level's data therefore changes only when that level's own model changes.

A **level** is a model folder relative to the orgModel (`"01"`, `"01/05"`), or `""` for the organization level.

## Top Level

| Field | Type | Meaning |
|---|---|---|
| `format` | `"process-navigator-level"` | Identifies the document |
| `format_version` | `"2.0"` | This specification's version |
| `folder` | string | The level's folder; `""` for the organization |
| `scene` | Scene \| null | The level's scene (1.3 Scene); null for the organization level |
| `processes` | array of `{id, name}` | The organization level only: the processes to start from, in index order; empty on every other level |
| `shared` | array of string | The organization master-data classes this scene's entities use, sorted; the page tags their figures as shared by the whole organization |
| `warnings` | array of string | The whole build's warnings about this level's files |

There is no timestamp and no `sources`: building an unchanged level gives identical text, which lets a build compare a level's inputs with what it last wrote. The verb lists are used while building and are not repeated in each level.

## Links to Other Levels

The scene is the 1.3 Scene, whose links now point to other levels' pages:

- A participant's `sub_scene` is the folder of the child level it opens. The page opens that level's navigator.
- The scene's `parent` (`{scene, participant}`) names the parent level's folder and the participant that decomposes into this level. The page's Up returns there.
- A document link to another model's `process.md`, `domain-model.md` or `collaboration.md` opens that level's page.

## Why `shared` Is Per Level

The whole format lists every master-data class in `organization.classes`. A level lists only those its own scene uses, so adding or removing a master-data class rewrites only the levels whose scenes use it.

## Checks (`validate_level`)

- Every top-level field is present with the right type; `format` and `format_version` match.
- The organization level has no scene and lists its processes; every other level has a scene whose `id` is its folder and lists no processes.
- `shared` is sorted and names only classes this scene's entities use.
- The scene gets every check of the 1.3 format (participants, figures, boxes, blocks, steps, items) except those that follow links to other levels: its sub-scenes and its parent are other levels' data.

## Building

```bash
python3 .github/skills/edps-process-navigator/scripts/level_scenes.py 01/05     # print one level's data
python3 .github/skills/edps-process-navigator/scripts/level_scenes.py ""        # the organization level
```

`level_scenes.levels(orgmodel_dir)` returns every level's data at once, for a build that writes the pages.
