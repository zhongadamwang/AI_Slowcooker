#!/usr/bin/env python3
"""Build Process Navigator scene data (format 1.3) from the orgModel.

Reads OrgDocument/orgModel/hierarchy-index.json for every process and the models below it, each model's
collaboration.md (participants with edps-hierarchy-management's parser; messages, in written order, with their
caption, arrow and the alt/opt/loop block and branch they sit in), each process's hierarchy-metadata.json (an
entity's domain_class) and the organization's domain-model.md, and writes one JSON document in the format of
references/scene-data-format.md. Each participant gets its figure (an actor is a person, or the parent process
when the model above decomposes it into this one) and each step the items it moves: a message to an entity whose
caption starts with an input verb (Read, Run, Check, ...) is an input from it, one with a deliverable verb (Write,
Update, Create, Record, ...) a deliverable into it, and a reply carries what was written since its request. The
verb lists are the defaults below, extended or replaced by the organization's navigator-settings.json. Each scene
also carries the text of its model's process.md (the flow) and domain-model.md, for the page to show.

Usage:
  python3 build_scene_data.py [--orgmodel DIR] [--repo-root DIR] [--out FILE] [--check]

  --orgmodel   orgModel folder (default: OrgDocument/orgModel)
  --repo-root  paths in the output are relative to it (default: two levels above --orgmodel)
  --out        file to write; without it the document is printed
  --check      do not write; exit 1 if --out is missing or differs apart from generated_at

Anything the builder cannot read is listed in the document's `warnings` and printed to stderr. The exit code
is 1 when the result does not pass scene_format.validate, 0 otherwise.
"""
import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scene_format import ARROWS, FORMAT, VERSION, validate  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "edps-hierarchy-management" / "scripts"))
from build_metadata import (BOX, DECL, END, FENCE, INDEX_FILE, ORGANIZATION_DOMAIN_MODEL,  # noqa: E402
                            organization_master_data, parse_collaboration)

_ARROW_RE = "|".join(re.escape(a) for a in sorted(ARROWS, key=len, reverse=True))
MESSAGE = re.compile(rf"^\s*([^\s:]+?)\s*({_ARROW_RE})\s*[+-]?\s*([^\s:+-][^\s:]*)\s*(?::\s*(.*?))?\s*$")
BLOCK = re.compile(r"^\s*(alt|opt|loop|par|critical|break)\b\s*(.*?)\s*$")
BRANCH = re.compile(r"^\s*(else|and|option)\b\s*(.*?)\s*$")
RECT = re.compile(r"^\s*rect\b")
QUIET = re.compile(r"^\s*(sequenceDiagram|autonumber|activate|deactivate|title|accTitle|accDescr|create|destroy|"
                   r"links?\s|properties\s|details\s)\b", re.I)
NOTE = re.compile(r"^\s*note\b", re.I)
# Default verbs, matched on a caption's first word ignoring case. An organization extends or replaces them in
# navigator-settings.json beside its index (references/scene-data-format.md, Settings).
INPUT_VERBS = ("read", "run", "check", "explore", "review", "inspect", "view", "open", "load", "fetch", "query",
               "consult", "use", "look")
DELIVERABLE_VERBS = ("write", "update", "create", "record", "store", "save", "log", "add", "replace", "rename", "mark",
                     "refresh", "draft", "register", "append", "set", "put", "post", "publish", "generate", "produce",
                     "fill", "edit")
VERB = re.compile(r"^\s*([A-Za-z]+)")
SETTINGS_FILE = "navigator-settings.json"
SETTINGS_FORMAT = "navigator-settings"
SETTINGS_KEYS = {"format", "format_version", "description", "input_verbs", "deliverable_verbs", "replace_default_verbs"}


class SettingsError(ValueError):
    """The organization's navigator-settings.json cannot be used."""


