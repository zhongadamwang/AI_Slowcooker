"""Build or refresh hierarchy-metadata.json (schema 1.3 or 1.5) for an orgModel process folder.

Reads the sequence diagrams in the process's collaboration.md and in every sub-model
folder (named by its two-digit number only, e.g. 01/02), and writes
[process-folder]/hierarchy-metadata.json and [process-folder]/hierarchy-index.md.
Also reads each control's '%% Disposition:' comment, and the Owner column of each
domain-model.md entities table and its Exposed from Sub-Domains table (schema 1.5).
Safe to rerun: when nothing in the orgModel changed, the files are left byte-for-byte
unchanged. Folders that still use the old names ([NN] - [Name], [NN]-[Name]Boundary)
are reported and not built; convert them with edps-migration-tools first.
See ../references/build-refresh.md for the rules.

Usage:
  python3 build_metadata.py PROCESS_FOLDER [PROCESS_FOLDER ...]   build or refresh
  python3 build_metadata.py --check PROCESS_FOLDER ...            exit 1 if any file is missing or stale
  python3 build_metadata.py --index ORGMODEL_FOLDER               refresh every process and ORGMODEL_FOLDER/hierarchy-index.json/.md
"""
import argparse
import datetime
import json
import re
import sys
from pathlib import Path

from metadata_schema import DISPOSITION_STATUS, DISPOSITIONS, disposition_counts, disposition_of, validate

SCHEMA_VERSION = "1.3"
SCHEMA_VERSION_1_5 = "1.5"  # written when any 1.4 or 1.5 field (disposition, domain_classes, domain_exposed) is present
FIELDS_1_4 = ("disposition", "disposition_rationale")
METADATA_FILE = "hierarchy-metadata.json"
INDEX_MD = "hierarchy-index.md"
MODEL_FOLDER = re.compile(r"^\d{2}$")  # process and sub-model folders: the two-digit number only
OLD_PROCESS_FOLDER = re.compile(r"^\d{2}\s*-\s*\S.*$")
OLD_BOUNDARY_FOLDER = re.compile(r"^\d{2}-[A-Za-z][A-Za-z0-9]*Boundary$")
HEADING = re.compile(r"^#\s+(.+?)\s*$", re.M)
CONVERT_HINT = ("old folder naming; convert the tree with edps-migration-tools "
                "(see edps-hierarchy-management/references/build-refresh.md)")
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
DISPOSITION = re.compile(r"^\s*%%\s*Disposition\s*:\s*(\S+)\s*(?:→|->)\s*([A-Za-z-]+)\s*(?:(?:—|–|--|-)\s*(.*?))?\s*$", re.I | re.M)
TABLE_ROW = re.compile(r"^\s*\|(.*)\|\s*$")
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


def parse_dispositions(path):
    """{participant: (disposition, rationale)} from '%% Disposition: Id → value — rationale' comments, and warnings."""
    found, warnings = {}, []
    for pid, value, rationale in DISPOSITION.findall(path.read_text(encoding="utf-8")):
        value = value.lower()
        if value not in DISPOSITIONS or value == "decomposed":
            warnings.append(f"{path}: disposition {value!r} for {pid!r} is not one of planned, leaf-by-decision, "
                            "out-of-scope (a decomposed control has a '%% Decomposition:' comment instead); ignored")
            continue
        if pid in found:
            warnings.append(f"{path}: {pid!r} has more than one '%% Disposition:' comment; kept the first")
            continue
        found[pid] = (value, (rationale or "").strip())
    return found, warnings


