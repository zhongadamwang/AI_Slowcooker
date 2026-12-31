#!/usr/bin/env python3
"""Check the shape of a boundary's api-model.json, and write api-model.md from it.

The shape is defined in edps-model-validatealignment's cross-model alignment contract, Section 3.4. This script checks
only what the file says about itself (fields, ID formats, unique IDs and error codes); whether its actors, use cases,
entities and messages agree with the boundary's other models is checked by edps-model-validatealignment.

Usage:
  python3 api_model.py --check FILE [FILE ...]
  python3 api_model.py --render FILE [--out PATH]

  --check   report every shape problem; exit code 1 when there is one
  --render  write api-model.md beside FILE (or to --out), naming actors and entities from the boundary's
            use-case-model.json and domain-model.md when they are in the same folder
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "edps-model-validatealignment" / "scripts"))
from alignment_loader import parse_domain_model  # noqa: E402

OPERATION_ID = re.compile(r"^OP-\d{3}$")
RULE_ID = re.compile(r"^BR-\d{3}$")
MODEL_FIELDS = ("model_id", "boundary_ref", "changelog", "operations")
OPERATION_FIELDS = ("operation_id", "name", "caller_refs", "message", "use_case_refs", "reads", "changes",
                    "request", "response", "errors")
NON_EMPTY = ("caller_refs", "use_case_refs")


def text(value):
    return isinstance(value, str) and value.strip() != ""


def check(model):
    """Shape problems of an api-model.json, as 'where: what' strings; empty when the shape is valid."""
    if not isinstance(model, dict):
        return ["model: not a JSON object"]
    problems = [f"model: missing {f}" for f in MODEL_FIELDS if f not in model]
    for f in ("model_id", "boundary_ref"):
        if f in model and not text(model[f]):
            problems.append(f"model: {f} must be a non-empty string")
    changelog = model.get("changelog")
    if "changelog" in model and (not isinstance(changelog, list) or not changelog):
        problems.append("model: changelog must be a non-empty list")
    operations = model.get("operations")
    if "operations" in model and not isinstance(operations, list):
        return problems + ["model: operations must be a list"]
    seen = set()
    for n, op in enumerate(operations or []):
        where = f"operations[{n}]"
        if not isinstance(op, dict):
            problems.append(f"{where}: not a JSON object")
            continue
        oid = op.get("operation_id")
        if text(oid):
            where = oid
            if not OPERATION_ID.match(oid):
                problems.append(f"{where}: operation_id must look like OP-001")
            if oid in seen:
                problems.append(f"{where}: operation_id used more than once")
            seen.add(oid)
        problems += [f"{where}: missing {f}" for f in OPERATION_FIELDS if f not in op]
        for f in ("name", "message"):
            if f in op and not text(op[f]):
                problems.append(f"{where}: {f} must be a non-empty string")
        for f in ("caller_refs", "use_case_refs", "reads", "changes"):
            if f in op and (not isinstance(op[f], list) or not all(text(v) for v in op[f])):
                problems.append(f"{where}: {f} must be a list of strings")
            elif f in NON_EMPTY and f in op and not op[f]:
                problems.append(f"{where}: {f} must name at least one")
        for f in ("request", "response"):
            if f in op and not isinstance(op[f], list):
                problems.append(f"{where}: {f} must be a list")
                continue
            for k, fld in enumerate(op.get(f) or []):
                at = f"{where}.{f}[{k}]"
                if not isinstance(fld, dict) or not text(fld.get("name")):
                    problems.append(f"{at}: a field needs a name")
                elif ("entity_ref" in fld) == ("type" in fld):
                    problems.append(f"{at} ({fld['name']}): give either entity_ref or type, not both or neither")
        if "errors" in op and not isinstance(op["errors"], list):
            problems.append(f"{where}: errors must be a list")
            continue
        codes = set()
        for k, err in enumerate(op.get("errors") or []):
            at = f"{where}.errors[{k}]"
            if not isinstance(err, dict) or not text(err.get("code")) or not text(err.get("condition")):
                problems.append(f"{at}: an error needs a code and a condition")
                continue
            if "rule_ref" in err and not (text(err["rule_ref"]) and RULE_ID.match(err["rule_ref"])):
                problems.append(f"{at}: rule_ref must be a rule ID like BR-001")
            if err["code"] in codes:
                problems.append(f"{at}: error code {err['code']} used more than once")
            codes.add(err["code"])
    return problems


def names(folder):
    """({actor_id: name}, {entity_id: name}) from the boundary's use-case model and domain model, when present."""
    actors, entities = {}, {}
    ucm = folder / "use-case-model.json"
    if ucm.is_file():
        try:
            actors = {a["actor_id"]: a.get("actor_name", a["actor_id"])
                      for a in json.loads(ucm.read_text(encoding="utf-8")).get("actors", []) if "actor_id" in a}
        except (ValueError, TypeError, KeyError):
            actors = {}
    dm = folder / "domain-model.md"
    if dm.is_file():
        entities = parse_domain_model(dm, "").entities
    return actors, entities


