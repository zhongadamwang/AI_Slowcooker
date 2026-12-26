"""Build Org Model Map data (format 2.1) from the orgModel.

Reads OrgDocument/orgModel/hierarchy-index.json (index 1.1: the name of every process and
sub-model, from its main.md heading), each process's hierarchy-metadata.json (schema 1.3 or 1.4: dispositions and class owners) and the domain-model.md class diagrams beside each model's collaboration.md,
and writes one JSON document in the format of references/map-data-format.md.

Usage:
  python3 build_map_data.py [--orgmodel DIR] [--repo-root DIR] [--root-name NAME] [--out FILE] [--check]

  --orgmodel   orgModel folder (default: OrgDocument/orgModel)
  --repo-root  paths in the output are relative to it (default: two levels above --orgmodel)
  --root-name  display name of the Level 0 model that holds every process (default: Organisation)
  --out        file to write; without it the document is printed
  --check      do not write; exit 1 if --out is missing or differs apart from generated_at

Problems the builder finds (an entity with no class, an unreadable class-diagram line, ...)
are listed in the document's `warnings` and printed to stderr. The exit code is 1 when the
result does not pass map_format.validate, 0 otherwise.
"""
import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from map_format import FORMAT, VERSION, validate  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "edps-hierarchy-management" / "scripts"))
from build_metadata import ORGANIZATION_DOMAIN_MODEL, organization_master_data  # noqa: E402

# ---------------------------------------------------------------- class diagrams

VIS = {"+": "public", "-": "private", "#": "protected", "~": "package"}
# arrow -> (kind, True when the left-hand class is the source end)
ARROWS = {
    "<|--": ("inheritance", False), "--|>": ("inheritance", True),
    "<|..": ("realization", False), "..|>": ("realization", True),
    "*--": ("composition", True), "--*": ("composition", False),
    "o--": ("aggregation", True), "--o": ("aggregation", False),
    "<-->": ("association", True), "-->": ("association", True), "<--": ("association", False),
    "..>": ("dependency", True), "<..": ("dependency", False),
    "--": ("link", True), "..": ("link", True),
}
_ARROW_RE = "|".join(re.escape(a) for a in sorted(ARROWS, key=len, reverse=True))
NAME = r"[A-Za-z_][\w]*(?:~[^~]*~)?"
REL_RE = re.compile(rf'^({NAME})(?:\s+"([^"]*)")?\s+({_ARROW_RE})\s+(?:"([^"]*)"\s+)?({NAME})\s*(?::\s*(.*))?$')
CLASS_RE = re.compile(rf'^class\s+({NAME})(?:\["[^"]*"\])?(?::::\w+)?\s*(\{{)?\s*(\}})?\s*$')
MEMBER_RE = re.compile(rf'^({NAME})\s*:\s*(.+)$')
IGNORED = re.compile(r'^(classDiagram(-v2)?|direction\s+\w+|classDef\s|cssClass\s|style\s|click\s|link\s|'
                     r'callback\s|note\b|<<[^>]*>>|%%|---|title\s|accTitle|accDescr|namespace\s|\})')


def _bare(name):
    return re.sub(r"~[^~]*~$", "", name)


def parse_member(text):
    """One class-body line -> ('attr', dict) | ('op', str) | None."""
    text = text.strip()
    if not text or text.startswith("<<") or text.startswith("%%"):
        return None
    vis = "public"
    if text[0] in VIS:
        vis, text = VIS[text[0]], text[1:].strip()
    text = text.rstrip("$*").strip()
    if "(" in text:
        return "op", text
    if ":" in text:
        name, typ = (s.strip() for s in text.split(":", 1))
    else:
        parts = text.split()
        name, typ = (parts[-1], " ".join(parts[:-1])) if len(parts) > 1 else (text, None)
    return "attr", {"name": name, "type": typ or None, "visibility": vis, "description": None}


def mermaid_blocks(text):
    return re.findall(r"```mermaid[^\n]*\n(.*?)```", text, re.S)


