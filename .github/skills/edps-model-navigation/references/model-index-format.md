# Model Index Format 1.0

**Status**: Normative for `scripts/shared_files.py`
**Last Updated**: 2026-12-25

`shared/model-index.js` lists every model of the orgModel, so a level's pages can name and link to other levels without carrying their names. It is a classic script that assigns the index to `window.ModelNavigation.index`.

```js
(window.ModelNavigation = window.ModelNavigation || {}).index = {
 "format": "model-navigation-index",
 "format_version": "1.0",
 "models": [
  {"folder": "", "id": "organisation", "name": "Organisation", "level": 0, "parent": null, "children": ["01"]},
  {"folder": "01", "id": "order-process", "name": "Order Process", "level": 1, "parent": "", "children": ["01/01"]}
 ]
};
```

| Field | Type | Meaning |
|---|---|---|
| `folder` | string | The model's folder relative to the orgModel; `""` for the organization level. Its pages are in the same folder of Model navigation |
| `id` | string | The model id of the map data |
| `name` | string | Display name, from the model's `main.md` heading via the orgModel index |
| `level` | integer | 0 for the organization, 1 for a process, deeper models below |
| `parent` | string \| null | The parent's folder; null for the organization |
| `children` | array of string | The sub-models' folders, in diagram order |

`models` is sorted by folder, numbers compared as numbers. The index changes when a model is added, renamed, removed or moved, and only then.