def _plain(cell):
    """Table cell text without Markdown links, code ticks or emphasis; None when empty or a dash."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", cell)
    text = re.sub(r"[`*_]", "", text).strip()
    return None if text in ("", "-", "—", "–") else text


def markdown_tables(text):
    """Yield (heading, header cells, rows) for every Markdown table outside code fences."""
    heading, lines, in_fence = "", text.splitlines(), False
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
        elif not in_fence:
            m = re.match(r"^#{1,6}\s+(.*?)\s*$", line)
            if m:
                heading = m.group(1)
            elif TABLE_ROW.match(line) and i + 1 < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
                header = [c.strip() for c in TABLE_ROW.match(line).group(1).split("|")]
                rows, i = [], i + 2
                while i < len(lines) and TABLE_ROW.match(lines[i]):
                    rows.append([c.strip() for c in TABLE_ROW.match(lines[i]).group(1).replace("\\|", "\x00").split("|")])
                    i += 1
                yield heading, [_plain(h) or "" for h in header], [[(c or "").replace("\x00", "|") for c in r] for r in rows]
                continue
        i += 1


# References a model cites: an id with one or more prefix parts and a number (R-001, FR-2.1, SCOPE-ABC-001), bare or
# in brackets ([R-001]), or a range of them (R-010 to R-016, [R-010]–[R-016]), optionally named by the project it
# belongs to (PRJ-01 R-003, PRJ-01 [R-003]). A project id alone (PRJ-01) is not a reference.
PROJECT_ID = r"PRJ-\d+"
REF_ID = r"(?!PRJ-\d)[A-Z][A-Z0-9]*(?:-[A-Z][A-Z0-9]*)*-\d+(?:\.\d+)*[a-z]?"
RANGE_SEP = r"\s*(?:to|–|—|\.\.|-)\s*"
REF_END = rf"(?:\[{REF_ID}\]|{REF_ID}\b)"  # one end of a reference: bracketed, or bare up to a word boundary
REF = re.compile(rf"(?<![\w-])(?:{PROJECT_ID}[/:]?\s*)?{REF_END}(?:{RANGE_SEP}{REF_END})?")
SOURCE_REQUIREMENTS = re.compile(r"^\*\*Source Requirements\*\*:\s*(.*)$", re.M)
REF_COLUMN = "source"  # the entities-table column of a class's references
COLUMN_ALIASES = {  # entities-table headings that name the same column
    **dict.fromkeys(["definition", "description", "meaning", "purpose"], "what it is"),
    **dict.fromkeys(["sources", "requirement", "requirements", "requirement refs", "requirements refs",
                     "requirement references", "source requirements", "refs", "reference", "references",
                     "traceability", "trace", "req", "reqs"], REF_COLUMN),
    **dict.fromkeys(["location", "lives in", "stored in", "where"], "where it lives"),
    **dict.fromkeys(["owned by"], "owner"),
    **dict.fromkeys(["defined in"], "defined"),
}


def table_column(heading):
    """The column an entities-table heading names: equivalent headings ('Definition', 'What it is') are one."""
    key = " ".join(re.findall(r"\w+", (_plain(heading) or "").lower()))
    return COLUMN_ALIASES.get(key, key)


def ref_parts(ref):
    """(project, series, first, last) of a reference; first and last are numbers when the ids are numbered."""
    m = re.fullmatch(rf"(?:({PROJECT_ID})[/:]?\s*)?\[?({REF_ID})\]?(?:{RANGE_SEP}\[?({REF_ID})\]?)?", ref)
    project, first, last = m.group(1), m.group(2), m.group(3) or m.group(2)
    series, a = first.rsplit("-", 1)
    b = last.rsplit("-", 1)[1]
    num = (lambda x: int(x) if x.isdigit() else x)
    return project, series, num(a), num(b)


def ref_projects(text, project=None):
    """(reference, project, named) for each reference in text. A reference names its project, or takes it from
    an earlier reference in the same text (PRJ-10 R-014, R-015); otherwise it gets `project` and is not named."""
    out, current = [], None
    for ref in REF.findall(text):
        current = ref_parts(ref)[0] or current
        out.append((ref, current or project, current is not None))
    return out


def model_project(folder):
    """The project a model's Source Requirements lines name (in its domain-model.md, collaboration.md and
    main.md), when they name exactly one; else None."""
    found = set()
    for name in ("domain-model.md", "collaboration.md", "main.md"):
        path = Path(folder) / name
        if path.is_file():
            for line in SOURCE_REQUIREMENTS.findall(path.read_text(encoding="utf-8")):
                found |= set(re.findall(PROJECT_ID, line))
    return found.pop() if len(found) == 1 else None


MASTER_OWNER = "Organization"  # Owner cell of organization master data (entity-placement.md)
ORGANIZATION_DOMAIN_MODEL = "domain-model.md"  # in the orgModel folder: the organization's own domain model


def organization_master_data(orgmodel_dir):
    """Names of the organization master data classes: the rows of the organization's domain-model.md (in the
    orgModel folder, above every process) whose Owner is the Organization. Empty when there is no such file."""
    rows = parse_domain_model(Path(orgmodel_dir) / ORGANIZATION_DOMAIN_MODEL)[0] or []
    return [name for name, owner in rows if (owner or "").lower() == MASTER_OWNER.lower()]



def parse_exposed(text, rel):
    """{class: (home folder or None, reason)} from the 'Exposed from Sub-Domains' table of the domain-model.md of
    model `rel` ("" is the process root); the home is the folder its Home link points to."""
    rows = {}
    for heading, header, body in markdown_tables(text):
        cols = [h.lower() for h in header]
        if not re.search(r"exposed from sub-?domains", heading, re.I) or not cols or cols[0] != "class":
            continue
        for r in body:
            cell = dict(zip(cols, r))
            name = re.sub(r"[`*_]", "", cell.get("class", "")).strip()
            link = re.search(r"\]\(([^)#]+?)/domain-model\.md[^)]*\)", cell.get("home", ""))
            if name:
                home = link.group(1).strip() if link else None
                rows[name] = (f"{rel}/{home}" if rel and home else home, cell.get("exposed because", "").strip(" -—–"))
    return rows


def parse_domain_model(path):
    """(classes, exclusions) from a domain-model.md.

    classes: [(name, owner or None)] from the entities table when it has an Owner column, else None.
    exclusions: [{"class", "reason"}] from a 'Carry-Down Exclusions' table (classes the parent's
    control owns that this model leaves out)."""
    if not path.is_file():
        return None, []
    classes, exclusions = None, []
    for heading, header, rows in markdown_tables(path.read_text(encoding="utf-8")):
        cols = [h.lower() for h in header]
        if re.search(r"carry.?down exclusions", heading, re.I) and "class" in cols and "reason" in cols:
            for r in rows:
                name, reason = _plain(r[cols.index("class")]) if len(r) > cols.index("class") else None, \
                    (r[cols.index("reason")].strip() if len(r) > cols.index("reason") else "")
                if name:
                    exclusions.append({"class": name, "reason": reason})
        elif classes is None and re.search(r"entit|business class", heading, re.I) and cols and cols[0] == "class" \
                and "owner" in cols:
            classes = []
            for r in rows:
                name = _plain(r[0]) if r else None
                owner = _plain(r[cols.index("owner")]) if len(r) > cols.index("owner") else None
                if name:
                    classes.append((name, owner))
    return classes, exclusions


class OldNamingError(Exception):
    """The tree still has folders named with the old convention; nothing is built."""

    def __init__(self, folders):
        self.folders = [str(f) for f in folders]
        super().__init__("; ".join(f"{f}: {CONVERT_HINT}" for f in self.folders))


def is_old_name(name):
    return bool(OLD_PROCESS_FOLDER.match(name) or OLD_BOUNDARY_FOLDER.match(name))


def heading_name(main_md):
    """Model name from a main.md first heading '# NN - Name' (the number is optional); None if absent."""
    if not main_md.is_file():
        return None
    m = HEADING.search(main_md.read_text(encoding="utf-8"))
    if not m:
        return None
    return re.sub(r"^\d{2}\s+-\s+", "", m.group(1)).strip() or None


def log_decompositions(folder):
    """Map sub-model folder name -> participant from the folder-creation.log kept in the parent model folder."""
    log = folder / "folder-creation.log"
    found, current = {}, None
    if log.exists():
        for line in log.read_text(encoding="utf-8").splitlines():
            m = re.search(r"CREATED\s+(\S+?)/?\s*$", line)
            if m:
                current = m.group(1).rstrip("/").split("/")[-1]  # the sub-model folder, e.g. "01"
            m = re.search(r"Decomposed:\s*(\S+)", line)
            if m and current:
                found[current] = m.group(1)
    return found


def build(process_dir, existing=None, drift=None):
    """Return (document, warnings) for a process folder. `existing` is the current file's content, if any.

    `drift`, when given, is a list that receives one message per control whose disposition is
    recorded in the metadata but not in its diagram's '%% Disposition:' comment."""
    process_dir = Path(process_dir)
    existing = existing or {}
    drift = drift if drift is not None else []
    old_nodes = existing.get("nodes", {})
    warnings, nodes, box_map, level_messages, class_map, exposed_map = [], {}, {}, {}, {}, {}
    root_collab = process_dir / "collaboration.md"
    if not root_collab.exists():
        raise FileNotFoundError(f"{root_collab} does not exist")
    old_named = [process_dir] if is_old_name(process_dir.name) else []
    old_named += [p for p in sorted(process_dir.rglob("*")) if p.is_dir() and OLD_BOUNDARY_FOLDER.match(p.name)]
    if old_named:
        raise OldNamingError(old_named)

    def add_model(folder, rel, parent_key, level, inherited):
        """Add the participants of the model in `folder`; return their node keys."""
        source = f"{rel}/collaboration.md" if rel else "collaboration.md"
        parts, boxes, messages, decomps, warns = parse_collaboration(folder / "collaboration.md")
        warnings.extend(warns)
        comments, warns = parse_dispositions(folder / "collaboration.md")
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
            if p["type"] != "control":
                for field in FIELDS_1_4:
                    node.pop(field, None)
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
            if not MODEL_FOLDER.match(sub.name):
                continue  # test-cases, use-case-scripts and other non-model folders
            if not (sub / "collaboration.md").exists():
                warnings.append(f"{sub}: sub-model folder has no collaboration.md; skipped")
                continue
            # The participant a sub-model decomposes comes from the parent's '%% Decomposition:' comment,
            # folder-creation.log, or the folder recorded in the existing metadata, never from the folder name.
            target = decomps.get(sub.name) or from_log.get(sub.name)
            target = renamed.get(target, target)
            if target not in keys:
                old_key = by_folder.get(sub.name)
                target = old_key if old_key in keys else None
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
            parent.pop("carry_down_exclusions", None)  # a 1.4 field, replaced by the entity placement rule
            if parse_domain_model(sub / "domain-model.md")[1]:
                warnings.append(f"{sub / 'domain-model.md'}: its Carry-Down Exclusions table is no longer used (entity "
                                "placement); remove it, or run place_classes.py, which does")
        apply_dispositions(source, keys, renamed, comments)
        record_classes(folder, rel, keys, renamed)
        record_exposed(folder, rel)
        return keys

    def apply_dispositions(source, keys, renamed, comments):
        """Set each control's 1.4 disposition from its diagram comment, keeping one recorded only in the metadata."""
        for pid in comments:
            key = renamed.get(pid)
            if key is None:
                warnings.append(f"{source}: '%% Disposition:' names {pid!r}, which is not a participant of this diagram; ignored")
            elif nodes[key]["type"] != "control":
                warnings.append(f"{source}: '%% Disposition:' names {pid!r}, which is a {nodes[key]['type']}; "
                                "only controls have a disposition; ignored")
        for key in keys:
            node = nodes[key]
            if node["type"] != "control":
                continue
            pid = next((p for p, k in renamed.items() if k == key), key)
            comment = comments.get(pid)
            old = old_nodes.get(key, {})
            if node["status"] == "decomposed":
                node.pop("disposition_rationale", None)
                if comment:
                    warnings.append(f"{source}: {pid!r} has a sub-model folder, so it is decomposed; "
                                    f"its '%% Disposition: … {comment[0]}' comment is out of date")
                if "disposition" in old or comment:
                    node["disposition"] = "decomposed"
                continue
            node.pop("carry_down_exclusions", None)
            if comment and not comment[1]:
                warnings.append(f"{source}: '%% Disposition:' for {pid!r} has no rationale (write "
                                f"'%% Disposition: {pid} → {comment[0]} — <why>'); ignored")
                comment = None
            if comment:
                node["disposition"], node["disposition_rationale"] = comment
            elif old.get("disposition") in DISPOSITION_STATUS and old["disposition"] != "decomposed" \
                    and old.get("disposition_rationale"):
                node["disposition"], node["disposition_rationale"] = old["disposition"], old["disposition_rationale"]
                drift.append(f"{source}: {pid!r} has disposition {old['disposition']!r} in {METADATA_FILE} but no "
                             f"'%% Disposition:' comment in the diagram; add "
                             f"'%% Disposition: {pid} → {old['disposition']} — {old['disposition_rationale']}'")
            else:
                node.pop("disposition", None)
                node.pop("disposition_rationale", None)
                continue
            node["status"] = DISPOSITION_STATUS[node["disposition"]]

    def record_classes(folder, rel, keys, renamed):
        """Add this model's business classes and their owners (Owner column) to domain_classes."""
        path = folder / "domain-model.md"
        classes, _ = parse_domain_model(path)
        if classes is None:
            return
        entries = []
        for name, owner in classes:
            if owner is not None and owner.lower() == MASTER_OWNER.lower():
                # organization master data is defined in the organization's domain model, never in a process
                warnings.append(f"{path}: {name!r} is owned by the {MASTER_OWNER}; organization master data is "
                                f"defined in the orgModel folder's {ORGANIZATION_DOMAIN_MODEL}; recorded as not known")
                owner = None
            if owner is not None:
                key = renamed.get(owner, owner if owner in keys else None)
                if key is None or nodes[key]["type"] not in ("control", "entity"):
                    what = "not a participant of this model" if key is None else f"a {nodes[key]['type']}"
                    warnings.append(f"{path}: owner {owner!r} of {name!r} is {what}; recorded as not known")
                    owner = None
                else:
                    owner = key
            if any(e["name"] == name for e in entries):
                warnings.append(f"{path}: class {name!r} is listed twice in the entities table; kept the first")
                continue
            entries.append({"name": name, "owner": owner})
        class_map[f"{rel}/domain-model.md" if rel else "domain-model.md"] = entries

    def record_exposed(folder, rel):
        """Add the sub-domain classes this model exposes (Exposed from Sub-Domains) to domain_exposed."""
        path = folder / "domain-model.md"
        rows = parse_exposed(path.read_text(encoding="utf-8"), rel) if path.is_file() else {}
        if rows:
            exposed_map[f"{rel}/domain-model.md" if rel else "domain-model.md"] = [
                {"name": name, "home": home, "reason": reason} for name, (home, reason) in rows.items()]

    add_model(process_dir, "", None, 0, set())

    thresholds = dict(DEFAULT_THRESHOLDS)
    thresholds.update({k: v for k, v in existing.get("complexity_thresholds", {}).items() if k in DEFAULT_THRESHOLDS})
    counts = {k: n.pop("_interactions") for k, n in nodes.items()}

    def candidate(key):
        """An undecided control: every one at Level 0 and 1, and from Level 2 down only with enough messages."""
        n = nodes[key]
        return n["type"] == "control" and n["status"] == "available" and \
            (n["level"] <= 1 or counts[key] >= thresholds["decomposition_candidate_min_interactions"])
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
            "decomposition_candidates": [c for c in node["children"] if candidate(c)],
        }
    root_candidates = [k for k, n in nodes.items() if n["parent_id"] is None and candidate(k)]
    doc = assemble(process_dir, existing, nodes, box_map, level_messages, thresholds, class_map, root_candidates,
                   exposed_map)
    return doc, list(dict.fromkeys(warnings))


