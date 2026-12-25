"""Level data (format 3.0, references/level-data-format.md): the map data for one model level.

A level is one model folder of the orgModel ("01", "01/05") or the organization level (""). Its data holds what
that level's map page draws: the model, its boxes, every entity its own diagram uses (also those declared at
another level), its placeholders, the relationships that touch them, and the classes defined at this level. Names
of other models come from the model index the page loads beside it, so a level's data changes only when that
level's own model changes.

An entity whose class is defined at another level (its home) carries the home's folder and no properties; the
page loads them from the home level's data, which lists the classes it defines. Such an entity, when it is
declared in another diagram, keeps only the relationships whose other end is drawn on this level; the rest show
on its home.

The output is deterministic (no timestamp; arrays in a fixed order), so an unchanged level gives identical text.

Usage:
  python3 level_data.py FOLDER [--orgmodel DIR] [--repo-root DIR]     print one level's data ("" for the organization)
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "edps-hierarchy-management" / "scripts"))
from build_map_data import ROOT_ID, build, parse_class_diagrams  # noqa: E402
from build_metadata import ORGANIZATION_DOMAIN_MODEL, parse_collaboration  # noqa: E402
from map_format import LEVEL_FORMAT, LEVEL_VERSION, validate_level  # noqa: E402

MASTER_BOX = "Organization master data"


def model_folders(doc):
    """{model id: folder relative to the orgModel}, from each model's diagram path; "" for the organization."""
    out = {}
    proc = next((m for m in doc["models"] if m["level"] == 1 and m["diagram"]), None)
    prefix = proc["diagram"].rsplit("/", 2)[0] if proc else None  # <orgModel>/<process>/collaboration.md
    for m in doc["models"]:
        if m["parent"] is None:
            out[m["id"]] = ""
        elif m["diagram"] and prefix and m["diagram"].startswith(prefix + "/"):
            out[m["id"]] = m["diagram"][len(prefix) + 1:].rsplit("/", 1)[0]
    return out


def _classes(path):
    """{class: {properties, operations}} from a domain-model.md, or {} when it is absent."""
    if not path.is_file():
        return {}
    classes, _, _ = parse_class_diagrams(path.read_text(encoding="utf-8"))
    return classes


def _bare(entity):
    return dict(entity, properties=[], operations=[])


_INDEX = {}  # the last document indexed, by id: (document, index)


def _index(doc):
    """Lookups over a whole map document, made once per document, so that cutting every level from it costs each
    level its own size rather than the whole document's."""
    cached = _INDEX.get(id(doc))
    if cached and cached[0] is doc:
        return cached[1]
    folders = model_folders(doc)
    ix = {"folders": folders, "by_folder": {f: mid for mid, f in folders.items()},
          "M": {m["id"]: m for m in doc["models"]}, "E": {e["id"]: e for e in doc["entities"]},
          "homes": {(h["process"], h["class"]): h["model"] for h in doc.get("class_homes", [])},
          "boxes": {}, "placeholders": {}, "rels": {}, "warnings": {}}
    for b in doc["boundaries"]:
        ix["boxes"].setdefault(b["model"], []).append(b)
    for p in doc.get("placeholders", []):
        ix["placeholders"].setdefault(p["model"], []).append(p)
    for r in doc["relationships"]:  # by the entities at its ends
        for end in {r.get("source_entity"), r.get("target_entity")} - {None}:
            ix["rels"].setdefault(end, []).append(r)
    _INDEX.clear()
    _INDEX[id(doc)] = (doc, ix)
    return ix


