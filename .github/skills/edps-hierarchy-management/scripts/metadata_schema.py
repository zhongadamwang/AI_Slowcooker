"""Check a root hierarchy-metadata.json against schema 1.2, 1.3, 1.4 or 1.5.

See ../references/hierarchy-metadata-schema.md. Every 1.3, 1.4 and 1.5 field is
optional, so a valid 1.2 or 1.3 document is also valid under 1.5. 1.5 drops the 1.4
carry_down_exclusions field.

Usage: python3 metadata_schema.py path/to/hierarchy-metadata.json
"""
import json
import sys

SUPPORTED_VERSIONS = {"1.2", "1.3", "1.4", "1.5"}
NODE_TYPES = {"actor", "boundary", "control", "entity"}
NODE_STATUSES = {"available", "decomposed", "leaf"}
DISPOSITIONS = ("decomposed", "planned", "leaf-by-decision", "out-of-scope")
# 1.4: the node status each disposition goes with. "available" with no disposition
# means "no disposition recorded".
DISPOSITION_STATUS = {"decomposed": "decomposed", "planned": "available",
                      "leaf-by-decision": "leaf", "out-of-scope": "leaf"}
OWNER_TYPES = {"control", "entity"}
REQUIRED_NODE_FIELDS = ("id", "label", "type", "level", "status", "parent_id", "children", "source_diagram")


def validate(doc):
    """Return a list of error strings; an empty list means the document is valid."""
    errors = []
    version = doc.get("schema_version")
    if version not in SUPPORTED_VERSIONS:
        errors.append(f"schema_version {version!r} is not one of {sorted(SUPPORTED_VERSIONS)}")
    if not isinstance(doc.get("root_process"), dict):
        errors.append("root_process is missing")
    nodes = doc.get("nodes")
    if not isinstance(nodes, dict):
        return errors + ["nodes is missing or not an object"]

    for key, node in nodes.items():
        where = f"nodes.{key}"
        for field in REQUIRED_NODE_FIELDS:
            if field not in node:
                errors.append(f"{where}: missing {field}")
        if node.get("id", key) != key:
            errors.append(f"{where}: id {node.get('id')!r} does not match its key")
        if node.get("type") not in NODE_TYPES:
            errors.append(f"{where}: type {node.get('type')!r} is not one of {sorted(NODE_TYPES)}")
        if node.get("status") not in NODE_STATUSES:
            errors.append(f"{where}: status {node.get('status')!r} is not one of {sorted(NODE_STATUSES)}")
        parent = node.get("parent_id")
        if parent is not None and parent not in nodes:
            errors.append(f"{where}: parent_id {parent!r} is not a node")
        for child in node.get("children") or []:
            if child not in nodes:
                errors.append(f"{where}: child {child!r} is not a node")
            elif nodes[child].get("parent_id") != key:
                errors.append(f"{where}: child {child!r} has parent_id {nodes[child].get('parent_id')!r}")
        # 1.3 optional fields: absent is always allowed
        if "box_boundary" in node and not (node["box_boundary"] is None or isinstance(node["box_boundary"], str)):
            errors.append(f"{where}: box_boundary must be a string or null")
        if node.get("domain_class") is not None:
            if not isinstance(node["domain_class"], str):
                errors.append(f"{where}: domain_class must be a string or null")
            if node.get("type") != "entity":
                errors.append(f"{where}: domain_class is only allowed on entity nodes")
        errors += _check_disposition(where, node)
        if "carry_down_exclusions" in node and version == "1.5":
            errors.append(f"{where}: carry_down_exclusions is a 1.4 field; schema 1.5 replaces it with entity placement")

    errors += _check_domain_classes(doc.get("domain_classes"), nodes)
    errors += _check_domain_exposed(doc.get("domain_exposed"))

    boxes = doc.get("box_boundaries")
    if boxes is not None:
        if not isinstance(boxes, dict):
            errors.append("box_boundaries must be an object keyed by source_diagram")
            boxes = {}
        for diagram, entries in boxes.items():
            labels = [b.get("label") for b in entries]
            if len(labels) != len(set(labels)):
                errors.append(f"box_boundaries[{diagram}]: duplicate box labels")
            for box in entries:
                for member in box.get("participants", []):
                    node = nodes.get(member)
                    if node is None:
                        errors.append(f"box_boundaries[{diagram}] {box.get('label')!r}: participant {member!r} is not a node")
                    elif node.get("source_diagram") != diagram:
                        errors.append(f"box_boundaries[{diagram}] {box.get('label')!r}: {member!r} is defined in {node.get('source_diagram')!r}")
                    elif "box_boundary" in node and node["box_boundary"] != box.get("label"):
                        errors.append(f"box_boundaries[{diagram}] {box.get('label')!r}: {member!r} has box_boundary {node['box_boundary']!r}")
        for key, node in nodes.items():
            label, diagram = node.get("box_boundary"), node.get("source_diagram")
            if label is not None and diagram in boxes:
                if label not in {b.get("label") for b in boxes[diagram]}:
                    errors.append(f"nodes.{key}: box_boundary {label!r} is not a box in {diagram}")

    stats = doc.get("hierarchy_statistics")
    if isinstance(stats, dict) and "box_boundary_count" in stats:
        actual = sum(len(v) for v in (boxes or {}).values()) if isinstance(boxes, dict) else 0
        if stats["box_boundary_count"] != actual:
            errors.append(f"hierarchy_statistics.box_boundary_count is {stats['box_boundary_count']}, box_boundaries has {actual}")
    if isinstance(stats, dict) and "disposition_counts" in stats:
        actual = disposition_counts(nodes)
        if stats["disposition_counts"] != actual:
            errors.append(f"hierarchy_statistics.disposition_counts is {stats['disposition_counts']}, nodes give {actual}")
    return errors


