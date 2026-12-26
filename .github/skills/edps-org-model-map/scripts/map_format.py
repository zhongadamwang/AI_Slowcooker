"""Checker for Org Model Map data, format 2.2 (references/map-data-format.md); 2.0 and 2.1 are still read.

validate(doc) returns a list of problems; an empty list means the document is valid.
It checks shape and types, that every reference resolves, that the derived fields
(levels, back-references, cross flags, linked models) agree with the rest of the
document, and that arrays are sorted, so a page can trust the data without re-deriving it.

Usage: python3 map_format.py FILE [FILE ...]
"""
import json
import sys

FORMAT = "org-model-map"
VERSION = "2.2"
READS = ("2.0", "2.1", "2.2")  # 2.0: no placeholders and no entity owners; 2.1: no class_homes
TOP = ["format", "format_version", "generated_at", "sources", "models", "levels",
       "boundaries", "entities", "relationships", "warnings"]
SOURCE_KINDS = {"index", "hierarchy-metadata", "domain-model"}
VISIBILITY = {"public", "private", "protected", "package"}
KINDS = {"association", "dependency", "inheritance", "realization", "composition", "aggregation", "link"}

STR, OSTR, INT, BOOL, LIST, OBJ = "string", "string|null", "integer", "boolean", "array", "object"
FIELDS = {
    "sources": {"path": STR, "kind": STR, "process": OSTR, "last_updated": OSTR},
    "models": {"id": STR, "name": STR, "process": OSTR, "level": INT, "parent": OSTR, "children": LIST,
               "boundary": OSTR, "diagram": OSTR, "domain_model": OSTR, "boundaries": LIST,
               "entities": LIST, "linked_models": LIST},
    "levels": {"level": INT, "models": LIST},
    "boundaries": {"id": STR, "model": STR, "label": STR, "color": OSTR, "entities": LIST,
                   "participant_count": INT},
    "entities": {"id": STR, "model": STR, "boundary": OSTR, "name": STR, "participant": STR,
                 "class": OSTR, "class_source": OSTR, "properties": LIST, "operations": LIST},
    "relationships": {"id": STR, "model": STR, "kind": STR, "label": OSTR, "source_class": STR,
                      "target_class": STR, "source_cardinality": OSTR, "target_cardinality": OSTR,
                      "source_entity": OSTR, "target_entity": OSTR, "cross_boundary": BOOL,
                      "cross_model": BOOL},
}
# added in 2.1
FIELDS_21 = {
    "models": {"placeholders": LIST},
    "entities": {"owner": OSTR, "placed_under": OSTR},
    "placeholders": {"id": STR, "model": STR, "boundary": OSTR, "name": STR, "participant": STR, "rationale": OSTR},
}
# added in 2.2
CLASS_HOME = {"class": STR, "process": STR, "model": STR}
PROPERTY = {"name": STR, "type": OSTR, "visibility": STR, "description": OSTR}


def _type_ok(value, kind):
    if kind == STR:
        return isinstance(value, str)
    if kind == OSTR:
        return value is None or isinstance(value, str)
    if kind == INT:
        return isinstance(value, int) and not isinstance(value, bool)
    if kind == BOOL:
        return isinstance(value, bool)
    if kind == OBJ:
        return isinstance(value, dict)
    return isinstance(value, list)


def _shape(obj, fields, where, errors):
    if not isinstance(obj, dict):
        errors.append(f"{where}: must be an object")
        return False
    ok = True
    for key, kind in fields.items():
        if key not in obj:
            errors.append(f"{where}: missing '{key}'")
            ok = False
        elif not _type_ok(obj[key], kind):
            errors.append(f"{where}.{key}: must be {kind}")
            ok = False
    return ok


