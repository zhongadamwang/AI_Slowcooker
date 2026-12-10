"""Build or refresh hierarchy-metadata.json (schema 1.3) for an orgModel process folder.

Reads the sequence diagrams in the process's collaboration.md and in every
[NN]-[Name]Boundary sub-folder, and writes [process-folder]/hierarchy-metadata.json.
Safe to rerun: when nothing in the orgModel changed, the file is left byte-for-byte
unchanged. See ../references/build-refresh.md for the rules.

Usage:
  python3 build_metadata.py PROCESS_FOLDER [PROCESS_FOLDER ...]   build or refresh
  python3 build_metadata.py --check PROCESS_FOLDER ...            exit 1 if any file is missing or stale
  python3 build_metadata.py --index ORGMODEL_FOLDER               refresh every process and ORGMODEL_FOLDER/hierarchy-index.json
"""
import argparse
import datetime
import json
import re
import sys
from pathlib import Path

from metadata_schema import validate

SCHEMA_VERSION = "1.3"
METADATA_FILE = "hierarchy-metadata.json"
BOUNDARY_FOLDER = re.compile(r"^\d{2}-([A-Za-z][A-Za-z0-9]*)Boundary$")
TYPES = ("actor", "boundary", "control", "entity")
DEFAULT_THRESHOLDS = {"level_0_max_interactions": 7, "level_n_max_interactions": 12,
                      "decomposition_candidate_min_interactions": 5}
PLACEHOLDER_LABELS = {"to be defined", "tbd"}
CSS_COLORS = set("""aliceblue antiquewhite aqua aquamarine azure beige bisque black blanchedalmond blue blueviolet brown
burlywood cadetblue chartreuse chocolate coral cornflowerblue cornsilk crimson cyan darkblue darkcyan darkgoldenrod
darkgray darkgreen darkgrey darkkhaki darkmagenta darkolivegreen darkorange darkorchid darkred darksalmon darkseagreen
darkslateblue darkslategray darkslategrey darkturquoise darkviolet deeppink deepskyblue dimgray dimgrey dodgerblue
firebrick floralwhite forestgreen fuchsia gainsboro ghostwhite gold goldenrod gray green greenyellow grey honeydew
hotpink indianred indigo ivory khaki lavender lavenderblush lawngreen lemonchiffon lightblue lightcoral lightcyan
lightgoldenrodyellow lightgray lightgreen lightgrey lightpink lightsalmon lightseagreen lightskyblue lightslategray
lightslategrey lightsteelblue lightyellow lime limegreen linen magenta maroon mediumaquamarine mediumblue mediumorchid
mediumpurple mediumseagreen mediumslateblue mediumspringgreen mediumturquoise mediumvioletred midnightblue mintcream
mistyrose moccasin navajowhite navy oldlace olive olivedrab orange orangered orchid palegoldenrod palegreen
paleturquoise palevioletred papayawhip peachpuff peru pink plum powderblue purple rebeccapurple red rosybrown royalblue
saddlebrown salmon sandybrown seagreen seashell sienna silver skyblue slateblue slategray slategrey snow springgreen
steelblue tan teal thistle tomato transparent turquoise violet wheat white whitesmoke yellow yellowgreen""".split())

FENCE = re.compile(r"```mermaid[^\n]*\n(.*?)```", re.S)
BOX = re.compile(r"^\s*box\b\s*(.*?)\s*$")
END = re.compile(r"^\s*end\s*$")
BLOCK_START = re.compile(r"^\s*(loop|alt|opt|par|critical|break|rect|else|and|option)\b")
DECL = re.compile(r"^\s*(participant|actor)\s+([^\s@]+?)(?:@(\{.*\}))?(?:\s+as\s+(.+?))?\s*$")
STEREOTYPES = re.compile(r"^\s*%%\s*Stereotypes\s*:\s*(.*)$", re.I)
DECOMPOSITION = re.compile(r"%%\s*Decomposition\s*:\s*(\S+)\s*(?:→|->)\s*(\S+?)/collaboration\.md", re.I)
MESSAGE = re.compile(r"^\s*([^\s:>-]+?)\s*(?:-->>|->>|-->|->|--x|-x|--\)|-\))\s*[+-]?\s*([^\s:]+?)\s*:")