def assemble(process_dir, existing, nodes, box_map, level_messages, thresholds, class_map=None, root_candidates=(),
             exposed_map=None):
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
            "decomposition_candidates": list(root_candidates) +
                [c for n in values for c in (n["complexity_metrics"] or {}).get("decomposition_candidates", [])],
            "total_interactions_by_level": {str(k): v for k, v in sorted(level_messages.items())},
        },
    }
    root = dict(existing.get("root_process") or {})
    if not root.get("name"):
        # A process's name comes from its main.md heading ('# NN - Name'), never from its folder name.
        root["name"] = heading_name(process_dir / "main.md")
        if not root["name"]:
            raise ValueError(f"{process_dir / 'main.md'}: no '# NN - Name' heading to take the process name from, "
                             f"and {METADATA_FILE} has no root_process.name")
    root.setdefault("id", re.sub(r"[^a-z0-9]+", "-", root["name"].lower()).strip("-"))
    root["folder"] = process_dir.name
    root["level"] = 0
    is_1_5 = bool(class_map) or bool(exposed_map) or any(f in n for n in values for f in FIELDS_1_4)
    if is_1_5:
        stats["disposition_counts"] = disposition_counts(nodes)
        stats = {k: stats[k] for k in ("total_nodes", "max_depth", "leaf_count", "decomposed_count", "available_count",
                                       "boundary_count", "box_boundary_count", "disposition_counts", "nodes_by_level",
                                       "breadth_at_deepest_level", "scale_management")}
    doc = {"schema_version": SCHEMA_VERSION_1_5 if is_1_5 else SCHEMA_VERSION, "root_process": root,
           "generated_at": existing.get("generated_at"), "last_updated": existing.get("last_updated"),
           "complexity_thresholds": thresholds, "nodes": nodes}
    if box_map:
        doc["box_boundaries"] = box_map
    if class_map:
        doc["domain_classes"] = class_map
    if exposed_map:
        doc["domain_exposed"] = exposed_map
    doc["hierarchy_statistics"] = stats
    for key, value in existing.items():  # keep top-level fields this builder does not own
        if key not in doc and key not in ("box_boundaries", "domain_classes", "domain_exposed"):
            doc[key] = value
    return doc