def disposition_of(node):
    """A control node's disposition, or None when none is recorded.

    A 1.2/1.3 node has no disposition field: status "decomposed" reads as
    decomposed, and status "available" as not recorded.
    """
    if node.get("type") != "control":
        return None
    if node.get("disposition") is not None:
        return node["disposition"]
    return "decomposed" if node.get("status") == "decomposed" else None


def disposition_counts(nodes):
    """Count control nodes by disposition (1.4 hierarchy_statistics.disposition_counts)."""
    counts = {d: 0 for d in DISPOSITIONS}
    counts["not-recorded"] = 0
    for node in nodes.values():
        key = disposition_of(node) or "not-recorded" if node.get("type") == "control" else None
        if key in counts:  # an invalid value is reported by validate(), not counted
            counts[key] += 1
    return counts


def _check_disposition(where, node):
    errors = []
    disposition = node.get("disposition")
    rationale = node.get("disposition_rationale")
    if disposition is None:
        if rationale is not None:
            errors.append(f"{where}: disposition_rationale without a disposition")
    elif node.get("type") != "control":
        errors.append(f"{where}: disposition is only allowed on control nodes")
    elif disposition not in DISPOSITIONS:
        errors.append(f"{where}: disposition {disposition!r} is not one of {list(DISPOSITIONS)}")
    else:
        if node.get("status") != DISPOSITION_STATUS[disposition]:
            errors.append(f"{where}: disposition {disposition!r} needs status {DISPOSITION_STATUS[disposition]!r}, not {node.get('status')!r}")
        if disposition != "decomposed" and not (isinstance(rationale, str) and rationale.strip()):
            errors.append(f"{where}: disposition {disposition!r} needs a disposition_rationale")
    if rationale is not None and not isinstance(rationale, str):
        errors.append(f"{where}: disposition_rationale must be a string")
    exclusions = node.get("carry_down_exclusions")
    if exclusions is not None:
        if node.get("status") != "decomposed":
            errors.append(f"{where}: carry_down_exclusions is only allowed on decomposed nodes")
        if not isinstance(exclusions, list):
            errors.append(f"{where}: carry_down_exclusions must be a list")
        else:
            for item in exclusions:
                if not (isinstance(item, dict) and isinstance(item.get("class"), str) and item["class"]
                        and isinstance(item.get("reason"), str) and item["reason"].strip()):
                    errors.append(f"{where}: each carry_down_exclusions entry needs a class and a reason")
    return errors


def _check_domain_exposed(exposed):
    """1.5 domain_exposed: per domain-model.md, the sub-domain classes it shows, each with its home and reason."""
    if exposed is None:
        return []
    if not isinstance(exposed, dict):
        return ["domain_exposed must be an object keyed by domain-model.md path"]
    errors = []
    for model, entries in exposed.items():
        where = f"domain_exposed[{model}]"
        if not model.endswith("domain-model.md") or not isinstance(entries, list):
            errors.append(f"{where}: key must be a domain-model.md path and value a list")
            continue
        for entry in entries:
            if not (isinstance(entry, dict) and isinstance(entry.get("name"), str) and entry["name"]
                    and (entry.get("home") is None or isinstance(entry["home"], str))
                    and isinstance(entry.get("reason"), str)):
                errors.append(f"{where}: each entry needs a name, a home (folder or null) and a reason")
    return errors


def _check_domain_classes(classes, nodes):
    """1.4 domain_classes: business classes per domain-model.md, each with its owning participant."""
    if classes is None:
        return []
    if not isinstance(classes, dict):
        return ["domain_classes must be an object keyed by domain-model.md path"]
    errors = []
    for model, entries in classes.items():
        where = f"domain_classes[{model}]"
        if not model.endswith("domain-model.md"):
            errors.append(f"{where}: key must be a domain-model.md path")
            continue
        diagram = model[: -len("domain-model.md")] + "collaboration.md"
        if not isinstance(entries, list):
            errors.append(f"{where}: must be a list")
            continue
        names = [e.get("name") for e in entries if isinstance(e, dict)]
        if len(names) != len(set(names)):
            errors.append(f"{where}: duplicate class names")
        for entry in entries:
            if not (isinstance(entry, dict) and isinstance(entry.get("name"), str) and entry["name"]):
                errors.append(f"{where}: each entry needs a name")
                continue
            owner = entry.get("owner")
            if "master_data" in entry and entry["master_data"] is not True:
                errors.append(f"{where} {entry['name']!r}: master_data must be true when present")
            elif entry.get("master_data"):
                if model != "domain-model.md":
                    errors.append(f"{where} {entry['name']!r}: master data is defined only at the process root")
                elif owner is not None:
                    errors.append(f"{where} {entry['name']!r}: master data is owned by the organization, so owner must be null")
                continue
            if owner is None:
                continue  # not recorded; edps-hierarchy-validation HE-2 reports it
            node = nodes.get(owner)
            if node is None:
                errors.append(f"{where} {entry['name']!r}: owner {owner!r} is not a node")
            elif node.get("source_diagram") != diagram:
                errors.append(f"{where} {entry['name']!r}: owner {owner!r} is a participant of {node.get('source_diagram')!r}, not {diagram!r}")
            elif node.get("type") not in OWNER_TYPES:
                errors.append(f"{where} {entry['name']!r}: owner {owner!r} is a {node.get('type')}, not a control or entity")
    return errors


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip().splitlines()[-1])
        return 2
    with open(argv[1], encoding="utf-8") as fh:
        errors = validate(json.load(fh))
    for error in errors:
        print(f"ERROR {error}")
    print("valid" if not errors else f"{len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