def split_box(rest):
    """Return (color, label) from the text after `box`."""
    color = None
    m = re.match(r"((?:rgba?|hsla?)\([^)]*\)|#[0-9a-fA-F]{3,8})\s*(.*)$", rest)
    if m:
        color, rest = m.group(1), m.group(2)
    else:
        first, _, remainder = rest.partition(" ")
        if first.lower() in CSS_COLORS and remainder.strip():
            color, rest = first, remainder
    label = rest.strip()
    if len(label) >= 2 and label[0] == label[-1] and label[0] in "\"'":
        label = label[1:-1]
    return color, label or None


def unquote(text):
    text = text.strip()
    if len(text) >= 2 and text[0] == text[-1] and text[0] in "\"'":
        return text[1:-1]
    return text


def parse_diagram(body):
    """Parse one sequenceDiagram body: participants (in order), boxes, messages."""
    stereotypes, participants, boxes, messages = {}, [], [], []
    box, depth = None, 0  # depth counts loop/alt/... blocks so their `end` is not taken for a box end
    for line in body.splitlines():
        m = STEREOTYPES.match(line)
        if m:
            for pair in re.split(r"[|,]", m.group(1)):
                if "=" in pair:
                    alias, typ = (s.strip() for s in pair.split("=", 1))
                    if typ.lower() in TYPES:
                        stereotypes[alias] = typ.lower()
            continue
        stripped = line.strip()
        if not stripped or stripped.startswith("%%"):
            continue
        m = BOX.match(line)
        if m and depth == 0 and box is None:
            color, label = split_box(m.group(1))
            box = {"label": label, "color": color, "participants": []}
            boxes.append(box)
            continue
        if BLOCK_START.match(line):
            if not re.match(r"^\s*(else|and|option)\b", line):
                depth += 1
            continue
        if END.match(line):
            if depth:
                depth -= 1
            elif box is not None:
                box = None
            continue
        m = DECL.match(line)
        if m:
            keyword, alias, attrs, label = m.groups()
            typ, text = None, None
            if attrs:
                try:
                    meta = json.loads(attrs)
                    typ, text = meta.get("type"), meta.get("label") or meta.get("alias")
                except ValueError:
                    pass
            if label:
                text = unquote(label)
            if keyword == "actor":
                typ = typ or "actor"
            participants.append({"id": alias, "label": text or alias, "type": typ,
                                 "box": box["label"] if box else None})
            if box is not None:
                box["participants"].append(alias)
            continue
        m = MESSAGE.match(line)
        if m:
            messages.append((m.group(1), m.group(2)))
    for p in participants:
        if p["type"] not in TYPES:
            p["type"] = stereotypes.get(p["id"], p["type"])
    return participants, boxes, messages


def parse_collaboration(path):
    """Merge every sequence diagram in a collaboration.md into one participant list."""
    text = path.read_text(encoding="utf-8")
    warnings, merged, order, boxes, messages = [], {}, [], {}, []
    for block in FENCE.findall(text):
        if not block.lstrip().startswith("sequenceDiagram"):
            continue
        parts, dboxes, msgs = parse_diagram(block)
        messages.extend(msgs)
        for b in dboxes:
            if b["label"] is None:
                warnings.append(f"{path}: a box has no label; its participants are recorded as outside every box")
                for pid in b["participants"]:
                    for p in parts:
                        if p["id"] == pid:
                            p["box"] = None
                continue
            entry = boxes.setdefault(b["label"], {"label": b["label"], "color": b["color"], "participants": []})
            entry["color"] = entry["color"] or b["color"]
        for p in parts:
            if p["label"].strip().lower() in PLACEHOLDER_LABELS:
                warnings.append(f"{path}: skipped template placeholder participant {p['id']!r}")
                continue
            if p["type"] not in TYPES:
                warnings.append(f"{path}: {p['id']!r} has no stereotype; typed as control (the documented default)")
                p["type"] = "control"
            if p["id"] not in merged:
                merged[p["id"]] = p
                order.append(p["id"])
                if p["box"]:
                    boxes[p["box"]]["participants"].append(p["id"])
                continue
            first = merged[p["id"]]
            for field in ("label", "type", "box"):
                if p[field] != first[field]:
                    warnings.append(f"{path}: {p['id']!r} has {field} {p[field]!r} in one diagram and "
                                    f"{first[field]!r} in another; kept {first[field]!r}")
    decompositions = {folder: name for name, folder in DECOMPOSITION.findall(text)}
    return [merged[k] for k in order], list(boxes.values()), messages, decompositions, warnings