def comparable(doc):
    return {k: v for k, v in doc.items() if k not in ("generated_at", "last_updated")}


def _cell(text):
    return str(text).replace("|", "\\|")


def _mermaid_label(text):
    return str(text).replace('"', "#quot;").replace(";", "#59;")


def sub_models(process_dir, doc):
    """(folder, level, name) for every decomposed node, in folder order. Level counts the process as 0."""
    rows = []
    for node in doc["nodes"].values():
        if node.get("status") == "decomposed" and node.get("folder"):
            name = heading_name(Path(process_dir) / node["folder"] / "main.md") or node["label"]
            rows.append((node["folder"], node["level"] + 1, name))
    return sorted(rows)


def process_index(process_dir, doc):
    """Text of [process]/hierarchy-index.md: every model in the process with its number path and name."""
    process_dir = Path(process_dir)
    number, name = process_dir.name, doc["root_process"]["name"]
    models = [("", 0, name)] + sub_models(process_dir, doc)

    def link(rel, file):
        target = f"{rel}/{file}" if rel else file
        return target if (process_dir / target).is_file() else None

    lines = ["# Process Hierarchy Index", "",
             f"**Root Process**: {number} - {name}  ",
             f"**Metadata Last Updated**: {doc.get('last_updated') or 'not yet written'}  ",
             f"**Generated by**: edps-hierarchy-management `build_metadata.py` from [{METADATA_FILE}]({METADATA_FILE}); "
             "do not edit by hand", "",
             "Model folders are named by number only. This index gives the name of each one.", "",
             "## Full Hierarchy Tree", "",
             "| Level | Model | Collaboration | Process Flow | Domain Model |",
             "|-------|-------|---------------|--------------|--------------|"]
    for rel, level, model_name in models:
        label = f"{number} - {model_name}" if not rel else f"{rel} - {model_name}"
        main_md = link(rel, "main.md")
        cells = [f"[{_cell(label)}]({main_md})" if main_md else _cell(label)]
        for file, text in (("collaboration.md", "diagram"), ("process.md", "flow"), ("domain-model.md", "model")):
            target = link(rel, file)
            cells.append(f"[{text}]({target})" if target else "—")
        lines.append(f"| {level} | " + " | ".join(cells) + " |")
    lines += ["", "## Hierarchy Tree Diagram", "", "```mermaid", "flowchart TD"]
    ids = {rel: f"M{i}" for i, (rel, _, _) in enumerate(models)}
    for rel, level, model_name in models:
        lines.append(f'    {ids[rel]}["{_mermaid_label((rel or number) + " - " + model_name)}"]')
    for rel, _, _ in models[1:]:
        parent = rel.rsplit("/", 1)[0] if "/" in rel else ""
        lines.append(f"    {ids.get(parent, 'M0')} --> {ids[rel]}")
    for rel, _, _ in models:
        target = link(rel, "main.md")
        if target:
            lines.append(f'    click {ids[rel]} "{target}"')
    colours = ["#e1f5fe", "#e8f5e8", "#fff3e0", "#f3e5f5"]
    for rel, level, _ in models:
        lines.append(f"    style {ids[rel]} fill:{colours[min(level, len(colours) - 1)]}")
    lines += ["```", ""] + disposition_section(process_dir, doc, models)
    stats = doc["hierarchy_statistics"]
    lines += ["## Statistics", "", "| Metric | Value |", "|--------|-------|",
              f"| Model Levels | {max(level for _, level, _ in models) + 1} |",
              f"| Models | {len(models)} |",
              f"| Participants | {stats['total_nodes']} |",
              f"| Decomposed Participants | {stats['decomposed_count']} |"]
    return "\n".join(lines) + "\n"