def parse_class_diagrams(text):
    """Return (classes, relationships, problems) from every classDiagram block in a document.

    classes: {name: {"properties": [...], "operations": [...]}} in declaration order.
    relationships: [{kind, label, source_class, target_class, source_cardinality, target_cardinality}],
    normalised so the source is the pointing, specialised or whole end.
    problems: lines that could not be read, as "line text".
    """
    classes, rels, problems = {}, [], []

    def cls(name):
        return classes.setdefault(_bare(name), {"properties": [], "operations": []})

    def add_member(name, member):
        got = parse_member(member)
        if got:
            kind, value = got
            cls(name)["properties" if kind == "attr" else "operations"].append(value)

    for block in mermaid_blocks(text):
        lines = [ln.strip() for ln in block.splitlines()]
        first = next((ln for ln in lines if ln and not ln.startswith("%%")), "")
        if not first.startswith("classDiagram"):
            continue
        body_of = None
        for ln in lines:
            if not ln:
                continue
            if body_of is not None:
                if ln.startswith("}"):
                    body_of = None
                else:
                    add_member(body_of, ln)
                continue
            m = CLASS_RE.match(ln)
            if m:
                cls(m.group(1))
                if m.group(2) and not m.group(3):
                    body_of = m.group(1)
                continue
            m = REL_RE.match(ln)
            if m:
                left, lcard, arrow, rcard, right, label = m.groups()
                kind, left_is_source = ARROWS[arrow]
                ends = [(_bare(left), lcard), (_bare(right), rcard)]
                if not left_is_source:
                    ends.reverse()
                rels.append({"kind": kind, "label": (label or "").strip() or None,
                             "source_class": ends[0][0], "target_class": ends[1][0],
                             "source_cardinality": ends[0][1], "target_cardinality": ends[1][1]})
                continue
            if IGNORED.match(ln):
                continue
            m = MEMBER_RE.match(ln)
            if m:
                add_member(m.group(1), m.group(2))
                continue
            problems.append(ln)
    return classes, rels, problems


# ---------------------------------------------------------------- build

def _rel(path, root):
    return Path(os.path.relpath(path, root)).as_posix()


ROOT_ID = "organisation"