def level_data(doc, folder, orgmodel_dir):
    """The level data for `folder` ("" for the organization level), from a whole map document (build_map_data.build)."""
    org = Path(orgmodel_dir)
    ix = _index(doc)
    folders, by_folder, M, E, homes = ix["folders"], ix["by_folder"], ix["M"], ix["E"], ix["homes"]
    if folder not in by_folder:
        raise KeyError(f"no model in folder {folder!r}")
    mid = by_folder[folder]
    me = M[mid]
    if me["parent"] is None:
        return _organization_level(doc, me, org)

    pkey = me["process"]
    diagram = org / folder / "collaboration.md"
    participants = parse_collaboration(diagram)[0] if diagram.is_file() else []
    boxes = {b["label"]: dict(b, entities=[]) for b in ix["boxes"].get(mid, [])}
    own = [eid for eid in me["entities"]]
    entities, order, elsewhere = {}, [], set()

    def home_of(e):
        if e.get("owner") == "Organization":
            return ""
        h = homes.get((pkey, e.get("class")))
        return folders.get(h, folders[e["model"]]) if h else folders[e["model"]]

    def add(e, declared_here):
        home = home_of(e)
        e = dict(e) if home == folder else _bare(e)
        e["home"] = None if home == folder else home
        entities[e["id"]] = e
        order.append(e["id"])
        if not declared_here:
            elsewhere.add(e["id"])

    for eid in own:
        add(E[eid], True)
    for p in participants:  # entities this diagram uses that are declared in another diagram of the process
        if p["type"] != "entity":
            continue
        eid = f"{pkey}/{p['id']}"
        if eid in entities or eid not in E:
            continue
        box = boxes.get(p["box"])
        add(dict(E[eid], model=mid, boundary=box["id"] if box else None, placed_under=None), False)
    for e in entities.values():
        b = next((x for x in boxes.values() if x["id"] == e["boundary"]), None)
        if b is not None:
            b["entities"].append(e["id"])

    drawn = set(entities)
    rels = []
    touching = {id(r): r for eid in drawn for r in ix["rels"].get(eid, [])}  # each relationship once
    for r in sorted(touching.values(), key=lambda r: r["id"]):
        ends = {r.get("source_entity"), r.get("target_entity")} - {None}
        if not ends & drawn:
            continue
        if ends & elsewhere and not ends <= drawn:
            continue  # an entity declared elsewhere keeps only its relationships within this level
        a, b = entities.get(r.get("source_entity")), entities.get(r.get("target_entity"))
        both = r.get("source_entity") is not None and r.get("target_entity") is not None
        # flags as drawn here: an end at another level crosses the model; two ends here compare their boxes
        rels.append(dict(r, cross_model=both and not (a and b),
                         cross_boundary=both and (not (a and b) or a["boundary"] != b["boundary"])))
    far = {}
    for r in rels:
        for end in (r.get("source_entity"), r.get("target_entity")):
            if end and end not in drawn and end in E:
                f = E[end]
                far[end] = {"id": end, "model": f["model"], "name": f["name"], "class": f["class"]}

    defined = _classes(org / folder / "domain-model.md")
    classes = [{"class": c, "properties": defined[c]["properties"], "operations": defined[c]["operations"]}
               for (p, c), h in sorted(homes.items()) if p == pkey and h == mid and c in defined]
    # linked models: the folders of the levels at the far end of a relationship
    model = dict(me, entities=order, linked_models=sorted({folders[f["model"]] for f in far.values()} - {folder}),
                 child_boundaries={c: M[c]["boundary"] for c in me["children"]})
    # where the classes of single-ended relationships (ghost chips) are defined, for the page to say so
    related = {r["source_class"] for r in rels if r.get("source_entity") is None} | \
              {r["target_class"] for r in rels if r.get("target_entity") is None}
    class_homes = [{"class": c, "process": pkey, "model": h} for (p, c), h in sorted(homes.items())
                   if p == pkey and c in related]
    warnings = [w for w in doc["warnings"] if w.startswith(tuple(order)) or w.startswith(mid + ":")
                or (me["diagram"] and me["diagram"].rsplit("/", 1)[0] + "/" in w)]
    box_list = sorted(boxes.values(), key=lambda x: me["boundaries"].index(x["id"]))  # the diagram's order
    return _finish(folder, model, box_list, [entities[i] for i in order], far, rels,
                   ix["placeholders"].get(mid, []), classes, warnings, class_homes)