def disposition_section(process_dir, doc, models):
    """Index lines: each model's control dispositions, and the planned controls waiting for a sub-model."""
    number = Path(process_dir).name
    lines = ["## Decomposition Dispositions", "",
             "Every control needs a disposition: decomposed, planned, leaf-by-decision or out-of-scope "
             "(edps-hierarchy-validation HC-1).", "",
             "| Model | Controls | Decomposed | Planned | Leaf by decision | Out of scope | Not recorded |",
             "|-------|----------|------------|---------|------------------|--------------|--------------|"]
    planned, total = [], {d: 0 for d in DISPOSITIONS + ("not-recorded",)}
    for rel, _, name in models:
        source = f"{rel}/collaboration.md" if rel else "collaboration.md"
        controls = {k: n for k, n in doc["nodes"].items() if n.get("source_diagram") == source}
        counts = disposition_counts(controls)
        for k, v in counts.items():
            total[k] += v
        label = f"{number} - {name}" if not rel else f"{rel} - {name}"
        lines.append(f"| {_cell(label)} | {sum(counts.values())} | " + " | ".join(str(counts[d]) for d in DISPOSITIONS) +
                     f" | {counts['not-recorded']} |")
        planned += [(label, n) for n in controls.values() if disposition_of(n) == "planned"]
    lines.append(f"| **All models** | {sum(total.values())} | " + " | ".join(str(total[d]) for d in DISPOSITIONS) +
                 f" | {total['not-recorded']} |")
    lines += ["", "### Pending Sub-Models", ""]
    lines += [f"- {_cell(n['label'])} (`{n['id']}`) in {_cell(label)}: {_cell(n.get('disposition_rationale', ''))}"
              for label, n in planned] or ["None: no control is planned for decomposition."]
    return lines + [""]


