#!/usr/bin/env python3
"""Check Process Navigator scene data against references/scene-data-format.md (format 1.3), and one level's scene
data against references/level-scene-format.md (format 2.0).

Usage:
  python3 scene_format.py FILE [FILE ...]
"""
import json
import sys

FORMAT = "process-navigator-scenes"
VERSION = "1.3"
TOP = ["format", "format_version", "generated_at", "sources", "processes", "scenes", "organization", "verbs", "warnings"]
TYPES = {"actor", "boundary", "control", "entity"}
ARROWS = {"->>": "request", "->": "request", "-x": "request", "-->>": "reply", "-->": "reply", "--x": "reply",
          "-)": "async", "--)": "async"}
BLOCK_KINDS = {"alt", "opt", "loop", "par", "critical", "break"}
FIGURES = {"person", "team", "boundary", "control", "entity"}
ITEM_ROLES = {"in", "out", "carry"}
SOURCE_KINDS = {"index", "collaboration", "process", "domain-model", "settings"}


def _is(value, kind):
    if kind == "str":
        return isinstance(value, str) and value != ""
    if kind == "text":
        return isinstance(value, str)
    if kind == "ostr":
        return value is None or (isinstance(value, str) and value != "")
    if kind == "int":
        return isinstance(value, int) and not isinstance(value, bool)
    if kind == "oint":
        return value is None or _is(value, "int")
    if kind == "list":
        return isinstance(value, list)
    if kind == "odict":
        return value is None or isinstance(value, dict)
    raise ValueError(kind)


def _shape(obj, fields, where, errors):
    if not isinstance(obj, dict):
        errors.append(f"{where} must be an object")
        return False
    ok = True
    for name, kind in fields.items():
        if name not in obj:
            errors.append(f"{where}: missing '{name}'")
            ok = False
        elif not _is(obj[name], kind):
            errors.append(f"{where}: '{name}' has the wrong type (expected {kind})")
            ok = False
    return ok


SCENE = {"id": "str", "name": "str", "process": "str", "level": "int", "path": "str", "parent": "odict",
         "participants": "list", "boxes": "list", "steps": "list", "blocks": "list", "documents": "odict"}
PARTICIPANT = {"id": "str", "label": "str", "type": "str", "figure": "str", "class": "ostr", "box": "ostr", "sub_scene": "ostr"}
STEP = {"n": "int", "from": "str", "to": "str", "text": "text", "arrow": "str", "kind": "str", "block": "ostr",
        "branch": "oint", "items": "list"}
ITEM = {"entity": "str", "class": "str", "role": "str", "written_at": "oint"}
BLOCK = {"id": "str", "kind": "str", "parent": "ostr", "parent_branch": "oint", "branches": "list"}
BRANCH = {"label": "ostr", "first": "oint", "last": "oint"}


