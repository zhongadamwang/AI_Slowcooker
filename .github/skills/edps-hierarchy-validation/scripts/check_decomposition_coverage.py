"""HC and HE rules: decomposition coverage and entity allocation (PRJ-11, SKILL-REQ-001).

  HC-1 Control Disposition Coverage  every control has a disposition
                                     (ERROR in strict mode, WARNING with --relaxed)
  HC-2 Disposition Rationale         every %% Disposition: comment, and every disposition other
                                     than decomposed, has a rationale (WARNING)
  HE-1 Entity Participant Resolves   every entity participant names a class in its model's
                                     domain-model.md, by id or through domain_class (ERROR)
  HE-2 Entity Ownership              every business class has an owner that is a control or
                                     entity participant of the same model (WARNING); a model whose
                                     diagram has no participants is skipped (INFO)
  HE-3 Single Home                   every class is defined in exactly one model of the process, the lowest
                                     one that contains everything using it (ERROR; WARNING when it is drawn but
                                     defined nowhere, or only the messages suggest it sits too high; INFO while its owner
                                     is a planned control)
  HE-4 Justified Exposure            a model shows a sub-domain's class only when the class relates to a class
                                     outside that sub-domain, and lists it under Exposed from Sub-Domains (ERROR)
  HE-5 Cross-Boundary Relationship   a relationship between classes with different homes is stated in the lowest
                                     model containing both (ERROR)
  HT-1 Project-Named References      in a process whose references cite more than one project, every reference
                                     in a Source Requirements line or an entities table's reference column names
                                     its project, or follows one in the same list that does (WARNING)

Organization master data (classes owned by the Organization in the organization's domain-model.md, in the
orgModel folder) belongs to no process: every process references it by name at any level. The classes a process
root defines are likewise shared with every sub-model. A relationship between such a shared class and another
class is therefore stated in that class's home. A class defined in two processes is an HE-3 error.

HE-3 to HE-5 implement edps-hierarchy-management/references/entity-placement.md. Where a class is defined
more than once, its home is a suggestion derived from owners and collaboration messages.

The model is read the way edps-hierarchy-management's build_metadata.py reads it, from the diagrams,
the domain-model.md files and the existing hierarchy-metadata.json, so the check is current even
when the metadata has not been refreshed.

Usage: python3 check_decomposition_coverage.py [--relaxed] [--json] PROCESS_FOLDER [PROCESS_FOLDER ...]
       python3 check_decomposition_coverage.py --homes PROCESS_FOLDER ...   list each class with its home
Exit status 1 when any ERROR is found.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "edps-hierarchy-management" / "scripts"))
from build_metadata import (DISPOSITION, FENCE, MASTER_OWNER, ORGANIZATION_DOMAIN_MODEL, PROJECT_ID,  # noqa: E402
                            REF_COLUMN, SOURCE_REQUIREMENTS, build, markdown_tables, organization_master_data,
                            parse_collaboration, parse_domain_model, parse_exposed, ref_projects, table_column)
from metadata_schema import disposition_of  # noqa: E402

RULES = {
    "HC-1": "Control Disposition Coverage",
    "HC-2": "Disposition Rationale",
    "HE-1": "Entity Participant Resolves",
    "HE-2": "Entity Ownership",
    "HE-3": "Single Home",
    "HE-4": "Justified Exposure",
    "HE-5": "Cross-Boundary Relationship",
    "HT-1": "Project-Named References",
}
CLASS_LINE = re.compile(r"^\s*class\s+([A-Za-z_][\w]*)(?:\s*:::\s*(\w+))?", re.M)
ROLE_STYLES = {"actor", "boundary", "control"}
RELATION = re.compile(r'^\s*(\w+)\s*(?:"[^"]*")?\s*(?:<\|--|<\|\.\.|\*--|o--|<--|<\.\.|--|\.\.)'
                      r'(?:\|>|>|\*|o(?=[\s"]))?\s*(?:"[^"]*")?\s*(\w+)\s*(?::.*)?$')


def model_path(rel, name):
    return f"{rel}/{name}" if rel else name


def domain_classes(path):
    """(all class names, business class names) of a domain-model.md, or (None, None) when it is missing.

    All classes are those of its class diagrams and its entities table. Business classes are the rows of
    the entities table (the first table whose first column is Class under an Entities or Business Classes
    heading); without such a table, the class-diagram classes not styled actor, boundary or control."""
    if not path.is_file():
        return None, None
    text = path.read_text(encoding="utf-8")
    diagram = []
    for block in FENCE.findall(text):
        if block.lstrip().startswith("classDiagram"):
            diagram += CLASS_LINE.findall(block)
    table = None
    for heading, header, rows in markdown_tables(text):
        if re.search(r"entit|business class", heading, re.I) and header and header[0].lower() == "class":
            table = [re.sub(r"[`*_]|\[|\]\([^)]*\)", "", r[0]).strip() for r in rows if r and r[0].strip()]
            break
    business = table if table is not None else [n for n, style in diagram if style.lower() not in ROLE_STYLES]
    return set(n for n, _ in diagram) | set(table or []), list(dict.fromkeys(business))


def inside(folder, model):
    """True when folder is model or below it ("" is the process root)."""
    return model == "" or folder == model or folder.startswith(model + "/")


def show_model(rel):
    return rel or "the process root"


class Placement:
    """Where each business class of a process is defined, drawn, related and used."""

    def __init__(self, process_dir, nodes, models, owners, master=()):
        self.nodes, self.models, self.owners, self.master = nodes, sorted(models), owners, set(master)
        self.rows, self.drawn, self.detailed, self.exposed = {}, {}, {}, {}
        self.edges = {}  # frozenset of two classes -> {model: line}
        self.children = {}  # (model, control id) -> sub-model folder
        self.users = {}  # (model, class) -> participants that exchange messages with its entity participant
        tableless = []
        for rel in self.models:
            path = process_dir / model_path(rel, "domain-model.md")
            text = path.read_text(encoding="utf-8") if path.is_file() else ""
            self.rows[rel] = domain_classes(path)[1] or []
            self.exposed[rel] = parse_exposed(text, rel)
            self.drawn[rel], self.detailed[rel] = set(), set()
            for block in FENCE.findall(text):
                if block.lstrip().startswith("classDiagram"):
                    self._read_diagram(rel, block)
            if not any(re.search(r"entit|business class", h, re.I) and c and c[0].lower() == "class"
                       for h, c, _ in markdown_tables(text)):
                tableless.append(rel)
        # without an entities table a drawn class is a definition only when no other model defines it
        defined = {c for rel in self.models if rel not in tableless for c in self.rows[rel]}
        for rel in tableless:
            self.rows[rel] = [c for c in self.rows[rel] if c not in defined]
        for key, n in nodes.items():
            if n.get("status") == "decomposed" and n.get("folder"):
                self.children[(self._model_of(n), key.split(".")[-1])] = n["folder"]
        self._read_messages(process_dir)
        self.defined_in, self.master_rows = {}, {}
        for rel in self.models:
            for c in self.rows[rel]:  # a master data row in a process is a second definition, reported apart
                (self.master_rows if c in self.master else self.defined_in).setdefault(c, []).append(rel)
        self.homes = {c: self._home(c, where) for c, where in self.defined_in.items()}
        # shared at every level: organization master data, and the classes the process root defines
        self.spanning = self.master | {c for c, home in self.homes.items() if home == ""}

    @staticmethod
    def _model_of(node):
        return node["source_diagram"][: -len("collaboration.md")].rstrip("/")

    def _read_diagram(self, rel, block):
        styles, current = {}, None
        for line in block.splitlines():
            if line.lstrip().startswith("%%"):
                continue
            m = CLASS_LINE.match(line)
            if m:
                styles[m.group(1)] = (m.group(2) or "").lower()
                current = m.group(1) if "{" in line and "}" not in line else None
                continue
            if current:
                if "}" in line:
                    current = None
                elif line.strip() and "<<" not in line:
                    self.detailed[rel].add(current)
                continue
            m = RELATION.match(line)
            if m and m.group(1) != m.group(2):
                self.edges.setdefault(frozenset(m.groups()), {}).setdefault(rel, f"{m.group(1)} → {m.group(2)}")
        self.drawn[rel] |= {c for c, style in styles.items() if style not in ROLE_STYLES | {"enum"}}

    def _read_messages(self, process_dir):
        classes = {(self._model_of(n), k.split(".")[-1]): n.get("domain_class") or k.split(".")[-1]
                   for k, n in self.nodes.items() if n["type"] == "entity"}
        self.participants = {(rel, c) for (rel, _), c in classes.items()}
        for rel in self.models:
            types = {k.split(".")[-1]: n["type"] for k, n in self.nodes.items() if self._model_of(n) == rel}
            for ends in parse_collaboration(process_dir / model_path(rel, "collaboration.md"))[2]:
                for entity, other in (ends, ends[::-1]):
                    if (rel, entity) in classes and types.get(other) in ("control", "boundary"):
                        self.users.setdefault((rel, classes[(rel, entity)]), set()).add(other)

    def step_down(self, rel, name):
        """The sub-model that alone uses the class in this model, or None when the class belongs here."""
        if name in self.master:
            return None
        if (rel, name) in self.participants:
            users = self.users.get((rel, name), set())
            return self.children.get((rel, next(iter(users)))) if len(users) == 1 else None
        owner = self.owners.get((rel, name))
        return self.children.get((rel, owner.split(".")[-1])) if owner else None

    def _home(self, name, where):
        """The one model that defines the class; when several do, or its owner is decomposed, the suggested one."""
        if name in self.master:
            return ""
        rel = min(where, key=lambda r: (len(r), r))
        if len(where) == 1 and (rel, name) in self.participants:
            return rel
        while True:
            below = self.step_down(rel, name)
            if below is None:
                return rel
            rel = below

    def meeting(self, pair):
        """The model that states a relationship: the home of the class that uses a shared one (master data or a
        process root class), else the lowest model containing both homes; None between two master data classes,
        which the organization's domain model states."""
        if pair <= self.master:
            return None
        homes = [self.homes[c] for c in pair if c not in self.spanning] or [""]
        return max((m for m in self.models if all(inside(h, m) for h in homes)), key=len)

    def outward(self, name, model):
        """Classes that justify showing `name` in `model`: related classes homed outside the sub-domain holding it."""
        home = self.homes[name]
        branch = next(f for f in self.children.values() if inside(home, f) and f != model and inside(f, model)
                      and "/" not in f[len(model):].strip("/"))
        out = set()
        for pair in self.edges:
            if name in pair:
                other = next(iter(pair - {name}))
                if other in self.spanning:  # shared classes are referenced directly, wherever they are used
                    continue
                if other in self.homes:
                    if not inside(self.homes[other], branch):
                        out.add(other)
                elif any(other in names for names in self.drawn.values()):  # undefined: HE-3 reports it
                    out.add(other)
        return sorted(out)