def refresh(process_dir, check=False, now=None):
    """Build and, unless `check`, write hierarchy-metadata.json and hierarchy-index.md.

    Returns (status, warnings, errors). Status is created, updated, unchanged, missing, stale,
    invalid, or old-naming (the tree still uses old folder names; nothing is written)."""
    process_dir = Path(process_dir)
    path = process_dir / METADATA_FILE
    existing = json.loads(path.read_text(encoding="utf-8")) if path.exists() else None
    drift = []
    try:
        doc, warnings = build(process_dir, existing, drift)
    except OldNamingError as exc:
        return "old-naming", [], [f"{f}: {CONVERT_HINT}" for f in exc.folders]
    except ValueError as exc:
        return "invalid", [], [str(exc)]
    errors = validate(doc)
    if errors:
        return "invalid", warnings, errors
    warnings = warnings + drift
    meta_same = existing is not None and comparable(existing) == comparable(doc)
    if meta_same:
        doc = existing
    elif not check:
        stamp = now or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        doc["generated_at"] = doc["generated_at"] or stamp
        doc["last_updated"] = stamp
    index_path = process_dir / INDEX_MD
    index_text = process_index(process_dir, doc)
    index_same = index_path.exists() and index_path.read_text(encoding="utf-8") == index_text
    if meta_same and index_same and not (check and drift):
        return "unchanged", warnings, []
    if check and meta_same and index_same:
        return "stale", warnings, []  # a disposition is recorded in the metadata but not in its diagram
    if check:
        return ("missing" if existing is None else "stale"), warnings, []
    if not meta_same:
        path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if not index_same:
        index_path.write_text(index_text, encoding="utf-8")
    return ("created" if existing is None else "updated"), warnings, []