def validate(doc, level=False):
    """Problems with a scene data document, as sentences; empty when it is valid. With `level`, the document holds one
    level's scene only, so links to scenes outside it (the parent and the sub-scenes) are not followed."""
    errors = []
    if not isinstance(doc, dict):
        return ["document must be a JSON object"]
    for key in TOP:
        if key not in doc:
            errors.append(f"missing top-level '{key}'")
    if errors:
        return errors
    if doc["format"] != FORMAT:
        errors.append(f"format must be '{FORMAT}'")
    if doc["format_version"] != VERSION:
        errors.append(f"format_version must be '{VERSION}'")
        return errors
    if not isinstance(doc["generated_at"], str):
        errors.append("generated_at must be a string")
    if not isinstance(doc["warnings"], list) or not all(isinstance(w, str) for w in doc["warnings"]):
        errors.append("warnings must be an array of strings")
    for i, s in enumerate(doc["sources"] if isinstance(doc["sources"], list) else []):
        if _shape(s, {"kind": "str", "path": "str"}, f"sources[{i}]", errors) and s["kind"] not in SOURCE_KINDS:
            errors.append(f"sources[{i}]: kind must be one of {sorted(SOURCE_KINDS)}")
    if not isinstance(doc["sources"], list):
        errors.append("sources must be an array")
    org = doc["organization"]
    if _shape(org, {"domain_model": "ostr", "classes": "list"}, "organization", errors):
        if not all(isinstance(c, str) and c for c in org["classes"]):
            errors.append("organization.classes must be an array of class names")
    verbs = doc["verbs"]
    if _shape(verbs, {"input": "list", "deliverable": "list"}, "verbs", errors):
        if not all(isinstance(v, str) and v.isalpha() and v == v.lower() for v in verbs["input"] + verbs["deliverable"]):
            errors.append("verbs must list lower-case single words")
        elif set(verbs["input"]) & set(verbs["deliverable"]):
            errors.append(f"verbs {sorted(set(verbs['input']) & set(verbs['deliverable']))} are both input and deliverable")
    if not isinstance(doc["scenes"], list) or not isinstance(doc["processes"], list):
        errors.append("processes and scenes must be arrays")
        return errors

    scenes = {}
    for i, sc in enumerate(doc["scenes"]):
        if not _shape(sc, SCENE, f"scenes[{i}]", errors):
            continue
        if sc["id"] in scenes:
            errors.append(f"scene {sc['id']}: id is used twice")
        scenes[sc["id"]] = sc
    for i, p in enumerate(doc["processes"]):
        if _shape(p, {"id": "str", "name": "str", "scene": "str"}, f"processes[{i}]", errors):
            if p["scene"] not in scenes:
                errors.append(f"process {p['id']}: scene '{p['scene']}' does not exist")
            elif scenes[p["scene"]]["parent"] is not None and not level:
                errors.append(f"process {p['id']}: its scene must have no parent")
    process_ids = {p.get("id") for p in doc["processes"] if isinstance(p, dict)}

    for sid, sc in scenes.items():
        where = f"scene {sid}"
        if sc["process"] not in process_ids:
            errors.append(f"{where}: process '{sc['process']}' is not listed in processes")
        docs = sc["documents"]
        if not isinstance(docs, dict) or set(docs) != {"flow", "domain_model"}:
            errors.append(f"{where}: documents must have 'flow' and 'domain_model'")
        else:
            for kind, d in docs.items():
                if d is not None and not (isinstance(d, dict) and set(d) == {"path", "text"}
                                          and _is(d["path"], "str") and isinstance(d["text"], str)):
                    errors.append(f"{where}: documents.{kind} must be null or {{path, text}}")
        pids, subs = set(), {}
        for j, p in enumerate(sc["participants"]):
            if not _shape(p, PARTICIPANT, f"{where} participants[{j}]", errors):
                continue
            if p["id"] in pids:
                errors.append(f"{where}: participant {p['id']} is listed twice")
            pids.add(p["id"])
            if p["type"] not in TYPES:
                errors.append(f"{where}: participant {p['id']} has type '{p['type']}' (expected one of {sorted(TYPES)})")
            expected = ({"person", "team"} if p["type"] == "actor" else {p["type"]})
            if p["figure"] not in expected:
                errors.append(f"{where}: participant {p['id']} ({p['type']}) has figure '{p['figure']}' (expected {' or '.join(sorted(expected))})")
            if (p["type"] == "entity") != (p["class"] is not None):
                errors.append(f"{where}: participant {p['id']}: an entity, and only an entity, names its class")
            if p["sub_scene"] is not None:
                subs[p["id"]] = p["sub_scene"]
        box_labels = set()
        for j, b in enumerate(sc["boxes"]):
            if _shape(b, {"label": "str", "participants": "list"}, f"{where} boxes[{j}]", errors):
                box_labels.add(b["label"])
                for pid in b["participants"]:
                    if pid not in pids:
                        errors.append(f"{where}: box '{b['label']}' lists unknown participant {pid}")
        for p in sc["participants"]:
            if isinstance(p, dict) and p.get("box") is not None and p["box"] not in box_labels:
                errors.append(f"{where}: participant {p.get('id')} is in box '{p['box']}', which the scene does not list")

        blocks = {}
        for j, b in enumerate(sc["blocks"]):
            if not _shape(b, BLOCK, f"{where} blocks[{j}]", errors):
                continue
            blocks[b["id"]] = b
            if b["kind"] not in BLOCK_KINDS:
                errors.append(f"{where}: block {b['id']} has kind '{b['kind']}'")
            if not b["branches"]:
                errors.append(f"{where}: block {b['id']} has no branches")
            if b["kind"] in ("opt", "loop", "break") and len(b["branches"]) != 1:
                errors.append(f"{where}: block {b['id']} ({b['kind']}) must have exactly one branch")
            for k, br in enumerate(b["branches"]):
                if _shape(br, BRANCH, f"{where} block {b['id']} branches[{k}]", errors):
                    if (br["first"] is None) != (br["last"] is None) or (br["first"] is not None and br["first"] > br["last"]):
                        errors.append(f"{where}: block {b['id']} branch {k} has first {br['first']} and last {br['last']}")
        for b in blocks.values():
            if b["parent"] is not None:
                if b["parent"] not in blocks:
                    errors.append(f"{where}: block {b['id']} has unknown parent {b['parent']}")
                elif b["parent_branch"] is None or not 0 <= b["parent_branch"] < len(blocks[b["parent"]]["branches"]):
                    errors.append(f"{where}: block {b['id']} names branch {b['parent_branch']} of {b['parent']}, which does not exist")
            elif b["parent_branch"] is not None:
                errors.append(f"{where}: block {b['id']} has a parent_branch but no parent")

        by_id = {p["id"]: p for p in sc["participants"] if isinstance(p, dict) and "id" in p}
        for j, st in enumerate(sc["steps"]):
            if not _shape(st, STEP, f"{where} steps[{j}]", errors):
                continue
            if st["n"] != j:
                errors.append(f"{where}: step {j} has n {st['n']}; steps are numbered in written order from 0")
            for end in ("from", "to"):
                if st[end] not in pids:
                    errors.append(f"{where}: step {j} {end} '{st[end]}' is not a participant")
            if ARROWS.get(st["arrow"]) != st["kind"]:
                errors.append(f"{where}: step {j} arrow '{st['arrow']}' must have kind '{ARROWS.get(st['arrow'], 'unknown arrow')}'")
            if st["block"] is None:
                if st["branch"] is not None:
                    errors.append(f"{where}: step {j} has a branch but no block")
            elif st["block"] not in blocks:
                errors.append(f"{where}: step {j} is in unknown block {st['block']}")
            else:
                br = blocks[st["block"]]["branches"]
                if st["branch"] is None or not 0 <= st["branch"] < len(br):
                    errors.append(f"{where}: step {j} names branch {st['branch']} of {st['block']}, which does not exist")
                elif not (br[st["branch"]]["first"] is not None and br[st["branch"]]["first"] <= j <= br[st["branch"]]["last"]):
                    errors.append(f"{where}: step {j} lies outside branch {st['branch']} of {st['block']}")
            for k, it in enumerate(st["items"]):
                if not _shape(it, ITEM, f"{where} step {j} items[{k}]", errors):
                    continue
                ent = by_id.get(it["entity"])
                if ent is None or ent.get("type") != "entity":
                    errors.append(f"{where}: step {j} item names {it['entity']}, which is not an entity of the scene")
                elif it["class"] != ent.get("class"):
                    errors.append(f"{where}: step {j} item {it['entity']} has class '{it['class']}', not its entity's '{ent.get('class')}'")
                if it["role"] not in ITEM_ROLES:
                    errors.append(f"{where}: step {j} item role '{it['role']}' (expected one of {sorted(ITEM_ROLES)})")
                elif it["role"] in ("in", "out"):
                    if it["entity"] != st["to"] or it["written_at"] is not None or len(st["items"]) != 1:
                        errors.append(f"{where}: step {j}: an input or deliverable is the one entity the message goes to, with no written_at")
                else:
                    if st["kind"] != "reply":
                        errors.append(f"{where}: step {j}: only a reply carries items")
                    w = it["written_at"]
                    src = sc["steps"][w] if isinstance(w, int) and 0 <= w < j else None
                    if not (isinstance(src, dict) and src.get("to") == it["entity"]
                            and any(isinstance(x, dict) and x.get("role") == "out" for x in src.get("items", []))):
                        errors.append(f"{where}: step {j} carries {it['entity']} written at step {w}, which is no earlier deliverable into it")

        for pid, child in ({} if level else subs).items():
            if child not in scenes:
                errors.append(f"{where}: participant {pid} opens scene '{child}', which does not exist")
            elif scenes[child]["parent"] != {"scene": sid, "participant": pid}:
                errors.append(f"{where}: participant {pid} opens scene {child}, but that scene's parent is {scenes[child]['parent']}")
        par = sc["parent"]
        for p in sc["participants"]:
            if isinstance(p, dict) and p.get("type") == "actor" and par is not None and par.get("participant") == p.get("id") \
                    and p.get("figure") != "team":
                errors.append(f"{where}: actor {p.get('id')} is the participant the scene above decomposes, so its figure is 'team'")
            if isinstance(p, dict) and p.get("figure") == "team" and (par is None or par.get("participant") != p.get("id")):
                errors.append(f"{where}: participant {p.get('id')} is drawn as the parent process, but the scene above decomposes {par and par.get('participant')}")
        if par is not None:
            if set(par) != {"scene", "participant"}:
                errors.append(f"{where}: parent must have 'scene' and 'participant'")
            elif level:
                pass  # the parent is another level
            elif par["scene"] not in scenes:
                errors.append(f"{where}: parent scene '{par['scene']}' does not exist")
            else:
                owner = next((p for p in scenes[par["scene"]]["participants"]
                              if isinstance(p, dict) and p.get("id") == par["participant"]), None)
                if owner is None or owner.get("sub_scene") != sid:
                    errors.append(f"{where}: parent {par['scene']}/{par['participant']} does not open this scene")
            if par.get("scene") in scenes and scenes[par["scene"]]["process"] != sc["process"]:
                errors.append(f"{where}: its parent belongs to another process")
    return errors