def render(model, folder=None):
    """api-model.md for `model`; actor and entity names come from `folder`'s other models when given."""
    actors, entities = names(Path(folder)) if folder else ({}, {})
    actor = lambda a: f"{actors[a]} ({a})" if a in actors else a
    entity = lambda e: f"{entities[e]} ({e})" if e in entities and entities[e] != e else e
    listed = lambda refs, label: ", ".join(label(r) for r in refs) if refs else "—"

    def source(fld):
        if "entity_ref" in fld:
            prop = f".{fld['property']}" if fld.get("property") else ""
            return entity(fld["entity_ref"]) + prop
        return fld["type"] + (f": {fld['description']}" if fld.get("description") else "")

    bid = model.get("boundary_ref", "")
    out = [f"# API Model — {bid}", "",
           f"**Model**: {model.get('model_id', '')}  ", f"**Boundary**: {bid}  "]
    if model.get("generated_at"):
        out.append(f"**Generated**: {model['generated_at']}  ")
    out.append("")
    if model.get("generation_note"):
        out += [f"> {model['generation_note']}", ""]
    out += ["## Operations", ""]
    ops = model.get("operations") or []
    if not ops:
        out += ["No operations.", ""]
    for op in ops:
        out += [f"### {op['name']} *({op['operation_id']})*",
                f"**Called by**: {listed(op['caller_refs'], actor)} · **Answers**: \"{op['message']}\"  ",
                f"**Reads**: {listed(op['reads'], entity)} · **Changes**: {listed(op['changes'], entity)}", ""]
        for kind in ("request", "response"):
            if op[kind]:
                out += [f"| {kind.title()} | From |", "|---|---|"] + [f"| {f['name']} | {source(f)} |" for f in op[kind]] + [""]
        if any("rule_ref" in e for e in op["errors"]):
            out += ["| Error | When | Rule |", "|---|---|---|"]
            out += [f"| {e['code']} | {e['condition']} | {e.get('rule_ref', '—')} |" for e in op["errors"]] + [""]
        elif op["errors"]:
            out += ["| Error | When |", "|---|---|"] + [f"| {e['code']} | {e['condition']} |" for e in op["errors"]] + [""]
        out += [f"*(Boundary: {bid}; Ref: {', '.join(op['use_case_refs'])})*", ""]
    out += ["## Changelog", "", "| Version | Date | Change |", "|---|---|---|"]
    out += [f"| {c.get('version', '')} | {c.get('date', '')} | {c.get('change', '')} |" for c in model.get("changelog") or []]
    return "\n".join(out) + "\n"


def load(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8")), None
    except (OSError, ValueError) as exc:
        return None, f"{path}: cannot be read as JSON ({exc})"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", nargs="+", metavar="FILE")
    mode.add_argument("--render", metavar="FILE")
    ap.add_argument("--out")
    args = ap.parse_args(argv)
    if args.check:
        code = 0
        for path in args.check:
            model, error = load(path)
            problems = [error] if error else [f"{path}: {p}" for p in check(model)]
            print("\n".join(problems) if problems else f"{path}: valid")
            code = 1 if problems else code
        return code
    model, error = load(args.render)
    problems = [error] if error else [f"{args.render}: {p}" for p in check(model)]
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    out = Path(args.out) if args.out else Path(args.render).with_name("api-model.md")
    out.write_text(render(model, Path(args.render).parent), encoding="utf-8")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