INDEX_FILE = "hierarchy-index.json"


def build_index(orgmodel_dir):
    """Return the orgModel-level index of process metadata files (G-05).

    Raises OldNamingError when a process folder still uses the old name."""
    orgmodel_dir = Path(orgmodel_dir)
    processes, skipped, old = [], [], []
    for proc in sorted(p for p in orgmodel_dir.iterdir() if p.is_dir()):
        meta = proc / METADATA_FILE
        if not any(proc.iterdir()):
            continue  # empty folders are not tracked by git, so listing them would make the index machine-specific
        if is_old_name(proc.name):
            old.append(proc)
            continue
        if not MODEL_FOLDER.match(proc.name):
            skipped.append({"folder": proc.name, "reason": "not a model folder (name is not two digits)"})
            continue
        if not (proc / "collaboration.md").exists():
            skipped.append({"folder": proc.name, "reason": "no collaboration.md"})
            continue
        doc = json.loads(meta.read_text(encoding="utf-8")) if meta.exists() else {}
        models = [{"path": f"{proc.name}/{rel}", "level": level + 1, "name": name}
                  for rel, level, name in sub_models(proc, doc)] if doc.get("nodes") else []
        processes.append({"folder": proc.name, "name": (doc.get("root_process") or {}).get("name"),
                          "metadata": f"{proc.name}/{METADATA_FILE}" if meta.exists() else None,
                          "schema_version": doc.get("schema_version"),
                          "total_nodes": (doc.get("hierarchy_statistics") or {}).get("total_nodes"),
                          "last_updated": doc.get("last_updated"),
                          "models": models})
    if old:
        raise OldNamingError(old)
    return {"index_version": "1.1", "description": "Every orgModel process, its hierarchy-metadata.json and the "
            "number path, level and name of each of its sub-models, written by edps-hierarchy-management "
            "build_metadata.py --index.", "processes": processes, "skipped": skipped}