# ---------------------------------------------------------------- level scene data (format 2.0)

LEVEL_FORMAT = "process-navigator-level"
LEVEL_VERSION = "2.0"
LEVEL_TOP = ["format", "format_version", "folder", "scene", "processes", "shared", "warnings"]


def validate_level(doc):
    """Problems with one level's scene data (references/level-scene-format.md); empty when it is valid. The scene gets
    every check of the whole format except those that follow links to other levels."""
    if not isinstance(doc, dict):
        return ["document must be a JSON object"]
    errors = [f"missing top-level '{k}'" for k in LEVEL_TOP if k not in doc]
    if errors:
        return errors
    if doc["format"] != LEVEL_FORMAT:
        errors.append(f"format must be '{LEVEL_FORMAT}'")
    if doc["format_version"] != LEVEL_VERSION:
        errors.append(f"format_version must be '{LEVEL_VERSION}'")
    if not isinstance(doc["folder"], str):
        return errors + ["folder must be a string"]
    if not isinstance(doc["shared"], list) or not all(isinstance(c, str) and c for c in doc["shared"]) \
            or doc["shared"] != sorted(set(doc["shared"])):
        errors.append("shared must be a sorted array of class names")
    if not isinstance(doc["processes"], list):
        return errors + ["processes must be an array"]
    sc = doc["scene"]
    if doc["folder"] == "":
        if sc is not None:
            errors.append("the organization level has no scene")
        for i, p in enumerate(doc["processes"]):
            _shape(p, {"id": "str", "name": "str"}, f"processes[{i}]", errors)
        return errors
    if doc["processes"]:
        errors.append("only the organization level lists processes")
    if not isinstance(sc, dict):
        return errors + ["scene must be an object"]
    if sc.get("id") != doc["folder"]:
        errors.append(f"scene id must be the level's folder '{doc['folder']}'")
    used = {p.get("class") for p in sc.get("participants", []) if isinstance(p, dict)}
    if not set(doc["shared"]) <= used:
        errors.append("shared may only name classes this scene's entities use")
    whole = {"format": FORMAT, "format_version": VERSION, "generated_at": "-", "sources": [],
             "processes": [{"id": sc.get("process") or "-", "name": "-", "scene": sc.get("id") or "-"}],
             "scenes": [sc], "organization": {"domain_model": None, "classes": doc["shared"]},
             "verbs": {"input": [], "deliverable": []}, "warnings": doc["warnings"]}
    return errors + validate(whole, level=True)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv:
        print(__doc__.strip().splitlines()[-1])
        return 2
    bad = 0
    for path in argv:
        with open(path, encoding="utf-8") as f:
            doc = json.load(f)
        problems = validate_level(doc) if isinstance(doc, dict) and doc.get("format") == LEVEL_FORMAT else validate(doc)
        print(f"{path}: {'valid' if not problems else f'{len(problems)} problem(s)'}")
        for p in problems:
            print(f"  - {p}")
        bad += bool(problems)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
