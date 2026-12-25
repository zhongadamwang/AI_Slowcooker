"""Backfill preview: propose dispositions and domain classes for an orgModel process (schema 1.4).

Preview (writes nothing in the orgModel):
    python3 backfill.py PROCESS_FOLDER [PROCESS_FOLDER ...] [--plan PLAN.json]

For every control it proposes `decomposed` when it has a sub-model folder and `planned` otherwise;
for every entity participant, in every diagram, a domain_class matched by its id or its label
against the classes of its model's domain-model.md. With --plan, the proposals are also saved as
an editable JSON plan; that file is the only thing written.

Apply (only entries marked confirmed are written):
    python3 backfill.py --apply PLAN.json

In the plan, set "confirmed": true on each entry the owner accepts, and for a control choose
"disposition" (planned, leaf-by-decision or out-of-scope) and write its "rationale". Applying
adds a '%% Disposition:' comment after the control's declaration in its collaboration.md, records
confirmed domain classes on the entity nodes of hierarchy-metadata.json, and then runs the
build/refresh operation. The whole plan is checked first; if any confirmed entry is invalid,
nothing is written.
"""
import argparse
import json
import re
import sys
from pathlib import Path

from build_metadata import (DISPOSITION, FENCE, METADATA_FILE, build, markdown_tables, parse_collaboration,
                            refresh)

PLAN_VERSION = "1.0"
CHOICES = ("planned", "leaf-by-decision", "out-of-scope")
CLASS_LINE = re.compile(r"^\s*class\s+([A-Za-z_]\w*)", re.M)


def model_file(rel, name):
    return f"{rel}/{name}" if rel else name


def class_names(path):
    """Class names of a domain-model.md: its entities table's first column and its class diagrams."""
    if not path.is_file():
        return []
    text = path.read_text(encoding="utf-8")
    names = []
    for heading, header, rows in markdown_tables(text):
        if re.search(r"entit|business class", heading, re.I) and header and header[0].lower() == "class":
            names += [re.sub(r"[`*_]|\[|\]\([^)]*\)", "", r[0]).strip() for r in rows if r and r[0].strip()]
            break
    for block in FENCE.findall(text):
        if block.lstrip().startswith("classDiagram"):
            names += CLASS_LINE.findall(block)
    return list(dict.fromkeys(n for n in names if n))


def match_class(pid, label, classes):
    """(class, how) for an entity participant: by id, by label without spaces, case-insensitively; or (None, 'none')."""
    if pid in classes:
        return pid, "name"
    squeezed = re.sub(r"[^A-Za-z0-9]", "", label or "")
    for how, key in (("label", squeezed), ("name", pid.lower()), ("label", squeezed.lower())):
        for c in classes:
            if c == key or c.lower() == key:
                return c, how
    return None, "none"


def preview(process_dir):
    """Return the plan (a dict) for one process folder, without writing anything."""
    process_dir = Path(process_dir)
    meta = process_dir / METADATA_FILE
    existing = json.loads(meta.read_text(encoding="utf-8")) if meta.exists() else None
    doc, _ = build(process_dir, existing)
    nodes = doc["nodes"]
    models = [""] + sorted(n["folder"] for n in nodes.values() if n.get("status") == "decomposed" and n.get("folder"))
    dispositions, classes = [], []
    for rel in models:
        source = model_file(rel, "collaboration.md")
        known = class_names(process_dir / model_file(rel, "domain-model.md"))
        parts = parse_collaboration(process_dir / source)[0]
        for key, node in nodes.items():
            if node["type"] != "control" or node["source_diagram"] != source:
                continue
            current = node.get("disposition") or ("decomposed" if node["status"] == "decomposed" else None)
            proposed = "decomposed" if node["status"] == "decomposed" else "planned"
            entry = {"model": source, "control": key.split(".")[-1], "node": key, "label": node["label"],
                     "current": current, "proposed": proposed}
            if proposed != "decomposed":
                entry.update(disposition=current or proposed, rationale=node.get("disposition_rationale", ""),
                             confirmed=False)
            dispositions.append(entry)
        for p in parts:
            if p["type"] != "entity":
                continue
            key = next((k for k, n in nodes.items() if n["source_diagram"] == source and k.split(".")[-1] == p["id"]), None)
            found, how = match_class(p["id"], p["label"], known)
            entry = {"model": source, "entity": p["id"], "label": p["label"], "node": key,
                     "current": nodes[key].get("domain_class") if key else None, "proposed": found, "match": how}
            if key is None:
                origin = next((n["source_diagram"] for k, n in nodes.items() if k.split(".")[-1] == p["id"]), None)
                entry["note"] = f"re-declared; its node belongs to {origin}, where its class is recorded"
            else:
                entry.update(domain_class=entry["current"] or found, confirmed=False)
            classes.append(entry)
    return {"plan_version": PLAN_VERSION, "process": str(process_dir), "status": "UNCONFIRMED",
            "dispositions": dispositions, "domain_classes": classes}