def pascal(text):
    return "".join(w[:1].upper() + w[1:] for w in re.split(r"[^A-Za-z0-9]+", text) if w)


def log_decompositions(folder):
    """Map boundary folder name -> participant from folder-creation.log, if present."""
    log = folder / "folder-creation.log"
    found, current = {}, None
    if log.exists():
        for line in log.read_text(encoding="utf-8").splitlines():
            m = re.search(r"CREATED\s+(\S+?)/?\s*$", line)
            if m:
                current = m.group(1)
            m = re.search(r"Decomposed:\s*(\S+)", line)
            if m and current:
                found[current] = m.group(1)
    return found


def build(process_dir, existing=None):
    """Return (document, warnings) for a process folder. `existing` is the current file's content, if any."""
    process_dir = Path(process_dir)
    existing = existing or {}
    old_nodes = existing.get("nodes", {})
    warnings, nodes, box_map, level_messages = [], {}, {}, {}
    root_collab = process_dir / "collaboration.md"
    if not root_collab.exists():
        raise FileNotFoundError(f"{root_collab} does not exist")

    def add_model(folder, rel, parent_key, level, inherited):
        """Add the participants of the model in `folder`; return their node keys."""
        source = f"{rel}/collaboration.md" if rel else "collaboration.md"
        parts, boxes, messages, decomps, warns = parse_collaboration(folder / "collaboration.md")
        warnings.extend(warns)
        level_messages[level] = level_messages.get(level, 0) + len(messages)
        keys, renamed = [], {}
        for p in parts:
            if p["id"] in inherited:
                continue  # declared again from the level above (parent control, shared actors)
            key = p["id"]
            if key in nodes:
                key = f"{parent_key}.{p['id']}"
                warnings.append(f"{source}: id {p['id']!r} is already used elsewhere in the tree; recorded as {key!r}")
            renamed[p["id"]] = key
            old = old_nodes.get(key, {})
            node = {k: v for k, v in old.items()}  # keep fields this builder does not own
            node.update({"id": key, "label": p["label"], "type": p["type"], "level": level,
                         "status": "available" if p["type"] == "control" else "leaf",
                         "folder": None, "parent_id": parent_key, "children": [], "source_diagram": source,
                         "decomposition_link": None, "box_boundary": p["box"]})
            if p["type"] != "entity":
                node.pop("domain_class", None)
            node["complexity_metrics"] = None
            node["_interactions"] = sum(1 for a, b in messages if p["id"] in (a, b))
            node["_participants"] = len(parts)
            node["_nesting"] = 1 if boxes else 0
            nodes[key] = node
            keys.append(key)
        if boxes:
            box_map[source] = [{"label": b["label"], "color": b["color"],
                                "participants": [renamed[x] for x in b["participants"] if x in renamed]} for b in boxes]
        # decomposed children
        from_log = log_decompositions(folder)
        by_folder = {Path(n["folder"]).name: k for k, n in old_nodes.items() if n.get("folder")}
        for sub in sorted(p for p in folder.iterdir() if p.is_dir()):
            m = BOUNDARY_FOLDER.match(sub.name)
            if not m:
                continue
            if not (sub / "collaboration.md").exists():
                warnings.append(f"{sub}: boundary folder has no collaboration.md; skipped")
                continue
            target = decomps.get(sub.name) or from_log.get(sub.name)
            target = renamed.get(target, target)
            if target not in keys:
                old_key = by_folder.get(sub.name)
                target = old_key if old_key in keys else None
            if target is None:
                wanted = m.group(1).lower()
                matches = [k for k in keys if nodes[k]["id"].split(".")[-1].lower() == wanted
                           or pascal(nodes[k]["label"]).lower() == wanted]
                target = matches[0] if len(matches) == 1 else None
            if target is None:
                warnings.append(f"{sub}: no participant of {source} matches this folder; add "
                                f"'%% Decomposition: <participant> → {sub.name}/collaboration.md' to the parent diagram")
                continue
            parent = nodes[target]
            if parent["type"] != "control":
                warnings.append(f"{sub}: decomposes {target!r}, which is a {parent['type']} (only control participants should be decomposed)")
            sub_rel = f"{rel}/{sub.name}" if rel else sub.name
            parent.update({"status": "decomposed", "folder": sub_rel,
                           "decomposition_link": f"{sub_rel}/collaboration.md"})
            parent["children"] = add_model(sub, sub_rel, target, level + 1, inherited | set(keys) | {target})
        return keys

    add_model(process_dir, "", None, 0, set())

    thresholds = dict(DEFAULT_THRESHOLDS)
    thresholds.update({k: v for k, v in existing.get("complexity_thresholds", {}).items() if k in DEFAULT_THRESHOLDS})
    counts = {k: n.pop("_interactions") for k, n in nodes.items()}
    for key, node in nodes.items():
        participants, nesting = node.pop("_participants"), node.pop("_nesting")
        if node["type"] != "control":
            continue
        interactions = counts[key]
        limit = thresholds["level_0_max_interactions"] if node["level"] == 0 else thresholds["level_n_max_interactions"]
        warning = "critical" if interactions > limit else "advisory" if interactions > 0.8 * limit else "none"
        node["complexity_metrics"] = {
            "interaction_count": interactions, "participant_count": participants, "nesting_depth": nesting,
            "complexity_warning": warning,
            "decomposition_candidates": [c for c in node["children"]
                                         if nodes[c]["type"] == "control" and nodes[c]["status"] == "available"
                                         and counts[c] >= thresholds["decomposition_candidate_min_interactions"]],
        }
    doc = assemble(process_dir, existing, nodes, box_map, level_messages, thresholds)
    return doc, list(dict.fromkeys(warnings))