def placement_findings(p, nodes, add):
    """HE-3, HE-4 and HE-5."""
    for name, where in sorted(p.master_rows.items()):
        for rel in where:
            add("HE-3", "ERROR", f"{model_path(rel, 'domain-model.md')}: {name}",
                f"organization master data, defined in the organization's {ORGANIZATION_DOMAIN_MODEL}; remove its row "
                "here and draw it by name only", rel)
    for name, others in sorted(p.other_processes.items()):
        rel = p.defined_in[name][0]
        add("HE-3", "ERROR", f"{model_path(rel, 'domain-model.md')}: {name}",
            f"also defined in process {', '.join(others)}; a class shared by processes is organization master data: "
            f"define it once in the organization's {ORGANIZATION_DOMAIN_MODEL} with the Organization as owner", rel)
    for name, where in sorted(p.defined_in.items()):
        home = p.homes[name]
        if len(where) > 1:
            add("HE-3", "ERROR", f"{model_path(home, 'domain-model.md')}: {name}",
                f"defined in {len(where)} models ({', '.join(r or 'root' for r in where)}); keep one definition, "
                f"suggested home {show_model(home)}", home)
            continue
        rel = where[0]
        owner = nodes.get(p.owners.get((rel, name)), {})
        location = f"{model_path(rel, 'domain-model.md')}: {name}"
        if home != rel:
            add("HE-3", "ERROR", location, f"its owner {owner.get('label')!r} is decomposed, so the class belongs in a "
                f"sub-model; suggested home {show_model(home)}", home)
        elif owner.get("type") == "control" and disposition_of(owner) == "planned":
            add("HE-3", "INFO", location, f"pending allocation: owner {owner['label']!r} is planned for decomposition", home)
        elif (rel, name) in p.participants and p.step_down(rel, name):
            below = p.step_down(rel, name)
            add("HE-3", "WARNING", location, f"only the control decomposed into {below} uses it in the collaboration "
                f"diagram; move the class and its participant to {below}, or show who else uses it here", below)
    for rel in p.models:
        for name in sorted(set(p.rows[rel]) | p.drawn[rel] | set(p.exposed[rel])):
            location = f"{model_path(rel, 'domain-model.md')}: {name}"
            listed = name in p.exposed[rel]
            if name in p.master:  # organization master data: referenced by name anywhere
                if listed:
                    add("HE-4", "ERROR", location, "organization master data is referenced directly, not exposed", rel)
                if name in p.detailed[rel] and rel not in p.master_rows.get(name, []):  # a row here is reported above
                    add("HE-3", "ERROR", location, "drawn with attributes, but it is organization master data; "
                        "a reference shows the name only", rel)
                continue
            if name not in p.homes:
                elsewhere = p.foreign.get(name)
                add("HE-3", "WARNING", location,
                    f"defined in process {', '.join(elsewhere)}, not in this one; processes share a class only as "
                    "organization master data" if elsewhere else
                    "drawn here but defined in no entities table of this process; define it in its home", None)
                continue
            home = p.homes[name]
            if home == rel or not inside(home, rel):
                if listed:
                    add("HE-4", "ERROR", location, f"listed as exposed from a sub-domain, but its home is {show_model(home)}", home)
                if home != rel and name in p.detailed[rel] and name not in p.rows[rel]:
                    add("HE-3", "ERROR", location, f"drawn with attributes, but its home is {show_model(home)}; "
                        "a reference shows the name only", home)
                continue
            reasons = p.outward(name, rel)
            if not reasons:
                add("HE-4", "ERROR", location, f"internal to {home}: nothing outside that sub-domain relates to it; "
                    "remove it from this model", home)
            elif name in p.rows[rel]:
                add("HE-4", "ERROR", location, f"home is {home}; it may be shown here because it relates to "
                    f"{', '.join(reasons)}, but as a reference in the Exposed from Sub-Domains table", home)
            elif not listed:
                add("HE-4", "ERROR", location, f"drawn here but not listed in the Exposed from Sub-Domains table "
                    f"(home {home}; relates to {', '.join(reasons)})", home)
            else:
                stated, reason = p.exposed[rel][name]
                if stated != home:
                    add("HE-4", "ERROR", location, f"its Home cell links to {stated or 'no domain-model.md'}; the home is {home}", home)
                if not reason:
                    add("HE-4", "ERROR", location, "its Exposed because cell names no relationship", home)
                if name in p.detailed[rel]:
                    add("HE-3", "ERROR", location, f"drawn with attributes, but its home is {home}; "
                        "a reference shows the name only", home)
    for pair, stated in sorted(p.edges.items(), key=lambda e: sorted(e[0])):
        if not all(c in p.homes or c in p.master for c in pair):
            continue
        a, b = sorted(pair)
        meet = p.meeting(pair)
        if meet is None:
            add("HE-5", "ERROR", f"{model_path(sorted(stated)[0], 'domain-model.md')}: {next(iter(stated.values()))}",
                f"both classes are organization master data; state the relationship in the organization's "
                f"{ORGANIZATION_DOMAIN_MODEL}, not in a process", sorted(stated)[0])
            continue
        if meet not in stated:
            shared = sorted(pair & p.spanning)
            where = (f"{shared[0]} is {'organization master data' if shared[0] in p.master else 'a class of the process root'}"
                     f", referenced where it is used, so this is the home of {next(iter(sorted(pair - p.spanning)))}"
                     if len(shared) == 1 else
                     f"this is the lowest model that contains both homes ({p.homes[a] or 'root'}, {p.homes[b] or 'root'})")
            add("HE-5", "ERROR", f"{model_path(meet, 'domain-model.md')}: {next(iter(stated.values()))}",
                f"stated only in {', '.join(r or 'root' for r in sorted(stated))}; {where}, so state it here", meet)


