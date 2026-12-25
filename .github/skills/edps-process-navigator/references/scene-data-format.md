# Process Navigator — Scene Data Format 1.3

**Status**: Normative for `build_scene_data.py` and `scene_format.py`
**Versions**: 1.0 scenes, steps and blocks; 1.1 adds each participant's figure and class and each step's items; 1.2 adds the verb lists and the organization's settings; 1.3 adds each scene's flow and domain model documents
**Last Updated**: 2026-12-24

The navigator page reads one JSON document, the **scene data**. The builder ([`scripts/build_scene_data.py`](../scripts/build_scene_data.py)) writes it from the orgModel, [`scripts/scene_format.py`](../scripts/scene_format.py) checks it, and the page never reads orgModel files itself.

| Navigator term | orgModel source |
|---|---|
| Process | An entry of `processes` in `hierarchy-index.json` |
| Scene | One model's `collaboration.md`: the process folder itself, or a sub-model the index lists under it |
| Participant | A `participant` or `actor` line, with its stereotype, read by `edps-hierarchy-management`'s parser |
| Box | A `box ... end` block |
| Step | A message line, in written order |
| Block | An `alt`, `opt`, `loop`, `par`, `critical` or `break` block; `else`, `and` and `option` start its further branches |
| Sub-scene | A `%% Decomposition: <participant> → <folder>/collaboration.md` line in the model above |
| Figure | The participant's stereotype; an actor is a `person`, or a `team` when it is the participant the model above decomposes into this one (the parent process calling down) |
| Item | A message to an entity whose caption starts with an input verb (an input from it) or a deliverable verb (a deliverable into it); a reply carries what was written since its request. See [Verbs and Settings](#verbs-and-settings) |
| Class | An entity's `domain_class` in `hierarchy-metadata.json`, else its participant id |

## Top Level

| Field | Type | Meaning |
|---|---|---|
| `format` | string | Always `"process-navigator-scenes"` |
| `format_version` | string | `"1.3"` |
| `generated_at` | string | UTC time of the build, `YYYY-MM-DDTHH:MM:SSZ`; the only field that changes when the orgModel has not |
| `sources` | array | `{kind, path}` for each file read: `index`, `collaboration`, `process`, `domain-model` or `settings`; paths relative to the repository root |
| `processes` | array | `{id, name, scene}` in index order; `scene` is the id of the process's top scene |
| `scenes` | array | Every scene, process by process, each process's top scene first and its sub-models in index order |
| `organization` | object | `{domain_model, classes}`: the path of the organization's `domain-model.md` (or `null`) and the names of its master data classes (Owner `Organization`), the items every process shares |
| `verbs` | object | `{input, deliverable}`: the lower-case verbs the build used, sorted; no verb is in both |
| `warnings` | array of strings | Everything the builder could not read or link; nothing is dropped silently |

## Scene

| Field | Type | Meaning |
|---|---|---|
| `id` | string | The model's number path: `"01"`, `"01/03"`, `"01/05/02"` |
| `name` | string | The model's name from the index (its `main.md` heading) |
| `process` | string | The id of the process it belongs to |
| `level` | integer | 1 for a process, then as the index gives it (2 for `01/03`, 3 for `01/05/02`) |
| `path` | string | Its `collaboration.md`, relative to the repository root |
| `parent` | object or null | `{scene, participant}`: the scene above and the participant that decomposes into this one; `null` for a process's top scene, or when no participant above links to it (warned) |
| `participants` | array | In declaration order: `{id, label, type, figure, class, box, sub_scene}`; `type` is `actor`, `boundary`, `control` or `entity`; `figure` is `person` or `team` for an actor and the type otherwise; `class` is an entity's class (`null` for other types); `box` is the label of its box or `null`; `sub_scene` is the id of the scene it decomposes into or `null` |
| `boxes` | array | `{label, participants}` in declaration order |
| `steps` | array | The messages, see below |
| `blocks` | array | The blocks, see below, in the order they open |
| `documents` | object | `{flow, domain_model}`: the model's `process.md` and `domain-model.md` as `{path, text}` (the Markdown as written), or `null` when the model has none. The page shows them in its Flow and Domain model tabs |

A scene whose `collaboration.md` has no sequence diagram has empty `participants`, `boxes`, `steps` and `blocks`, and a warning.

## Step

| Field | Type | Meaning |
|---|---|---|
| `n` | integer | Position in written order, from 0 |
| `from`, `to` | string | Participant ids |
| `text` | string | The caption after `:`; empty, with a warning, when the line has none |
| `arrow` | string | The arrow as written |
| `kind` | string | `request` for `->>`, `->`, `-x`; `reply` for `-->>`, `-->`, `--x`; `async` for `-)`, `--)` |
| `block`, `branch` | string or null, integer or null | The innermost block the message sits in and the branch of it (0 for the first); both `null` outside every block |
| `items` | array | What the step moves: `{entity, class, role, written_at}`, see below; empty for most requests |

### Items

| Role | When | `entity` | `written_at` |
|---|---|---|---|
| `in` | A request to an entity whose caption starts with an input verb | The entity, the one item of the step | `null` |
| `out` | A request to an entity whose caption starts with a deliverable verb | The entity, the one item of the step | `null` |
| `carry` | A reply: every entity that received a deliverable after the reply's request (the last earlier request from the reply's receiver to its sender) and before the reply, each once, in order | The entity written | The step of its first deliverable in that span |

