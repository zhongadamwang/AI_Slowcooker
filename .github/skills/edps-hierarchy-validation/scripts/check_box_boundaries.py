"""HX-6 Box Boundary Consistency: compare hierarchy-metadata.json box data with the diagrams.

For every node that records `box_boundary` (schema 1.3), the participant must be declared
inside that box in its `source_diagram` (or outside every box when the value is null), and
every `box_boundaries` entry must list the boxes and members the diagram actually has.
A 1.2 file, which records no box data, passes.

Usage: python3 check_box_boundaries.py PROCESS_FOLDER [PROCESS_FOLDER ...]
Exit status 1 when any ERROR is found.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "edps-hierarchy-management" / "scripts"))
from build_metadata import parse_collaboration  # noqa: E402  (shared Mermaid parser)

RULE = "HX-6"


def check(process_dir):
    """Return a list of findings: dicts with rule, severity, location, message."""
    process_dir = Path(process_dir)
    meta_path = process_dir / "hierarchy-metadata.json"
    if not meta_path.exists():
        return []
    doc = json.loads(meta_path.read_text(encoding="utf-8"))
    findings, diagrams = [], {}

    def diagram(source):
        if source not in diagrams:
            path = process_dir / source
            if not path.exists():
                diagrams[source] = None
            else:
                parts, boxes, _, _, _ = parse_collaboration(path)
                diagrams[source] = ({p["id"]: p["box"] for p in parts}, {b["label"]: b["participants"] for b in boxes})
        return diagrams[source]

    def error(location, message):
        findings.append({"rule": RULE, "severity": "ERROR", "location": location, "message": message})

    for key, node in doc.get("nodes", {}).items():
        if "box_boundary" not in node:
            continue  # not recorded (schema 1.2 node)
        source = node.get("source_diagram")
        parsed = diagram(source)
        if parsed is None:
            error(f"nodes.{key}", f"source_diagram {source!r} does not exist")
            continue
        declared, boxes = parsed
        alias = key.split(".")[-1]  # qualified keys (Parent.Alias) keep the diagram alias last
        if alias not in declared:
            error(f"nodes.{key}", f"participant {alias!r} is not declared in {source}")
        elif declared[alias] != node["box_boundary"]:
            where = f"box {declared[alias]!r}" if declared[alias] else "outside every box"
            error(f"nodes.{key}", f"box_boundary is {node['box_boundary']!r} but {source} declares it {where}")

    for source, entries in (doc.get("box_boundaries") or {}).items():
        parsed = diagram(source)
        if parsed is None:
            error(f"box_boundaries[{source}]", "diagram does not exist")
            continue
        _, boxes = parsed
        recorded = [b.get("label") for b in entries]
        if recorded != list(boxes):
            error(f"box_boundaries[{source}]", f"boxes recorded as {recorded} but the diagram has {list(boxes)}")
        for box in entries:
            members = [m.split(".")[-1] for m in box.get("participants", [])]
            actual = boxes.get(box.get("label"))
            if actual is not None and not set(members) <= set(actual):
                error(f"box_boundaries[{source}] {box.get('label')!r}",
                      f"lists {sorted(set(members) - set(actual))}, which the diagram does not declare in this box")
    return findings


def main(argv):
    if len(argv) < 2:
        print(__doc__.strip().splitlines()[-2])
        return 2
    failed = False
    for folder in argv[1:]:
        findings = check(folder)
        print(f"{RULE} {'PASS' if not findings else 'FAIL'} {folder}")
        for f in findings:
            print(f"  {f['severity']} {f['location']}: {f['message']}")
        failed |= bool(findings)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