def build(orgmodel_dir, repo_root=None, now=None, root_name="Organisation", only=None):
    """Return (document, warnings). The document is not validated here. With `only` (a set of process folders),
    only those processes are read; the Organisation model then lists only them."""
    org = Path(orgmodel_dir).resolve()
    root = Path(repo_root).resolve() if repo_root else org.parent.parent
    warnings = []
    sources, models, boundaries, entities, placeholders, rel_specs, class_homes = [], [], [], [], [], [], {}
    index_path = org / "hierarchy-index.json"
    index = json.loads(index_path.read_text(encoding="utf-8"))
    sources.append({"path": _rel(index_path, root), "kind": "index", "process": None, "last_updated": None})
    parsed_docs = {}
    organisation = {"id": ROOT_ID, "name": root_name, "process": None, "level": 0, "parent": None,
                    "children": [], "boundary": None, "diagram": None, "domain_model": None,
                    "boundaries": [], "entities": [], "placeholders": [], "_classdoc": None}

    def domain_model(model, process_key):
        """Classes of a model's domain-model.md, parsed once; None when the file is absent. The Organisation model's
        is the organization's own domain model, which defines organization master data."""
        path = model["_dir"] / "domain-model.md"
        if not path.is_file():
            return None
        if path not in parsed_docs:
            classes, rels, problems = parse_class_diagrams(path.read_text(encoding="utf-8"))
            parsed_docs[path] = (classes, rels)
            sources.append({"path": _rel(path, root), "kind": "domain-model", "process": process_key,
                            "last_updated": None})
            warnings.extend(f"{_rel(path, root)}: could not read class-diagram line '{p}'" for p in problems)
        return parsed_docs[path]

    organisation["_dir"] = org
    organisation["_classdoc"] = domain_model(organisation, None)
    if organisation["_classdoc"]:
        organisation["domain_model"] = _rel(org / ORGANIZATION_DOMAIN_MODEL, root)
    org_master = set(organization_master_data(org))  # classes the Organization owns, referenced by every process

    for entry in index["processes"]:
        if only is not None and entry["folder"] not in only:
            continue
        meta_path = org / entry["metadata"]
        if not meta_path.is_file():
            warnings.append(f"{_rel(meta_path, root)}: listed in the index but missing")
            continue
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        proc_dir = meta_path.parent
        rp = meta["root_process"]
        pkey = rp["id"]
        # model names come from the index (each model's main.md heading); folders are numbers only
        index_names = {m["path"]: m["name"] for m in entry.get("models", [])}
        sources.append({"path": _rel(meta_path, root), "kind": "hierarchy-metadata", "process": pkey,
                        "last_updated": meta.get("last_updated")})
        nodes = meta.get("nodes", {})
        boxes = meta.get("box_boundaries", {})

        # models: the process, then every decomposed node, keyed by their diagram path
        proc_models = {}
        if pkey == ROOT_ID:
            warnings.append(f"{_rel(meta_path, root)}: process key '{pkey}' clashes with the Organisation model id")
        root_model = {"id": pkey, "name": entry.get("name") or rp["name"], "process": pkey, "level": 1, "parent": ROOT_ID,
                      "children": [], "boundary": None, "_diagram": "collaboration.md", "_dir": proc_dir}
        organisation["children"].append(pkey)
        proc_models[None] = root_model
        for key, n in nodes.items():
            if n.get("status") == "decomposed" and n.get("decomposition_link"):
                link = n["decomposition_link"]
                name = index_names.get(f"{entry['folder']}/{n.get('folder')}")
                if name is None:
                    warnings.append(f"{pkey}/{key}: model {entry['folder']}/{n.get('folder')} is not named in "
                                    f"{_rel(index_path, root)}; using the participant label '{n['label']}'. "
                                    "Refresh the index with edps-hierarchy-management (build_metadata.py --index)")
                    name = n["label"]
                proc_models[key] = {"id": f"{pkey}/{key}", "name": name, "process": pkey,
                                    "level": n["level"] + 2, "_parent_key": n.get("parent_id"),
                                    "children": [], "_box": n.get("box_boundary"), "_diagram": link,
                                    "_dir": (proc_dir / link).parent}
        for key, m in proc_models.items():
            if key is None:
                continue
            parent = proc_models.get(m.pop("_parent_key"))
            if parent is None:
                warnings.append(f"{m['id']}: its parent model is not in the metadata")
                parent = root_model
            m["parent"] = parent["id"]
            parent["children"].append(m["id"])
            box = m.pop("_box")
            m["boundary"] = f"{parent['id']}#{box}" if box else None
        by_diagram = {m["_diagram"]: m for m in proc_models.values()}

        for m in proc_models.values():
            dm = m["_dir"] / "domain-model.md"
            m["diagram"] = _rel(proc_dir / m["_diagram"], root)
            m["domain_model"] = _rel(dm, root) if dm.is_file() else None
            m["boundaries"], m["entities"], m["placeholders"], m["_classdoc"] = [], [], [], domain_model(m, pkey)
            # class owners recorded in the model's domain-model.md (schema 1.4 domain_classes); the
            # organization owns master data
            rows = meta.get("domain_classes", {}).get(Path(os.path.relpath(dm, proc_dir)).as_posix(), [])
            m["_owners"] = {c["name"]: c.get("owner") or ("Organization" if c.get("master_data") else None) for c in rows}
            for c in rows:  # a class's home: the model whose entities table defines it (the highest, if several do)
                old = class_homes.get((pkey, c["name"]))
                if old is None or m["level"] < old["_level"]:
                    class_homes[(pkey, c["name"])] = {"class": c["name"], "process": pkey, "model": m["id"],
                                                      "_level": m["level"]}

        alias_to_key = {(n.get("source_diagram"), key.split(".")[-1]): key for key, n in nodes.items()}

        # placeholders: controls whose decomposition is planned (schema 1.4 disposition)
        for key, n in nodes.items():
            if n.get("type") != "control" or n.get("status") == "decomposed" or n.get("disposition") != "planned":
                continue
            model = by_diagram.get(n.get("source_diagram"))
            if model is None:
                warnings.append(f"{pkey}/{key}: its diagram {n.get('source_diagram')} is not a model's diagram")
                continue
            box = n.get("box_boundary")
            placeholders.append({"id": f"{pkey}/{key}", "model": model["id"],
                                 "boundary": f"{model['id']}#{box}" if box else None,
                                 "name": n.get("label") or key, "participant": key.split(".")[-1],
                                 "rationale": n.get("disposition_rationale")})
            model["placeholders"].append(f"{pkey}/{key}")
        placeholder_ids = {p["id"] for p in placeholders}

        # entities, in node (diagram) order
        for key, n in nodes.items():
            if n.get("type") != "entity":
                continue
            model = by_diagram.get(n.get("source_diagram"))
            if model is None:
                warnings.append(f"{pkey}/{key}: its diagram {n.get('source_diagram')} is not a model's diagram")
                continue
            box = n.get("box_boundary")
            e = {"id": f"{pkey}/{key}", "model": model["id"], "boundary": f"{model['id']}#{box}" if box else None,
                 "name": n.get("label") or key, "participant": key.split(".")[-1],
                 "class": None, "class_source": None, "properties": [], "operations": [],
                 "owner": None, "placed_under": None}
            wanted = n.get("domain_class") or e["participant"]
            chain, cur = [], model
            while cur is not None:
                chain.append(cur)
                cur = next((p for p in proc_models.values() if p["id"] == cur["parent"]), None)
            if organisation["_classdoc"]:
                chain.append(organisation)  # organization master data
            # the class's definition: in its own model or an ancestor, preferring one with members (a model that
            # references a class draws it by name only), then anywhere in the process (a home below or beside)
            found = [cand for cand in chain if cand["_classdoc"] and wanted in cand["_classdoc"][0]]
            full = [cand for cand in found + [x for x in proc_models.values() if x not in chain]
                    if cand["_classdoc"] and wanted in cand["_classdoc"][0]
                    and (cand["_classdoc"][0][wanted]["properties"] or cand["_classdoc"][0][wanted]["operations"])]
            cand = (full or found or [None])[0]
            if cand:
                c = cand["_classdoc"][0][wanted]
                e.update({"class": wanted, "class_source": cand["domain_model"],
                          "properties": [dict(p) for p in c["properties"]], "operations": list(c["operations"])})
            else:
                via = f"domain_class '{wanted}'" if n.get("domain_class") else f"class named '{wanted}'"
                warnings.append(f"{e['id']}: no domain-model {via} in its process")
            # owner: from the entity's own model's Owner column; an owner that is a decomposed
            # control or a planned one places the entity under that sub-model or placeholder
            owner = model["_owners"].get(e["class"] or wanted) or \
                ("Organization" if (e["class"] or wanted) in org_master else None)
            if owner:
                e["owner"] = owner
                okey = alias_to_key.get((n.get("source_diagram"), owner))
                under = f"{pkey}/{okey}" if okey else None
                if under and (under in model["children"] or under in placeholder_ids) and okey != key:
                    e["placed_under"] = under
            m_entities = model["entities"]
            m_entities.append(e["id"])
            entities.append(e)

        # boundaries
        entity_ids = {e["id"] for e in entities}
        for diagram, box_list in boxes.items():
            model = by_diagram.get(diagram)
            if model is None:
                warnings.append(f"{pkey}: boxes recorded for {diagram}, which is not a model's diagram")
                continue
            for box in box_list:
                bid = f"{model['id']}#{box['label']}"
                if bid in model["boundaries"]:
                    warnings.append(f"{bid}: two boxes with the same label; the second is merged into the first")
                    continue
                members = [f"{pkey}/{alias_to_key.get((diagram, p), p)}" for p in box.get("participants", [])]
                model["boundaries"].append(bid)
                boundaries.append({"id": bid, "model": model["id"], "label": box["label"],
                                   "color": box.get("color"),
                                   "entities": sorted(x for x in members if x in entity_ids),
                                   "participant_count": len(box.get("participants", []))})

        for m in proc_models.values():
            if m["_classdoc"]:
                rel_specs.append((m, pkey, m["_classdoc"][1]))
        for c in org_master:  # organization master data is at home in the Organisation model, for every process
            class_homes[(pkey, c)] = {"class": c, "process": pkey, "model": ROOT_ID, "_level": 0}
        models.extend(proc_models.values())

    models.append(organisation)
    if organisation["_classdoc"]:
        rel_specs.append((organisation, None, organisation["_classdoc"][1]))
    processes = sorted({e["id"].split("/")[0] for e in entities})

    # relationships
    by_class = {}
    for e in entities:
        if e["class"]:
            by_class.setdefault((e["id"].split("/")[0], e["class"]), []).append(e)
    relationships, counts = [], {}
    for model, pkey, rels in rel_specs:
        for r in rels:
            n = counts[(model["id"], r["source_class"], r["target_class"])] = \
                counts.get((model["id"], r["source_class"], r["target_class"]), 0) + 1
            rid = f"{model['id']}:{r['source_class']}->{r['target_class']}:{n}"
            pairs = []  # (id, source entity, target entity)
            for key in ([pkey] if pkey else processes):  # the organization's relationships hold in every process
                srcs = by_class.get((key, r["source_class"])) or [None]
                tgts = by_class.get((key, r["target_class"])) or [None]
                found = [(a, b) for a in srcs for b in tgts if a or b]
                if pkey:
                    pairs += [(rid if len(found) == 1 else f"{rid}@{i}", a, b) for i, (a, b) in enumerate(found, 1)]
                else:  # named by process, so an id does not depend on which other processes were read
                    pairs += [(f"{rid}@{key}" if len(found) == 1 else f"{rid}@{key}.{i}", a, b) for i, (a, b) in enumerate(found, 1)]
            if not pairs:
                continue
            if len(pairs) > 1 and pkey:
                warnings.append(f"{rid}: several entities share a class, so it is repeated {len(pairs)} times")
            for pid, a, b in pairs:
                both = a is not None and b is not None
                relationships.append({
                    "id": pid, "model": model["id"], **r,
                    "source_entity": a and a["id"], "target_entity": b and b["id"],
                    "cross_boundary": both and a["boundary"] != b["boundary"],
                    "cross_model": both and a["model"] != b["model"]})

    linked = {m["id"]: set() for m in models}
    E = {e["id"]: e for e in entities}
    for r in relationships:
        if r["cross_model"]:
            a, b = E[r["source_entity"]]["model"], E[r["target_entity"]]["model"]
            linked[a].add(b)
            linked[b].add(a)
    out_models = []
    for m in models:
        out_models.append({"id": m["id"], "name": m["name"], "process": m["process"], "level": m["level"],
                           "parent": m["parent"], "children": m["children"], "boundary": m["boundary"],
                           "diagram": m["diagram"], "domain_model": m["domain_model"],
                           "boundaries": m["boundaries"], "entities": m["entities"],
                           "placeholders": m["placeholders"], "linked_models": sorted(linked[m["id"]])})
    levels = {}
    for m in out_models:
        levels.setdefault(m["level"], []).append(m["id"])
    now = now or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    doc = {"format": FORMAT, "format_version": VERSION, "generated_at": now,
           "sources": sorted(sources, key=lambda s: s["path"]),
           "models": sorted(out_models, key=lambda m: m["id"]),
           "levels": [{"level": k, "models": sorted(v)} for k, v in sorted(levels.items())],
           "boundaries": sorted(boundaries, key=lambda b: b["id"]),
           "entities": sorted(entities, key=lambda e: e["id"]),
           "relationships": sorted(relationships, key=lambda r: r["id"]),
           "placeholders": sorted(placeholders, key=lambda p: p["id"]),
           "class_homes": [{k: v for k, v in h.items() if k != "_level"} for _, h in sorted(class_homes.items())],
           "warnings": list(dict.fromkeys(warnings))}
    return doc, doc["warnings"]