def _organization_level(doc, me, org):
    """The organization level: the top processes as sub-models, and the organization's master data as entities in
    one box, with the relationships between master-data classes."""
    defined = _classes(org / ORGANIZATION_DOMAIN_MODEL)
    master = sorted({h["class"] for h in doc.get("class_homes", []) if h["model"] == ROOT_ID})
    box_id = f"{ROOT_ID}#{MASTER_BOX}"
    entities = []
    for c in master:
        d = defined.get(c, {"properties": [], "operations": []})
        entities.append({"id": f"{ROOT_ID}/{c}", "model": ROOT_ID, "boundary": box_id, "name": _words(c), "participant": c,
                         "class": c, "class_source": me["domain_model"], "properties": d["properties"],
                         "operations": d["operations"], "owner": "Organization", "placed_under": None, "home": None})
    boxes = [{"id": box_id, "model": ROOT_ID, "label": MASTER_BOX, "color": None, "entities": [e["id"] for e in entities],
              "participant_count": len(entities)}] if entities else []
    ids = {e["class"]: e["id"] for e in entities}
    rels, seen = [], {}
    for r in doc["relationships"]:
        if r["model"] != ROOT_ID or r["source_class"] not in ids or r["target_class"] not in ids:
            continue
        key = (r["source_class"], r["target_class"], r.get("label"))
        if key in seen:
            continue  # the organization's relationships are repeated in every process; draw each once
        seen[key] = True
        rels.append(dict(r, id=r["id"].split("@")[0], source_entity=ids[r["source_class"]],
                         target_entity=ids[r["target_class"]], cross_boundary=False, cross_model=False))
    classes = [{"class": c, "properties": defined[c]["properties"], "operations": defined[c]["operations"]}
               for c in master if c in defined]
    model = dict(me, boundaries=[b["id"] for b in boxes], entities=[e["id"] for e in entities], linked_models=[],
                 child_boundaries={c: None for c in me["children"]})
    return _finish("", model, boxes, entities, {}, rels, [], classes, [], [])


def _words(cls):
    """A class name in words, as the page writes it: "OrgModelMapPage" -> "Org Model Map Page"."""
    return re.sub(r"([A-Z]{2,})([A-Z][a-z])", r"\1 \2", re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", cls))


def _finish(folder, model, boxes, entities, far, rels, placeholders, classes, warnings, class_homes):
    return {
        "format": LEVEL_FORMAT, "format_version": LEVEL_VERSION, "folder": folder, "model": model,
        "boundaries": boxes, "entities": entities,
        "far_entities": sorted(far.values(), key=lambda e: e["id"]),
        "relationships": sorted(rels, key=lambda r: r["id"]),
        "placeholders": sorted(placeholders, key=lambda p: p["id"]),
        "classes": sorted(classes, key=lambda c: c["class"]),
        "class_homes": class_homes,
        "warnings": list(dict.fromkeys(warnings)),
    }


def levels(orgmodel_dir, repo_root=None, root_name="Organisation"):
    """{folder: level data} for every model of the orgModel, and the whole document's warnings."""
    doc, warnings = build(orgmodel_dir, repo_root, now="-", root_name=root_name)
    return {f: level_data(doc, f, orgmodel_dir) for f in sorted(model_folders(doc).values())}, warnings


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("folder")
    ap.add_argument("--orgmodel", default="OrgDocument/orgModel")
    ap.add_argument("--repo-root")
    ap.add_argument("--root-name", default="Organisation")
    args = ap.parse_args(argv)
    doc, _ = build(args.orgmodel, args.repo_root, now="-", root_name=args.root_name)
    try:
        data = level_data(doc, args.folder.strip("/"), args.orgmodel)
    except KeyError as exc:
        print(f"ERROR {exc.args[0]}", file=sys.stderr)
        return 1
    problems = validate_level(data)
    for p in problems:
        print(f"INVALID {p}", file=sys.stderr)
    print(json.dumps(data, indent=2, ensure_ascii=False))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