`written_at` lets the page drop what a reply carries from a branch the viewer did not play. A request to an entity with another verb has no item and a warning; so does a reply with no request before it. The models are read as they are.

## Verbs and Settings

A caption's first word, ignoring case, is matched against two lists.

| List | Default verbs |
|---|---|
| Input | read, run, check, explore, review, inspect, view, open, load, fetch, query, consult, use, look |
| Deliverable | write, update, create, record, store, save, log, add, replace, rename, mark, refresh, draft, register, append, set, put, post, publish, generate, produce, fill, edit |

An organization changes them in `OrgDocument/orgModel/navigator-settings.json`, beside `hierarchy-index.json`:

```json
{
  "format": "navigator-settings",
  "format_version": "1.0",
  "description": "Verbs our diagrams use",
  "input_verbs": ["inspect", "weigh"],
  "deliverable_verbs": ["ship", "check"],
  "replace_default_verbs": false
}
```

Listed verbs are added to the defaults; a default verb listed under the other role moves there (`check` above becomes a deliverable verb). With `replace_default_verbs: true`, only the listed verbs count. A verb in both lists, an unknown key, or anything but single words stops the build with an error. The verbs the build used are written to `verbs`.

A message naming a participant that is not declared is not played, and is warned.

## Block

| Field | Type | Meaning |
|---|---|---|
| `id` | string | `b1`, `b2`, … in the order blocks open in the scene |
| `kind` | string | `alt`, `opt`, `loop`, `par`, `critical` or `break` |
| `parent`, `parent_branch` | string or null, integer or null | The block and branch it is nested in; both `null` at the top |
| `branches` | array | `{label, first, last}`: the condition as written (or `null`), and the first and last step in the branch, nested blocks included; both `null` for an empty branch. `opt`, `loop` and `break` have one branch |

Playing a block is the page's concern (see the scene design): an `alt` pauses on a card per branch, an `opt` offers Play it or Skip, a `loop` plays once with a badge.

## Checks

`scene_format.py` reports a document invalid when, among others:

- a field is missing or has the wrong type, or `format` or `format_version` is wrong;
- a scene or participant id is repeated, a step names an unknown participant, or steps are not numbered 0, 1, 2, …;
- an arrow and its kind disagree;
- a step names a block or branch that does not exist, or lies outside that branch's range;
- a block's parent or parent branch does not exist, or an `opt`, `loop` or `break` has more than one branch;
- a participant's `sub_scene` and that scene's `parent` do not point at each other, or a parent lies in another process;
- an actor's figure is `team` but it is not the participant the scene above decomposes, or the reverse;
- an entity has no class, or another participant has one;
- `verbs` lists a verb as both input and deliverable;
- an input or deliverable is not the entity its step goes to, a non-reply carries items, or a carried item's `written_at` is not an earlier deliverable into that entity.

## Example

```json
{
  "format": "process-navigator-scenes",
  "format_version": "1.3",
  "generated_at": "2026-12-24T12:00:00Z",
  "sources": [{"kind": "index", "path": "OrgDocument/orgModel/hierarchy-index.json"}],
  "processes": [{"id": "01", "name": "Order Handling", "scene": "01"}],
  "scenes": [
    {"id": "01", "name": "Order Handling", "process": "01", "level": 1,
     "path": "OrgDocument/orgModel/01/collaboration.md", "parent": null,
     "participants": [
       {"id": "Clerk", "label": "Clerk", "type": "actor", "figure": "person", "class": null, "box": null, "sub_scene": null},
       {"id": "Intake", "label": "Intake", "type": "control", "figure": "control", "class": null, "box": "Office", "sub_scene": null},
       {"id": "OrderBook", "label": "Order Book", "type": "entity", "figure": "entity", "class": "OrderBook", "box": "Office", "sub_scene": null}],
     "boxes": [{"label": "Office", "participants": ["Intake", "OrderBook"]}],
     "steps": [
       {"n": 0, "from": "Clerk", "to": "Intake", "text": "Take the order", "arrow": "->>", "kind": "request", "block": null, "branch": null, "items": []},
       {"n": 1, "from": "Intake", "to": "OrderBook", "text": "Write the order", "arrow": "->>", "kind": "request", "block": "b1", "branch": 0,
        "items": [{"entity": "OrderBook", "class": "OrderBook", "role": "out", "written_at": null}]},
       {"n": 2, "from": "Intake", "to": "Clerk", "text": "Order taken", "arrow": "-->>", "kind": "reply", "block": null, "branch": null,
        "items": [{"entity": "OrderBook", "class": "OrderBook", "role": "carry", "written_at": 1}]}],
     "blocks": [{"id": "b1", "kind": "opt", "parent": null, "parent_branch": null,
                 "branches": [{"label": "Order is complete", "first": 1, "last": 1}]}],
     "documents": {"flow": {"path": "OrgDocument/orgModel/01/process.md", "text": "# 01 - Order Handling — Process Flow\n"},
                   "domain_model": null}}
  ],
  "organization": {"domain_model": null, "classes": []},
  "verbs": {"input": ["read"], "deliverable": ["write"]},
  "warnings": []
}
```