def validate(doc):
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
    if doc["format_version"] not in READS:
        errors.append(f"format_version must be '{VERSION}' (or '2.1', '2.0')")
        return errors
    v21 = doc["format_version"] in ("2.1", "2.2")
    v22 = doc["format_version"] == "2.2"
    if v21 and "placeholders" not in doc:
        errors.append("missing top-level 'placeholders'")
        return errors
    if v22 and not isinstance(doc.get("class_homes"), list):
        errors.append("missing top-level 'class_homes' (an array)")
        return errors
    if not isinstance(doc["generated_at"], str):
        errors.append("generated_at must be a string")
    if not isinstance(doc["warnings"], list) or not all(isinstance(w, str) for w in doc["warnings"]):
        errors.append("warnings must be an array of strings")

    good = {}
    fields_for = {k: {**v, **(FIELDS_21.get(k, {}) if v21 else {})} for k, v in FIELDS.items()}
    if v21:
        fields_for["placeholders"] = FIELDS_21["placeholders"]
    for name, fields in fields_for.items():
        arr = doc[name]
        if not isinstance(arr, list):
            errors.append(f"{name} must be an array")
            good[name] = []
            continue
        good[name] = [o for i, o in enumerate(arr) if _shape(o, fields, f"{name}[{i}]", errors)]
    if errors:
        return errors

    def unique_sorted(name, key):
        values = [o[key] for o in doc[name]]
        if len(set(values)) != len(values):
            dup = sorted({v for v in values if values.count(v) > 1})
            errors.append(f"{name}: duplicate {key} {dup}")
        if values != sorted(values):
            errors.append(f"{name}: not sorted by {key}")

    unique_sorted("sources", "path")
    unique_sorted("models", "id")
    unique_sorted("levels", "level")
    unique_sorted("boundaries", "id")
    unique_sorted("entities", "id")
    unique_sorted("relationships", "id")
    if v21:
        unique_sorted("placeholders", "id")

    M = {m["id"]: m for m in doc["models"]}
    B = {b["id"]: b for b in doc["boundaries"]}
    E = {e["id"]: e for e in doc["entities"]}
    P = {p["id"]: p for p in doc["placeholders"]} if v21 else {}
    if v22:
        homes = [h for i, h in enumerate(doc["class_homes"]) if _shape(h, CLASS_HOME, f"class_homes[{i}]", errors)]
        keys = [(h["process"], h["class"]) for h in homes]
        if len(set(keys)) != len(keys) or keys != sorted(keys):
            errors.append("class_homes: must be unique and sorted by process and class")
        for h in homes:
            if h["model"] not in M or M[h["model"]]["process"] not in (h["process"], None):  # None: the Organisation
                errors.append(f"class_homes {h['process']}/{h['class']}: model '{h['model']}' is not a model of that process")

    for s in doc["sources"]:
        if s["kind"] not in SOURCE_KINDS:
            errors.append(f"source {s['path']}: unknown kind '{s['kind']}'")
        if s["kind"] == "index" and s["process"] is not None:
            errors.append(f"source {s['path']}: an index has no process")

    def refs(where, ids, table, what):
        for x in ids:
            if x not in table:
                errors.append(f"{where}: unknown {what} '{x}'")

    roots = [m for m in doc["models"] if m["parent"] is None]
    if len(roots) != 1:
        errors.append(f"exactly one model (Organisation) must have no parent; found {len(roots)}")
    root_id = roots[0]["id"] if len(roots) == 1 else None
    for m in doc["models"]:
        w = f"model {m['id']}"
        refs(w, m["children"] + m["linked_models"], M, "model")
        refs(w, m["boundaries"], B, "boundary")
        refs(w, m["entities"], E, "entity")
        if m["id"] in m["linked_models"]:
            errors.append(f"{w}: lists itself in linked_models")
        if m["linked_models"] != sorted(m["linked_models"]):
            errors.append(f"{w}: linked_models not sorted")
        if m["parent"] is None:
            if (m["level"], m["process"], m["diagram"], m["boundary"]) != (0, None, None, None) \
                    or m["boundaries"] or m["entities"] or m["linked_models"]:
                errors.append(f"{w}: the Organisation model has level 0, no process, diagram, boundary, "
                              "boundaries, entities or linked models")
        elif m["process"] is None or m["diagram"] is None:
            errors.append(f"{w}: only the Organisation model may have a null process or diagram")
        elif m["parent"] == root_id:
            if m["level"] != 1 or m["id"] != m["process"] or m["boundary"] is not None:
                errors.append(f"{w}: a process model has level 1, id equal to its process and no boundary")
        elif m["parent"] not in M:
            errors.append(f"{w}: unknown parent '{m['parent']}'")
        else:
            p = M[m["parent"]]
            if m["id"] not in p["children"]:
                errors.append(f"{w}: parent {p['id']} does not list it as a child")
            if m["level"] != p["level"] + 1:
                errors.append(f"{w}: level must be its parent's level + 1")
            if m["process"] != p["process"] and p["parent"] is not None:
                errors.append(f"{w}: process differs from its parent's")
            if m["boundary"] is not None and (m["boundary"] not in B or B[m["boundary"]]["model"] != p["id"]):
                errors.append(f"{w}: boundary must be a box of its parent model")
        for c in m["children"]:
            if c in M and M[c]["parent"] != m["id"]:
                errors.append(f"{w}: child {c} names another parent")
        for b in m["boundaries"]:
            if b in B and B[b]["model"] != m["id"]:
                errors.append(f"{w}: boundary {b} belongs to another model")
        expected = sorted(e["id"] for e in doc["entities"] if e["model"] == m["id"])
        if sorted(m["entities"]) != expected or len(set(m["entities"])) != len(m["entities"]):
            errors.append(f"{w}: entities must be exactly the entities whose model it is")
        if v21:
            refs(w, m["placeholders"], P, "placeholder")
            if sorted(m["placeholders"]) != sorted(p["id"] for p in P.values() if p["model"] == m["id"]):
                errors.append(f"{w}: placeholders must be exactly the placeholders whose model it is")

    for p in P.values():
        w = f"placeholder {p['id']}"
        if p["model"] not in M:
            errors.append(f"{w}: unknown model '{p['model']}'")
            continue
        if M[p["model"]]["process"] is None or not p["id"].startswith(M[p["model"]]["process"] + "/"):
            errors.append(f"{w}: id must start with its process key")
        if p["id"] in M or p["id"] in E:
            errors.append(f"{w}: id is also a model or entity id")
        if p["boundary"] is not None and (p["boundary"] not in B or B[p["boundary"]]["model"] != p["model"]):
            errors.append(f"{w}: boundary must be a box of its model")

    by_level = {}
    for m in doc["models"]:
        by_level.setdefault(m["level"], []).append(m["id"])
    got = {lv["level"]: lv["models"] for lv in doc["levels"]}
    if got != {k: sorted(v) for k, v in by_level.items()}:
        errors.append("levels must group every model by level, each list sorted")

    for b in doc["boundaries"]:
        w = f"boundary {b['id']}"
        if b["model"] not in M:
            errors.append(f"{w}: unknown model '{b['model']}'")
        elif b["id"] != f"{b['model']}#{b['label']}":
            errors.append(f"{w}: id must be '<model>#<label>'")
        elif b["id"] not in M[b["model"]]["boundaries"]:
            errors.append(f"{w}: not listed by its model")
        refs(w, b["entities"], E, "entity")
        expected = sorted(e["id"] for e in doc["entities"] if e["boundary"] == b["id"])
        if sorted(b["entities"]) != expected:
            errors.append(f"{w}: entities must be exactly the entities inside it")
        if b["participant_count"] < len(b["entities"]):
            errors.append(f"{w}: participant_count is less than its entity count")

    for e in doc["entities"]:
        w = f"entity {e['id']}"
        if e["model"] not in M:
            errors.append(f"{w}: unknown model '{e['model']}'")
        elif M[e["model"]]["process"] is None or not e["id"].startswith(M[e["model"]]["process"] + "/"):
            errors.append(f"{w}: id must start with its process key")
        if e["boundary"] is not None:
            if e["boundary"] not in B:
                errors.append(f"{w}: unknown boundary '{e['boundary']}'")
            elif B[e["boundary"]]["model"] != e["model"]:
                errors.append(f"{w}: its boundary belongs to another model")
        if e["class"] is None and (e["class_source"] is not None or e["properties"] or e["operations"]):
            errors.append(f"{w}: an entity with no class has no class_source, properties or operations")
        if e["class"] is not None and e["class_source"] is None:
            errors.append(f"{w}: class_source is required with a class")
        for i, p in enumerate(e["properties"]):
            if _shape(p, PROPERTY, f"{w}.properties[{i}]", errors) and p["visibility"] not in VISIBILITY:
                errors.append(f"{w}.properties[{i}]: unknown visibility '{p['visibility']}'")
        if not all(isinstance(o, str) for o in e["operations"]):
            errors.append(f"{w}: operations must be strings")
        if v21 and e["placed_under"] is not None:
            u = e["placed_under"]
            if e["owner"] is None:
                errors.append(f"{w}: placed_under needs an owner")
            if not ((u in M and M[u]["parent"] == e["model"]) or (u in P and P[u]["model"] == e["model"])):
                errors.append(f"{w}: placed_under must be a submodel or placeholder of its model")

    linked = {m: set() for m in M}
    for r in doc["relationships"]:
        w = f"relationship {r['id']}"
        if r["model"] not in M:
            errors.append(f"{w}: unknown model '{r['model']}'")
        if r["kind"] not in KINDS:
            errors.append(f"{w}: unknown kind '{r['kind']}'")
        base = r["id"].split("@")[0]
        if not base.startswith(f"{r['model']}:{r['source_class']}->{r['target_class']}:"):
            errors.append(f"{w}: id must be '<model>:<source class>-><target class>:<n>'")
        ends = [r["source_entity"], r["target_entity"]]
        if ends == [None, None]:
            errors.append(f"{w}: needs at least one entity end")
        for x, cls in zip(ends, [r["source_class"], r["target_class"]]):
            if x is None:
                continue
            if x not in E:
                errors.append(f"{w}: unknown entity '{x}'")
            elif E[x]["class"] != cls:
                errors.append(f"{w}: entity {x} does not have class {cls}")
        if None in ends or any(x not in E for x in ends):
            if r["cross_boundary"] or r["cross_model"]:
                errors.append(f"{w}: a single-ended relationship crosses nothing")
            continue
        a, b = E[ends[0]], E[ends[1]]
        if r["cross_boundary"] != (a["boundary"] != b["boundary"]):
            errors.append(f"{w}: cross_boundary does not match its entities' boundaries")
        if r["cross_model"] != (a["model"] != b["model"]):
            errors.append(f"{w}: cross_model does not match its entities' models")
        if a["model"] != b["model"] and a["model"] in linked and b["model"] in linked:
            linked[a["model"]].add(b["model"])
            linked[b["model"]].add(a["model"])
    for mid, m in M.items():
        if sorted(linked[mid]) != m["linked_models"]:
            errors.append(f"model {mid}: linked_models must be {sorted(linked[mid])}")
    return errors