def load_verbs(orgmodel_dir):
    """({"input": [...], "deliverable": [...]}, settings path or None) from the defaults and the settings file."""
    path = Path(orgmodel_dir) / SETTINGS_FILE
    verbs = {"input": list(INPUT_VERBS), "deliverable": list(DELIVERABLE_VERBS)}
    if not path.exists():
        return verbs, None
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as exc:
        raise SettingsError(f"{path}: not valid JSON ({exc})")
    problems = []
    if not isinstance(doc, dict):
        raise SettingsError(f"{path}: must be a JSON object")
    if doc.get("format") != SETTINGS_FORMAT or doc.get("format_version") != "1.0":
        problems.append(f'format must be "{SETTINGS_FORMAT}" and format_version "1.0"')
    unknown = set(doc) - SETTINGS_KEYS
    if unknown:
        problems.append(f"unknown keys {sorted(unknown)}")
    for key in ("input_verbs", "deliverable_verbs"):
        if not all(isinstance(v, str) and re.fullmatch(r"[A-Za-z]+", v) for v in doc.get(key, []) or []) \
                or not isinstance(doc.get(key, []), list):
            problems.append(f"{key} must be a list of single words")
    if not isinstance(doc.get("replace_default_verbs", False), bool):
        problems.append("replace_default_verbs must be true or false")
    if problems:
        raise SettingsError(f"{path}: " + "; ".join(problems))
    own = {"input": [v.lower() for v in doc.get("input_verbs", [])],
           "deliverable": [v.lower() for v in doc.get("deliverable_verbs", [])]}
    both = set(own["input"]) & set(own["deliverable"])
    if both:
        raise SettingsError(f"{path}: {sorted(both)} listed as both input and deliverable verbs")
    if doc.get("replace_default_verbs"):
        verbs = own
    else:
        # the organization's own choice wins when it moves a default verb to the other list
        verbs = {"input": [v for v in verbs["input"] if v not in own["deliverable"]] + own["input"],
                 "deliverable": [v for v in verbs["deliverable"] if v not in own["input"]] + own["deliverable"]}
    return {k: sorted(set(v)) for k, v in verbs.items()}, path


def read_messages(body, where):
    """(steps, blocks, warnings) for one sequenceDiagram body.

    steps: [{"from", "to", "text", "arrow", "kind", "block", "branch"}] in written order (no "n" yet).
    blocks: [{"id", "kind", "parent", "parent_branch", "branches": [{"label", "first", "last"}]}]; branch ranges
    are step positions in this body and cover the steps of nested blocks too.
    """
    steps, blocks, warnings = [], [], []
    stack = []  # "box", "rect" or a block dict, innermost last
    for lineno, line in enumerate(body.splitlines(), 1):
        stripped = line.strip()
        if not stripped or stripped.startswith("%%") or QUIET.match(line) or DECL.match(line):
            continue
        if BOX.match(line) and not any(isinstance(s, dict) for s in stack) and "box" not in stack:
            stack.append("box")
            continue
        if RECT.match(line):
            stack.append("rect")
            continue
        m = BLOCK.match(line)
        if m:
            outer = next((s for s in reversed(stack) if isinstance(s, dict)), None)
            block = {"id": None, "kind": m.group(1), "parent": outer["id"] if outer else None,
                     "parent_branch": len(outer["branches"]) - 1 if outer else None,
                     "branches": [{"label": m.group(2) or None, "first": None, "last": None}]}
            blocks.append(block)
            block["id"] = f"b{len(blocks)}"
            stack.append(block)
            continue
        m = BRANCH.match(line)
        if m:
            top = stack[-1] if stack else None
            if isinstance(top, dict) and top["kind"] in ("alt", "par", "critical"):
                top["branches"].append({"label": m.group(2) or None, "first": None, "last": None})
            else:
                warnings.append(f"{where}: line {lineno} '{stripped}' is not inside an alt, par or critical block; ignored")
            continue
        if END.match(line):
            if stack:
                stack.pop()
            else:
                warnings.append(f"{where}: line {lineno} 'end' closes nothing; ignored")
            continue
        m = MESSAGE.match(line)
        if m:
            sender, arrow, receiver, text = m.groups()
            if not text:
                warnings.append(f"{where}: line {lineno} message {sender} {arrow} {receiver} has no caption")
            inner = next((s for s in reversed(stack) if isinstance(s, dict)), None)
            n = len(steps)
            for s in stack:
                if isinstance(s, dict):
                    br = s["branches"][-1]
                    br["first"] = n if br["first"] is None else br["first"]
                    br["last"] = n
            steps.append({"from": sender, "to": receiver, "text": text or "", "arrow": arrow, "kind": ARROWS[arrow],
                          "block": inner["id"] if inner else None,
                          "branch": len(inner["branches"]) - 1 if inner else None})
            continue
        if NOTE.match(line):
            warnings.append(f"{where}: line {lineno} note is not played: '{stripped}'")
            continue
        warnings.append(f"{where}: line {lineno} could not be read: '{stripped}'")
    if any(isinstance(s, dict) for s in stack):
        warnings.append(f"{where}: {sum(isinstance(s, dict) for s in stack)} block(s) are not closed with 'end'")
    return steps, blocks, warnings