def defined_elsewhere(process_dir, names):
    """{class: [other process folders]} for the classes of this process that another process's entities tables
    also define (processes are the numbered folders beside this one)."""
    out = {}
    for other in sorted(p for p in process_dir.parent.glob("[0-9][0-9]") if p.is_dir() and p != process_dir):
        for path in sorted(other.rglob("domain-model.md")):
            for name in entities_table(path) or []:
                if name in names and other.name not in out.get(name, []):
                    out.setdefault(name, []).append(other.name)
    return out


def entities_table(path):
    """The classes a domain-model.md defines: its entities table's rows or, without such a table, the business
    classes its class diagrams draw with attributes or methods (a name-only class is a reference)."""
    text = path.read_text(encoding="utf-8")
    for heading, header, rows in markdown_tables(text):
        if re.search(r"entit|business class", heading, re.I) and header and header[0].lower() == "class":
            return [re.sub(r"[`*_]|\[|\]\([^)]*\)", "", r[0]).strip() for r in rows if r and r[0].strip()]
    out = []
    for block in FENCE.findall(text):
        if block.lstrip().startswith("classDiagram"):
            for name, style, body in re.findall(r"^\s*class\s+(\w+)(?:\s*:::\s*(\w+))?\s*\{([^}]*)\}", block, re.M):
                if style.lower() not in ROLE_STYLES and any(line.strip() and "<<" not in line for line in body.splitlines()):
                    out.append(name)
    return out


