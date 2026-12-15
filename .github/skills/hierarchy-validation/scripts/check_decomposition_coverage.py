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
  HE-3 Entity Carry-Down             every class a decomposed control owns is in the child
                                     domain-model.md or has a recorded exclusion (ERROR); a class
                                     owned by a planned control is pending allocation (INFO)

The model is read the way hierarchy-management's build_metadata.py reads it, from the diagrams,
the domain-model.md files and the existing hierarchy-metadata.json, so the check is current even
when the metadata has not been refreshed.

Usage: python3 check_decomposition_coverage.py [--relaxed] [--json] PROCESS_FOLDER [PROCESS_FOLDER ...]
Exit status 1 when any ERROR is found.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "hierarchy-management" / "scripts"))
from build_metadata import DISPOSITION, FENCE, build, markdown_tables, parse_domain_model  # noqa: E402  (shared parsers)
from metadata_schema import disposition_of  # noqa: E402

RULES = {
    "HC-1": "Control Disposition Coverage",
    "HC-2": "Disposition Rationale",
    "HE-1": "Entity Participant Resolves",
    "HE-2": "Entity Ownership",
    "HE-3": "Entity Carry-Down",
}
CLASS_LINE = re.compile(r"^\s*class\s+([A-Za-z_][\w]*)(?:\s*:::\s*(\w+))?", re.M)
ROLE_STYLES = {"actor", "boundary", "control"}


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


def check(process_dir, relaxed=False):
    """Return findings for one process folder: dicts with rule, severity, location, message."""
    process_dir = Path(process_dir)
    meta = process_dir / "hierarchy-metadata.json"
    existing = json.loads(meta.read_text(encoding="utf-8")) if meta.exists() else None
    doc, _ = build(process_dir, existing)
    nodes, owned_map = doc["nodes"], doc.get("domain_classes", {})
    findings = []

    def add(rule, severity, location, message):
        findings.append({"rule": rule, "severity": severity, "location": location, "message": message})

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

    # HE-2: every business class has an owner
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
            owner = recorded.get(name)
            if owner is None:
                if path not in owned_map:
                    why = "class has no owner; add an Owner column to the entities table naming the control or entity that holds it"
                elif written.get(name):
                    why = f"owner {written[name]!r} is not a control or entity participant of this model"
                else:
                    why = "class has no owner in the Owner column"
                add("HE-2", "WARNING", f"{path}: {name}", why)
            else:
                owners[(rel, name)] = owner

    # HE-3: classes owned by a decomposed control are carried down, or excluded with a reason
    for (rel, name), owner in sorted(owners.items()):
        node = nodes.get(owner, {})
        path = model_path(rel, "domain-model.md")
        state = disposition_of(node) if node.get("type") == "control" else None
        if state == "planned":
            add("HE-3", "INFO", f"{path}: {name}", f"pending allocation: owner {owner!r} is planned for decomposition")
        if state != "decomposed":
            continue
        excluded = {x["class"] for x in node.get("carry_down_exclusions", [])}
        child_classes, _ = classes.get(node["folder"], (None, None))
        if name in excluded:
            continue
        if child_classes is None or name not in child_classes:
            child = model_path(node["folder"], "domain-model.md")
            add("HE-3", "ERROR", f"{path}: {name}",
                f"owned by decomposed control {owner!r} but not in {child}; carry it down, or list it in that file's "
                "Carry-Down Exclusions table with a reason")
    return findings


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
    args = parser.parse_args(argv)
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