def add_roles_and_items(scene, classes, warnings, verbs):
    """Give each participant its figure and entity class, and each step the items it moves."""
    parent = scene["parent"]["participant"] if scene["parent"] else None
    by_id = {p["id"]: p for p in scene["participants"]}
    for p in scene["participants"]:
        p["figure"] = ("team" if p["id"] == parent else "person") if p["type"] == "actor" else p["type"]
        p["class"] = (classes.get(p["id"]) or p["id"]) if p["type"] == "entity" else None
    written = []  # (step, entity) for each deliverable so far
    for st in scene["steps"]:
        st["items"] = []
        target = by_id[st["to"]]
        if target["type"] == "entity" and st["kind"] != "reply":
            m = VERB.match(st["text"])
            verb = m.group(1).lower() if m else ""
            role = "in" if verb in verbs["input"] else "out" if verb in verbs["deliverable"] else None
            if role:
                st["items"].append({"entity": target["id"], "class": target["class"], "role": role, "written_at": None})
                if role == "out":
                    written.append((st["n"], target["id"]))
            else:
                warnings.append(f"{scene['path']}: step {st['n']} '{st['text']}' goes to entity {target['id']} but "
                                f"'{verb or st['text']}' is neither an input nor a deliverable verb; shown with its caption and no item")
        elif st["kind"] == "reply":
            request = next((r for r in reversed(scene["steps"][:st["n"]])
                            if r["kind"] == "request" and r["from"] == st["to"] and r["to"] == st["from"]), None)
            if request is None:
                warnings.append(f"{scene['path']}: step {st['n']} reply '{st['text']}' has no request from "
                                f"{st['to']} to {st['from']} before it; it carries no items")
                continue
            seen = set()
            for n, entity in written:
                if request["n"] < n < st["n"] and entity not in seen:
                    seen.add(entity)
                    st["items"].append({"entity": entity, "class": by_id[entity]["class"], "role": "carry", "written_at": n})


def domain_classes(process_dir):
    """{(diagram path relative to the process, participant id): domain_class} from hierarchy-metadata.json."""
    meta = process_dir / "hierarchy-metadata.json"
    if not meta.exists():
        return {}
    nodes = json.loads(meta.read_text(encoding="utf-8")).get("nodes", {})
    return {(n.get("source_diagram"), key.split(".")[-1]): n["domain_class"]
            for key, n in nodes.items() if n.get("domain_class")}


def _rel(path, root):
    return Path(os.path.relpath(path, root)).as_posix()


DOCUMENTS = {"flow": "process.md", "domain_model": "domain-model.md"}


def documents(folder, repo_root):
    """{kind: {"path", "text"} or None} for the model's flow and domain model."""
    out = {}
    for kind, name in DOCUMENTS.items():
        path = folder / name
        out[kind] = {"path": _rel(path, repo_root), "text": path.read_text(encoding="utf-8")} if path.is_file() else None
    return out


