"""Check a root hierarchy-metadata.json against schema 1.2/1.3.

See ../references/hierarchy-metadata-schema.md. Every 1.3 field is optional,
so a valid 1.2 document is also valid under 1.3.

Usage: python3 metadata_schema.py path/to/hierarchy-metadata.json
"""
import json
import sys

SUPPORTED_VERSIONS = {"1.2", "1.3"}
NODE_TYPES = {"actor", "boundary", "control", "entity"}
NODE_STATUSES = {"available", "decomposed", "leaf"}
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