def orgmodel_index(orgmodel_dir, index):
    """Text of ORGMODEL/hierarchy-index.md: every model of every process, by number path."""
    orgmodel_dir = Path(orgmodel_dir)
    lines = ["# orgModel Hierarchy Index", "",
             "**Generated by**: edps-hierarchy-management `build_metadata.py --index`; do not edit by hand", "",
             "Model folders are named by number only. This index gives the name of every model in the orgModel. "
             "Level 0 is the organisation; processes are Level 1. Each process's own "
             "`hierarchy-index.md` links its models' diagrams.", "",
             "**Browse**: [Map](../Model%20navigation/org-model-map.html) · "
             "[Navigator](../Model%20navigation/process-navigator.html) (the organization level of the Model navigation "
             "pages; each model's `main.md` links to its own)", "",
             "| Path | Level | Model |", "|------|-------|-------|"]
    for proc in index["processes"]:
        number = proc["folder"]
        lines.append(f"| [{number}]({number}/main.md) | 1 | {_cell(proc['name'] or '(no metadata yet)')} |")
        for m in proc.get("models", []):
            lines.append(f"| [{m['path']}]({m['path']}/main.md) | {m['level']} | {_cell(m['name'])} |")
    if index["skipped"]:
        lines += ["", "## Not Indexed", ""] + [f"- `{s['folder']}`: {s['reason']}" for s in index["skipped"]]
    return "\n".join(lines) + "\n"


def index_texts(orgmodel_dir):
    """{path: text} of the two orgModel-level index files."""
    index = build_index(orgmodel_dir)
    return {Path(orgmodel_dir) / INDEX_FILE: json.dumps(index, indent=2, ensure_ascii=False) + "\n",
            Path(orgmodel_dir) / INDEX_MD: orgmodel_index(orgmodel_dir, index)}


def write_index(orgmodel_dir):
    """Write hierarchy-index.json and hierarchy-index.md in the orgModel folder. Returns created/updated/unchanged."""
    statuses = []
    for path, text in index_texts(orgmodel_dir).items():
        if path.exists() and path.read_text(encoding="utf-8") == text:
            statuses.append("unchanged")
            continue
        statuses.append("updated" if path.exists() else "created")
        path.write_text(text, encoding="utf-8")
    return "unchanged" if set(statuses) == {"unchanged"} else "created" if "created" in statuses else "updated"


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
            if is_old_name(Path(folder).name):
                status, warnings, errors = "old-naming", [], [f"{folder}: {CONVERT_HINT}"]
            else:
                print(f"SKIP {folder}: {exc}")
                continue
        print(f"{status.upper():10} {Path(folder) / METADATA_FILE}")
        for w in warnings:
            print(f"  WARN  {w}")
        for e in errors:
            print(f"  ERROR {e}")
        failed |= status in ("invalid", "old-naming") or (args.check and status in ("missing", "stale"))
    if args.index:
        try:
            texts = index_texts(args.index)
        except OldNamingError as exc:
            print(f"{'OLD-NAMING':10} {Path(args.index) / INDEX_FILE} not written")
            for f in exc.folders:
                print(f"  ERROR {f}: {CONVERT_HINT}")
            return 1
        for path, text in texts.items():
            current = path.read_text(encoding="utf-8") if path.exists() else None
            if args.check:
                status = "unchanged" if current == text else ("missing" if current is None else "stale")
                failed |= status != "unchanged"
            elif current == text:
                status = "unchanged"
            else:
                status = "updated" if current is not None else "created"
                path.write_text(text, encoding="utf-8")
            print(f"{status.upper():10} {path}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