def build_scene(sid, name, process, level, folder, repo_root, warnings):
    """One scene from a model folder, and its decomposition links {child folder: participant}."""
    path = folder / "collaboration.md"
    rel = _rel(path, repo_root)
    scene = {"id": sid, "name": name, "process": process, "level": level, "path": rel, "parent": None,
             "participants": [], "boxes": [], "steps": [], "blocks": [], "documents": documents(folder, repo_root)}
    if not path.exists():
        warnings.append(f"{rel}: listed in the index but missing; the scene is empty")
        return scene, {}
    participants, boxes, _, decompositions, found = parse_collaboration(path)
    warnings.extend(found)
    scene["participants"] = [{"id": p["id"], "label": p["label"], "type": p["type"], "box": p["box"], "sub_scene": None}
                             for p in participants]
    scene["boxes"] = [{"label": b["label"], "participants": b["participants"]} for b in boxes]
    bodies = [b for b in FENCE.findall(path.read_text(encoding="utf-8")) if b.lstrip().startswith("sequenceDiagram")]
    if not bodies:
        warnings.append(f"{rel}: no sequence diagram; the scene is empty")
    known = {p["id"] for p in participants}
    for body in bodies:
        steps, blocks, found = read_messages(body, rel)
        warnings.extend(found)
        offset, renumber = len(scene["steps"]), {}
        for b in blocks:
            renumber[b["id"]] = f"b{len(scene['blocks']) + 1}"
            b["id"] = renumber[b["id"]]
            b["parent"] = renumber.get(b["parent"], b["parent"])
            for br in b["branches"]:
                if br["first"] is not None:
                    br["first"] += offset
                    br["last"] += offset
            scene["blocks"].append(b)
        for st in steps:
            st["block"] = renumber.get(st["block"], st["block"])
            missing = [x for x in (st["from"], st["to"]) if x not in known]
            if missing:
                warnings.append(f"{rel}: message '{st['text']}' names {', '.join(sorted(set(missing)))}, "
                                f"not declared as a participant; the message is not played")
                continue
            scene["steps"].append(dict(st, n=len(scene["steps"])))
        if len(scene["steps"]) != offset + len(steps):
            # A dropped message shifts the positions after it; recount branch ranges from the steps.
            recount(scene)
    for b in scene["blocks"]:
        if all(br["first"] is None for br in b["branches"]):
            warnings.append(f"{rel}: {b['kind']} block '{b['branches'][0]['label'] or ''}' has no messages")
    return scene, decompositions


def recount(scene):
    """Recompute every branch's first and last step from the steps' block and branch, including nested blocks."""
    blocks = {b["id"]: b for b in scene["blocks"]}
    for b in blocks.values():
        for br in b["branches"]:
            br["first"] = br["last"] = None
    for st in scene["steps"]:
        bid, branch = st["block"], st["branch"]
        while bid is not None:
            br = blocks[bid]["branches"][branch]
            br["first"] = st["n"] if br["first"] is None else br["first"]
            br["last"] = st["n"]
            bid, branch = blocks[bid]["parent"], blocks[bid]["parent_branch"]