def summary(plan):
    d, c = plan["dispositions"], plan["domain_classes"]
    count = lambda items, key, value: sum(1 for i in items if i.get(key) == value)
    return {"controls": len(d), "decomposed": count(d, "proposed", "decomposed"), "planned": count(d, "proposed", "planned"),
            "already_recorded": sum(1 for i in d if i["current"] and i["current"] != "decomposed"),
            "entities": len(c), "matched": sum(1 for i in c if i["proposed"]),
            "by_name": count(c, "match", "name"), "by_label": count(c, "match", "label"), "unmatched": count(c, "match", "none"),
            "redeclared": sum(1 for i in c if i["node"] is None)}


def render(plan):
    s = summary(plan)
    lines = [f"## Backfill preview: {plan['process']}", "",
             "**UNCONFIRMED PROPOSALS.** Nothing has been written. A proposed `planned` is not a decision: the model's "
             "owner chooses each disposition and writes its rationale.", "",
             f"- Controls: {s['controls']} — decomposed {s['decomposed']}, proposed planned {s['planned']}"
             f" ({s['already_recorded']} already have a recorded disposition)",
             f"- Entity participants: {s['entities']} — matched {s['matched']} (by name {s['by_name']}, by label "
             f"{s['by_label']}), unmatched {s['unmatched']}; {s['redeclared']} are re-declared from a model above", "",
             "### Dispositions", "", "| Model | Control | Label | Current | Proposed |", "|---|---|---|---|---|"]
    lines += [f"| {d['model']} | `{d['control']}` | {d['label']} | {d['current'] or 'not recorded'} | {d['proposed']} |"
              for d in plan["dispositions"]]
    lines += ["", "### Domain classes", "", "| Model | Entity | Label | Proposed class | Match |", "|---|---|---|---|---|"]
    lines += [f"| {c['model']} | `{c['entity']}` | {c['label']} | {c['proposed'] or '—'} | {c['match']}"
              + (" (re-declared)" if c["node"] is None else "") + " |" for c in plan["domain_classes"]]
    return "\n".join(lines) + "\n"


def insert_comment(text, pid, disposition, rationale):
    """Add or replace the '%% Disposition:' comment for pid, right after its first declaration."""
    comment = f"%% Disposition: {pid} → {disposition} — {rationale}"
    existing = [m for m in DISPOSITION.finditer(text) if m.group(1) == pid]
    if existing:
        m = existing[0]  # the pattern's \s* may reach into neighbouring lines: replace only the comment's own line
        start = text.index("%%", m.start())
        line_start = text.rfind("\n", 0, start) + 1
        line_end = text.find("\n", start)
        line_end = len(text) if line_end < 0 else line_end
        return text[:line_start] + text[line_start:start] + comment + text[line_end:]
    decl = re.compile(rf"^([ \t]*)(?:participant|actor)\s+{re.escape(pid)}(?=[\s@]|$).*$", re.M)
    m = decl.search(text)
    if m is None:
        raise ValueError(f"no declaration of {pid!r}")
    return text[:m.end()] + "\n" + m.group(1) + comment + text[m.end():]