# ---------------------------------------------------------------- level data (format 3.0)

LEVEL_FORMAT = "org-model-map-level"
LEVEL_VERSION = "3.0"
LEVEL_TOP = ["format", "format_version", "folder", "model", "boundaries", "entities", "far_entities",
             "relationships", "placeholders", "classes", "class_homes", "warnings"]
LEVEL_FIELDS = {
    "boundaries": FIELDS["boundaries"],
    "entities": {**FIELDS["entities"], **FIELDS_21["entities"], "home": OSTR},
    "far_entities": {"id": STR, "model": STR, "name": STR, "class": OSTR},
    "relationships": FIELDS["relationships"],
    "placeholders": FIELDS_21["placeholders"],
    "classes": {"class": STR, "properties": LIST, "operations": LIST},
    "class_homes": CLASS_HOME,
}


def validate_level(doc):
    """Problems with one level's data (references/level-data-format.md); an empty list means it is valid."""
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
        errors.append("folder must be a string")
    if not isinstance(doc["warnings"], list) or not all(isinstance(w, str) for w in doc["warnings"]):
        errors.append("warnings must be an array of strings")
    model_fields = {**FIELDS["models"], **FIELDS_21["models"], "child_boundaries": OBJ}
    if not _shape(doc["model"], model_fields, "model", errors):
        return errors
    for name, fields in LEVEL_FIELDS.items():
        if not isinstance(doc[name], list):
            errors.append(f"{name} must be an array")
            continue
        for i, o in enumerate(doc[name]):
            _shape(o, fields, f"{name}[{i}]", errors)
    if errors:
        return errors
    m = doc["model"]
    B = {b["id"]: b for b in doc["boundaries"]}
    E = {e["id"]: e for e in doc["entities"]}
    F = {e["id"]: e for e in doc["far_entities"]}
    for name, key in (("far_entities", "id"), ("relationships", "id"), ("placeholders", "id"), ("classes", "class")):
        values = [o[key] for o in doc[name]]
        if values != sorted(values) or len(set(values)) != len(values):
            errors.append(f"{name} must be sorted by {key}, without repeats")
    if len(E) != len(doc["entities"]):
        errors.append("entities must not repeat")
    if m["boundaries"] != [b["id"] for b in doc["boundaries"]]:
        errors.append("model.boundaries must list the boundaries in order")
    if m["entities"] != [e["id"] for e in doc["entities"]]:
        errors.append("model.entities must list the entities in order")
    for b in doc["boundaries"]:
        if b["model"] != m["id"]:
            errors.append(f"boundary {b['id']}: model must be {m['id']}")
        for eid in b["entities"]:
            if eid not in E or E[eid]["boundary"] != b["id"]:
                errors.append(f"boundary {b['id']}: entity {eid} is not an entity in that box")
    for e in doc["entities"]:
        if e["model"] != m["id"]:
            errors.append(f"entity {e['id']}: model must be {m['id']} (every entity is drawn on this level)")
        if e["boundary"] is not None and e["boundary"] not in B:
            errors.append(f"entity {e['id']}: boundary {e['boundary']} is not a box of this level")
        if e["home"] is not None and (e["properties"] or e["operations"]):
            errors.append(f"entity {e['id']}: an entity defined at another level carries no properties (its home has them)")
        if e["home"] == doc["folder"]:
            errors.append(f"entity {e['id']}: home is this level; it must be null")
    for f in doc["far_entities"]:
        if f["id"] in E:
            errors.append(f"far entity {f['id']}: is drawn on this level")
    for r in doc["relationships"]:
        ends = [x for x in (r["source_entity"], r["target_entity"]) if x is not None]
        if not any(x in E for x in ends):
            errors.append(f"relationship {r['id']}: no end is drawn on this level")
        for x in ends:
            if x not in E and x not in F:
                errors.append(f"relationship {r['id']}: end {x} is neither an entity nor a far entity")
    if sorted(m["child_boundaries"]) != sorted(m["children"]):
        errors.append("model.child_boundaries must name the box of every child, and only the children")
    for child, box in m["child_boundaries"].items():
        if box is not None and box not in B:
            errors.append(f"model.child_boundaries: {child} is in {box}, which is not a box of this level")
    for p in doc["placeholders"]:
        if p["model"] != m["id"] or p["id"] not in m["placeholders"]:
            errors.append(f"placeholder {p['id']}: must belong to this level's model")
    return errors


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