def reference_findings(process_dir, models, add):
    """HT-1: when the references of a process cite more than one project, each names its project. References are
    read from Source Requirements lines and from the reference column of each entities table."""
    places = []  # (location, text)
    for rel in sorted(models):
        for name in ("main.md", "collaboration.md", "domain-model.md"):
            path = process_dir / model_path(rel, name)
            if not path.is_file():
                continue
            text = path.read_text(encoding="utf-8")
            places += [(f"{model_path(rel, name)}: Source Requirements", line) for line in SOURCE_REQUIREMENTS.findall(text)]
            if name != "domain-model.md":
                continue
            for heading, header, rows in markdown_tables(text):
                if re.search(r"entit|business class", heading, re.I) and header and header[0].lower() == "class":
                    cols = [table_column(h) for h in header]
                    if REF_COLUMN in cols:
                        i = cols.index(REF_COLUMN)
                        places += [(f"{model_path(rel, name)}: {re.sub(r'[`*_]', '', r[0]).strip()}", r[i])
                                   for r in rows if len(r) > i]
                    break
    projects = sorted({p for _, text in places for p in re.findall(PROJECT_ID, text)})
    if len(projects) < 2:
        return
    for location, text in places:
        for ref, _, named in ref_projects(text):
            if not named:
                add("HT-1", "WARNING", location, f"{ref} names no project, but this process cites {', '.join(projects)}; "
                    f"write it as '<project> {ref}'")