def same_content(a, b):
    strip = lambda d: {k: v for k, v in d.items() if k != "generated_at"}  # noqa: E731
    return strip(a) == strip(b)


def summary(doc):
    single = sum(not (r["source_entity"] and r["target_entity"]) for r in doc["relationships"])
    return (f"{len(doc['models'])} models on {len(doc['levels'])} level(s), {len(doc['boundaries'])} boundaries, "
            f"{len(doc['entities'])} entities ({sum(bool(e['class']) for e in doc['entities'])} with a class), "
            f"{len(doc['relationships'])} relationships ({single} single-ended), "
            f"{len(doc['placeholders'])} planned placeholder(s), "
            f"{sum(bool(e['owner']) for e in doc['entities'])} entities with an owner, {len(doc['warnings'])} warning(s)")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--orgmodel", default="OrgDocument/orgModel")
    ap.add_argument("--repo-root")
    ap.add_argument("--root-name", default="Organisation")
    ap.add_argument("--out")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)
    doc, warnings = build(args.orgmodel, args.repo_root, root_name=args.root_name)
    problems = validate(doc)
    for w in warnings:
        print(f"WARNING {w}", file=sys.stderr)
    for p in problems:
        print(f"INVALID {p}", file=sys.stderr)
    print(summary(doc), file=sys.stderr)
    if problems:
        return 1
    out = Path(args.out) if args.out else None
    existing = None
    if out and out.is_file():
        existing = json.loads(out.read_text(encoding="utf-8"))
    if args.check:
        if not out:
            ap.error("--check needs --out")
        state = "UNCHANGED" if existing and same_content(existing, doc) else ("STALE" if existing else "MISSING")
        print(f"{state} {out}", file=sys.stderr)
        return 0 if state == "UNCHANGED" else 1
    text = json.dumps(doc, indent=2, ensure_ascii=False) + "\n"
    if not out:
        sys.stdout.write(text)
    elif existing and same_content(existing, doc):
        print(f"UNCHANGED {out}", file=sys.stderr)
    else:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
        print(f"WROTE {out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