def assemble(process_dir, existing, nodes, box_map, level_messages, thresholds):
    values = list(nodes.values())
    by_level = {}
    for n in values:
        by_level[str(n["level"])] = by_level.get(str(n["level"]), 0) + 1
    max_depth = max((n["level"] for n in values), default=0)
    stats = {
        "total_nodes": len(values),
        "max_depth": max_depth,
        "leaf_count": sum(1 for n in values if not n["children"]),
        "decomposed_count": sum(1 for n in values if n["status"] == "decomposed"),
        "available_count": sum(1 for n in values if n["status"] == "available"),
        "boundary_count": sum(1 for n in values if n["type"] == "boundary"),
        "box_boundary_count": sum(len(v) for v in box_map.values()),
        "nodes_by_level": by_level,
        "breadth_at_deepest_level": by_level.get(str(max_depth), 0),
        "scale_management": {
            "critical_warnings": [n["id"] for n in values if (n["complexity_metrics"] or {}).get("complexity_warning") == "critical"],
            "advisory_warnings": [n["id"] for n in values if (n["complexity_metrics"] or {}).get("complexity_warning") == "advisory"],
            "decomposition_candidates": [c for n in values for c in (n["complexity_metrics"] or {}).get("decomposition_candidates", [])],
            "total_interactions_by_level": {str(k): v for k, v in sorted(level_messages.items())},
        },
    }
    name = re.sub(r"^\d+\s*-\s*", "", process_dir.name)
    root = dict(existing.get("root_process") or {})
    root.setdefault("id", re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-"))
    root.setdefault("name", name)
    root["folder"] = process_dir.name
    root["level"] = 0
    doc = {"schema_version": SCHEMA_VERSION, "root_process": root,
           "generated_at": existing.get("generated_at"), "last_updated": existing.get("last_updated"),
           "complexity_thresholds": thresholds, "nodes": nodes}
    if box_map:
        doc["box_boundaries"] = box_map
    doc["hierarchy_statistics"] = stats
    for key, value in existing.items():  # keep top-level fields this builder does not own
        if key not in doc and key not in ("box_boundaries",):
            doc[key] = value
    return doc


def comparable(doc):
    return {k: v for k, v in doc.items() if k not in ("generated_at", "last_updated")}


def refresh(process_dir, check=False, now=None):
    """Build and, unless `check`, write the file. Returns (status, warnings, errors)."""
    process_dir = Path(process_dir)
    path = process_dir / METADATA_FILE
    existing = json.loads(path.read_text(encoding="utf-8")) if path.exists() else None
    doc, warnings = build(process_dir, existing)
    errors = validate(doc)
    if errors:
        return "invalid", warnings, errors
    if existing is not None and comparable(existing) == comparable(doc):
        return "unchanged", warnings, []
    if check:
        return ("missing" if existing is None else "stale"), warnings, []
    stamp = now or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    doc["generated_at"] = doc["generated_at"] or stamp
    doc["last_updated"] = stamp
    path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return ("created" if existing is None else "updated"), warnings, []


INDEX_FILE = "hierarchy-index.json"


def build_index(orgmodel_dir):
    """Return the orgModel-level index of process metadata files (G-05)."""
    orgmodel_dir = Path(orgmodel_dir)
    processes, skipped = [], []
    for proc in sorted(p for p in orgmodel_dir.iterdir() if p.is_dir()):
        meta = proc / METADATA_FILE
        if not any(proc.iterdir()):
            continue  # empty folders are not tracked by git, so listing them would make the index machine-specific
        if not (proc / "collaboration.md").exists():
            skipped.append({"folder": proc.name, "reason": "no collaboration.md"})
            continue
        doc = json.loads(meta.read_text(encoding="utf-8")) if meta.exists() else {}
        processes.append({"folder": proc.name, "name": (doc.get("root_process") or {}).get("name"),
                          "metadata": f"{proc.name}/{METADATA_FILE}" if meta.exists() else None,
                          "schema_version": doc.get("schema_version"),
                          "total_nodes": (doc.get("hierarchy_statistics") or {}).get("total_nodes"),
                          "last_updated": doc.get("last_updated")})
    return {"index_version": "1.0", "description": "Every orgModel process and its hierarchy-metadata.json, "
            "written by hierarchy-management build_metadata.py --index.", "processes": processes, "skipped": skipped}


def write_index(orgmodel_dir):
    path = Path(orgmodel_dir) / INDEX_FILE
    text = json.dumps(build_index(orgmodel_dir), indent=2, ensure_ascii=False) + "\n"
    if path.exists() and path.read_text(encoding="utf-8") == text:
        return "unchanged"
    status = "updated" if path.exists() else "created"
    path.write_text(text, encoding="utf-8")
    return status


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("folders", nargs="*", help="orgModel process folders")
    parser.add_argument("--check", action="store_true", help="report missing or stale files without writing")
    parser.add_argument("--index", metavar="ORGMODEL_FOLDER", help="refresh every process in this folder and its index")
    args = parser.parse_args(argv)
    folders = list(args.folders)
    if args.index:
        folders += [str(p) for p in sorted(Path(args.index).iterdir()) if p.is_dir()]
    if not folders:
        parser.error("give process folders or --index")
    failed = False
    for folder in folders:
        try:
            status, warnings, errors = refresh(folder, check=args.check)
        except FileNotFoundError as exc:
            print(f"SKIP {folder}: {exc}")
            continue
        print(f"{status.upper():9} {Path(folder) / METADATA_FILE}")
        for w in warnings:
            print(f"  WARN  {w}")
        for e in errors:
            print(f"  ERROR {e}")
        failed |= status == "invalid" or (args.check and status in ("missing", "stale"))
    if args.index:
        index = Path(args.index) / INDEX_FILE
        if args.check:
            current = index.read_text(encoding="utf-8") if index.exists() else None
            fresh = json.dumps(build_index(args.index), indent=2, ensure_ascii=False) + "\n"
            status = "unchanged" if current == fresh else ("missing" if current is None else "stale")
            failed |= status != "unchanged"
        else:
            status = write_index(args.index)
        print(f"{status.upper():9} {index}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