def check(process_dir, relaxed=False):
    """Return findings for one process folder: dicts with rule, severity, location, message; HE-3 to HE-5
    findings also have model, the folder ("" is the root) that is the class's home or should state the relationship."""
    return analyse(process_dir, relaxed)[0]


def analyse(process_dir, relaxed=False):
    """(findings, Placement) for one process folder."""
    process_dir = Path(process_dir)
    meta = process_dir / "hierarchy-metadata.json"
    existing = json.loads(meta.read_text(encoding="utf-8")) if meta.exists() else None
    doc, _ = build(process_dir, existing)
    nodes, owned_map = doc["nodes"], doc.get("domain_classes", {})
    findings = []

    def add(rule, severity, location, message, model=None):
        findings.append({"rule": rule, "severity": severity, "location": location, "message": message,
                         **({"model": model} if model is not None else {})})

    models = {""} | {n["folder"] for n in nodes.values() if n.get("status") == "decomposed" and n.get("folder")}
    classes = {rel: domain_classes(process_dir / model_path(rel, "domain-model.md")) for rel in models}

    # HC-1 and HC-2 from the nodes
    for key, node in nodes.items():
        if node["type"] != "control":
            continue
        where = f"{node['source_diagram']}: {key}"
        disposition = disposition_of(node)
        if disposition is None:
            add("HC-1", "WARNING" if relaxed else "ERROR", where,
                f"control {node['label']!r} has no disposition; add '%% Disposition: {key.split('.')[-1]} → "
                "planned | leaf-by-decision | out-of-scope — <why>' or decompose it")
        elif disposition != "decomposed" and not (node.get("disposition_rationale") or "").strip():
            add("HC-2", "WARNING", where, f"disposition {disposition!r} has no rationale")
    # HC-2 from the diagram comments (a comment without a rationale is not recorded, so HC-1 also fires)
    for rel in sorted(models):
        source = model_path(rel, "collaboration.md")
        for pid, value, rationale in DISPOSITION.findall((process_dir / source).read_text(encoding="utf-8")):
            if not (rationale or "").strip():
                add("HC-2", "WARNING", f"{source}: {pid}", f"'%% Disposition: {pid} → {value}' has no rationale")

    # HE-1: entity participants resolve to a class of their own model
    for key, node in nodes.items():
        if node["type"] != "entity":
            continue
        rel = node["source_diagram"][: -len("collaboration.md")].rstrip("/")
        name = node.get("domain_class") or key.split(".")[-1]
        all_classes, _ = classes.get(rel, (None, None))
        where = f"{node['source_diagram']}: {key}"
        if all_classes is None:
            add("HE-1", "ERROR", where, f"entity {node['label']!r}: {model_path(rel, 'domain-model.md')} does not exist")
        elif name not in all_classes:
            via = f" (domain_class {name!r})" if node.get("domain_class") else ""
            add("HE-1", "ERROR", where, f"entity {node['label']!r}{via} has no class in {model_path(rel, 'domain-model.md')}; "
                "add the class, or set domain_class to the class it maps to")

    # HE-2: every business class has an owner; organization master data is owned by the organization
    master = set(organization_master_data(process_dir.parent))
    owners = {}  # (rel, class) -> owner node key
    for rel in sorted(models):
        path = model_path(rel, "domain-model.md")
        _, business = classes[rel]
        if business is None:
            continue
        if business and not any(n["source_diagram"] == model_path(rel, "collaboration.md") for n in nodes.values()):
            add("HE-2", "INFO", path, f"{len(business)} class(es) but no participants in "
                f"{model_path(rel, 'collaboration.md')} to own them; ownership not checked")
            continue
        recorded = {e["name"]: e.get("owner") for e in owned_map.get(path, [])}
        written = dict(parse_domain_model(process_dir / path)[0] or [])  # Owner cells as typed
        for name in business:
            if name in master:
                continue  # owned by the organization
            owner = recorded.get(name)
            if owner is None:
                if path not in owned_map:
                    why = "class has no owner; add an Owner column to the entities table naming the control or entity that holds it"
                elif (written.get(name) or "").lower() == MASTER_OWNER.lower():
                    why = (f"owned by the {MASTER_OWNER}, but organization master data is defined in the organization's "
                           f"{ORGANIZATION_DOMAIN_MODEL} (orgModel folder), not in a process")
                elif written.get(name):
                    why = f"owner {written[name]!r} is not a control or entity participant of this model"
                else:
                    why = "class has no owner in the Owner column"
                add("HE-2", "WARNING", f"{path}: {name}", why)
            else:
                owners[(rel, name)] = owner

    # HE-3 to HE-5: placement of classes across the models
    placement = Placement(process_dir, nodes, models, owners, master)
    placement.other_processes = defined_elsewhere(process_dir, placement.defined_in)
    # classes drawn here but defined only by another process
    placement.foreign = defined_elsewhere(process_dir, set().union(*placement.drawn.values()) - set(placement.defined_in))
    placement_findings(placement, nodes, add)
    reference_findings(process_dir, models, add)
    return findings, placement