def apply(plan_path, now=None):
    """Write the confirmed entries of a plan file (one process, or {"plans": [...]}).

    Returns (written lines, errors). Every plan is checked first; nothing is written on any error."""
    data = json.loads(Path(plan_path).read_text(encoding="utf-8"))
    checked = [check_plan(plan) for plan in data.get("plans", [data])]
    errors = [e for _, _, _, errs in checked for e in errs]
    if errors:
        return [], errors
    written = []
    for process_dir, edits, classes, _ in checked:
        written += write_plan(process_dir, edits, classes, now)
    return written, []


def check_plan(plan):
    """(process folder, diagram edits, domain classes, errors) for the confirmed entries of one plan."""
    process_dir = Path(plan["process"])
    current = preview(process_dir)
    nodes_by_model = {(d["model"], d["control"]) for d in current["dispositions"] if d["proposed"] != "decomposed"}
    errors, edits, classes = [], {}, {}
    for d in plan.get("dispositions", []):
        if not d.get("confirmed"):
            continue
        where = f"{d.get('model')}: {d.get('control')}"
        if (d.get("model"), d.get("control")) not in nodes_by_model:
            errors.append(f"{where}: not an undecomposed control of this process (the model changed; preview again)")
        elif d.get("disposition") not in CHOICES:
            errors.append(f"{where}: disposition must be one of {', '.join(CHOICES)}")
        elif not str(d.get("rationale") or "").strip() or "\n" in d["rationale"]:
            errors.append(f"{where}: a confirmed disposition needs a one-line rationale")
        else:
            edits.setdefault(d["model"], []).append((d["control"], d["disposition"], d["rationale"].strip()))
    entity_nodes = {c["node"] for c in current["domain_classes"] if c["node"]}
    for c in plan.get("domain_classes", []):
        if not c.get("confirmed"):
            continue
        where = f"{c.get('model')}: {c.get('entity')}"
        if c.get("node") not in entity_nodes:
            errors.append(f"{where}: no entity node to record the class on (re-declared or removed)")
        elif not str(c.get("domain_class") or "").strip():
            errors.append(f"{where}: a confirmed entry needs a domain_class")
        else:
            classes[c["node"]] = c["domain_class"].strip()
    return process_dir, edits, classes, [f"{plan['process']}: {e}" for e in errors]


def write_plan(process_dir, edits, classes, now):
    written = []
    for source, items in edits.items():
        path = process_dir / source
        text = path.read_text(encoding="utf-8")
        for pid, disposition, rationale in items:
            text = insert_comment(text, pid, disposition, rationale)
        path.write_text(text, encoding="utf-8")
        written.append(f"{source}: {len(items)} disposition comment(s)")
    if classes:
        meta = process_dir / METADATA_FILE
        doc = json.loads(meta.read_text(encoding="utf-8"))
        for key, name in classes.items():
            doc["nodes"][key]["domain_class"] = name
        meta.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        written.append(f"{METADATA_FILE}: {len(classes)} domain_class value(s)")
    if written:
        status, warnings, errs = refresh(process_dir, now=now)
        written.append(f"refresh: {status.upper()}")
        written += [f"  WARN {w}" for w in warnings] + [f"  ERROR {e}" for e in errs]
    return [f"{process_dir}: {w}" if not w.startswith("  ") else w for w in written]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("folders", nargs="*", help="orgModel process folders to preview")
    parser.add_argument("--plan", metavar="FILE", help="also save the proposals as an editable JSON plan")
    parser.add_argument("--apply", metavar="FILE", help="write the confirmed entries of a plan")
    args = parser.parse_args(argv)
    if args.apply:
        written, errors = apply(args.apply)
        for e in errors:
            print(f"ERROR {e}")
        if errors:
            print("Nothing written.")
            return 1
        print("\n".join(written) or "No confirmed entries: nothing written.")
        return 0
    if not args.folders:
        parser.error("give one or more process folders, or --apply PLAN")
    plans = [preview(f) for f in args.folders]
    for plan in plans:
        print(render(plan))
    if args.plan:
        data = plans[0] if len(plans) == 1 else {"plan_version": PLAN_VERSION, "plans": plans}
        Path(args.plan).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Plan saved to {args.plan}. Set \"confirmed\": true on accepted entries, then run --apply.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