def build(orgmodel_dir, repo_root=None, now=None, only=None):
    """The scene data document. With `only` (a set of process folders), only those processes are read."""
    orgmodel_dir = Path(orgmodel_dir).resolve()
    repo_root = Path(repo_root).resolve() if repo_root else orgmodel_dir.parents[1]
    warnings, sources = [], []
    verbs, settings = load_verbs(orgmodel_dir)
    index_path = orgmodel_dir / INDEX_FILE
    index = json.loads(index_path.read_text(encoding="utf-8"))
    sources.append({"kind": "index", "path": _rel(index_path, repo_root)})

    processes, scenes, links, classes = [], {}, {}, {}
    for proc in index.get("processes", []):
        pid = proc["folder"]
        if only is not None and pid not in only:
            continue
        declared = domain_classes(orgmodel_dir / pid)
        processes.append({"id": pid, "name": proc.get("name") or pid, "scene": pid})
        models = [(pid, proc.get("name") or pid, 1)] + [(m["path"], m.get("name") or m["path"], m["level"])
                                                       for m in proc.get("models") or []]
        for sid, name, level in models:
            scene, decompositions = build_scene(sid, name, pid, level, orgmodel_dir / sid, repo_root, warnings)
            scenes[sid] = scene
            links[sid] = decompositions
            diagram = "collaboration.md" if sid == pid else f"{sid[len(pid) + 1:]}/collaboration.md"
            classes[sid] = {participant: cls for (d, participant), cls in declared.items() if d == diagram}
            if (orgmodel_dir / sid / "collaboration.md").exists():
                sources.append({"kind": "collaboration", "path": scene["path"]})
            for kind, doc in scene["documents"].items():
                if doc:
                    sources.append({"kind": "process" if kind == "flow" else "domain-model", "path": doc["path"]})

    for sid, decompositions in links.items():
        scene = scenes[sid]
        by_id = {p["id"]: p for p in scene["participants"]}
        for child_folder, participant in decompositions.items():
            child = f"{sid}/{child_folder}"
            if child not in scenes:
                warnings.append(f"{scene['path']}: {participant} decomposes into {child_folder}/collaboration.md, "
                                f"which the index does not list; no sub-scene")
            elif participant not in by_id:
                warnings.append(f"{scene['path']}: decomposition of {participant}, which is not a participant; no sub-scene")
            elif scenes[child]["parent"] is not None:
                warnings.append(f"{scene['path']}: {child} is already the sub-scene of {scenes[child]['parent']['participant']}")
            else:
                by_id[participant]["sub_scene"] = child
                scenes[child]["parent"] = {"scene": sid, "participant": participant}
    for sid, scene in scenes.items():
        add_roles_and_items(scene, classes[sid], warnings, verbs)
    roots = {p["scene"] for p in processes}
    for sid, scene in scenes.items():
        if sid not in roots and scene["parent"] is None:
            warnings.append(f"{scene['path']}: no participant of the model above decomposes into it; "
                            f"the scene can be opened from the process list only")

    org_path = orgmodel_dir / ORGANIZATION_DOMAIN_MODEL
    organization = {"domain_model": _rel(org_path, repo_root) if org_path.exists() else None,
                    "classes": sorted(organization_master_data(orgmodel_dir)) if org_path.exists() else []}
    if org_path.exists():
        sources.append({"kind": "domain-model", "path": organization["domain_model"]})
    if settings:
        sources.append({"kind": "settings", "path": _rel(settings, repo_root)})

    now = now or datetime.now(timezone.utc)
    return {"format": FORMAT, "format_version": VERSION,
            "generated_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "sources": sources,
            "processes": processes, "scenes": list(scenes.values()), "organization": organization,
            "verbs": verbs, "warnings": warnings}


def same_content(a, b):
    strip = lambda d: {k: v for k, v in d.items() if k != "generated_at"}  # noqa: E731
    return strip(a) == strip(b)


def summary(doc):
    scenes = doc["scenes"]
    return (f"{len(doc['processes'])} processes, {len(scenes)} scenes, {sum(len(s['participants']) for s in scenes)} "
            f"participants, {sum(len(s['steps']) for s in scenes)} steps, {sum(len(s['blocks']) for s in scenes)} blocks, "
            f"{len(doc['warnings'])} warnings")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("--orgmodel", default="OrgDocument/orgModel")
    parser.add_argument("--repo-root")
    parser.add_argument("--out")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    if args.check and not args.out:
        parser.error("--check needs --out")
    try:
        doc = build(args.orgmodel, args.repo_root)
    except SettingsError as exc:
        print(f"ERROR {exc}", file=sys.stderr)
        return 1
    for w in doc["warnings"]:
        print(f"WARNING {w}", file=sys.stderr)
    problems = validate(doc)
    if problems:
        for p in problems:
            print(f"ERROR {p}", file=sys.stderr)
        return 1
    text = json.dumps(doc, indent=2, ensure_ascii=False) + "\n"
    if not args.out:
        sys.stdout.write(text)
        return 0
    out = Path(args.out)
    old = json.loads(out.read_text(encoding="utf-8")) if out.exists() else None
    if args.check:
        fresh = old is not None and same_content(old, doc)
        print(f"{'UP TO DATE' if fresh else 'OUT OF DATE'} {out}: {summary(doc)}")
        return 0 if fresh else 1
    if old is not None and same_content(old, doc):
        print(f"UNCHANGED {out}: {summary(doc)}")
        return 0
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"WROTE {out}: {summary(doc)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