def summary(findings):
    """Per rule: PASS or FAIL with counts; INFO findings never fail a rule."""
    rows = {}
    for rule in RULES:
        hits = [f for f in findings if f["rule"] == rule and f["severity"] != "INFO"]
        rows[rule] = {"name": RULES[rule], "status": "FAIL" if hits else "PASS",
                      "errors": sum(f["severity"] == "ERROR" for f in hits),
                      "warnings": sum(f["severity"] == "WARNING" for f in hits),
                      "info": sum(f["rule"] == rule and f["severity"] == "INFO" for f in findings)}
    return rows


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("folders", nargs="+", help="orgModel process folders")
    parser.add_argument("--relaxed", action="store_true", help="report HC-1 as a WARNING instead of an ERROR")
    parser.add_argument("--json", action="store_true", help="print findings and per-rule results as JSON")
    parser.add_argument("--homes", action="store_true", help="list each class with its home instead of checking")
    args = parser.parse_args(argv)
    if args.homes:
        for folder in args.folders:
            placement = analyse(folder)[1]
            print(folder)
            if placement.master:
                print(f"  organization ({len(placement.master)}): " + ", ".join(c + "^" for c in sorted(placement.master)))
            for rel in placement.models:
                names = sorted(c for c, home in placement.homes.items() if home == rel)
                print(f"  {rel or 'root'} ({len(names)}): "
                      + ", ".join((c if placement.defined_in[c] == [rel] else c + "*")
                                  for c in names))
        print("* suggested: defined more than once, or not yet in this model; ^ organization master data, defined in the "
              f"organization's {ORGANIZATION_DOMAIN_MODEL}")
        return 0
    report, failed = {}, False
    for folder in args.folders:
        findings = check(folder, relaxed=args.relaxed)
        report[folder] = {"rules": summary(findings), "findings": findings}
        failed |= any(f["severity"] == "ERROR" for f in findings)
    if args.json:
        print(json.dumps({"mode": "relaxed" if args.relaxed else "strict", "processes": report}, indent=2))
        return 1 if failed else 0
    for folder, result in report.items():
        print(f"{folder} ({'relaxed' if args.relaxed else 'strict'})")
        for rule, row in result["rules"].items():
            counts = ", ".join(f"{row[k]} {k}" for k in ("errors", "warnings", "info") if row[k])
            print(f"  {rule} {row['status']:4} {row['name']}" + (f" ({counts})" if counts else ""))
        for f in result["findings"]:
            print(f"    {f['severity']} {f['rule']} {f['location']}: {f['message']}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
