#!/usr/bin/env python3
"""Check the shape of a model's rules.json or a project's rules-proposal.json, and write their Markdown.

The shape is defined in edps-model-validatealignment's cross-model alignment contract, Section 3.5. This script checks
only what a file says about itself (fields, kinds, ID formats, sources, statements free of trace references); whether
a rule's targets resolve, its ID is unique across the orgModel and other models' citations resolve is checked by
check_rules.py.

Usage:
  python3 rules_model.py --check FILE [FILE ...]
  python3 rules_model.py --render FILE [--out PATH]
  python3 rules_model.py --next-id ORGMODEL [--proposal FILE]

  --check    report every shape problem, each with its RL code; exit code 1 when there is one
  --render   write rules.md (or rules-proposal.md) beside FILE, or to --out; participant labels come from the
             model's collaboration.md and the heading from its main.md when they are in the same folder
  --next-id  print the next unused rule ID across every rules.json under ORGMODEL (retired rules included),
             and the IDs a proposal already uses
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "edps-model-validatealignment" / "scripts"))
from alignment_loader import parse_collaboration_doc  # noqa: E402

RULE_ID = re.compile(r"^BR-\d{3}$")
KINDS = ("business-rule", "entity-constraint", "external-constraint")
STRENGTHS = ("must", "should")
STATUSES = ("active", "retired")
TARGETS = ("process", "participant", "entity", "transition", "use-case", "operation")
SOURCE_FIELDS = {"requirement": ("project", "requirement", "document"), "document": ("document", "location"),
                 "decision": ("project", "decision", "document"), "unknown": ("note",)}
ACTIONS = ("add", "revise", "retire")
QUOTE_MAX = 300
MODEL_FIELDS = ("model_path", "changelog", "rules")
RULE_FIELDS = ("rule_id", "title", "statement", "kind", "strength", "applies_to", "sources", "status")
# Trace references that may not appear in a statement (RL-5): requirement and project IDs, links.
TRACE_IN_TEXT = re.compile(r"\bR-\d{3}\b|\bPRJ-\d+\b|\]\(|https?://")
TARGET_LABEL = {"process": "the whole process", "participant": "participant", "entity": "entity",
                "transition": "transition", "use-case": "use case", "operation": "operation"}


def text(value):
    return isinstance(value, str) and value.strip() != ""


def check_rule(rule, where):
    """Shape problems of one rule, as 'RL-n where: what' strings."""
    if not isinstance(rule, dict):
        return [f"RL-1 {where}: not a JSON object"]
    rid = rule.get("rule_id")
    if text(rid):
        where = rid
    problems = [f"RL-1 {where}: missing {f}" for f in RULE_FIELDS if f not in rule]
    if text(rid) and not RULE_ID.match(rid):
        problems.append(f"RL-1 {where}: rule_id must look like BR-001")
    for f in ("rule_id", "title", "statement"):
        if f in rule and not text(rule[f]):
            problems.append(f"RL-1 {where}: {f} must be a non-empty string")
    for f, allowed in (("kind", KINDS), ("strength", STRENGTHS), ("status", STATUSES)):
        if f in rule and rule[f] not in allowed:
            problems.append(f"RL-1 {where}: {f} must be one of {', '.join(allowed)}")
    if "replaced_by" in rule and not (text(rule["replaced_by"]) and RULE_ID.match(rule["replaced_by"])):
        problems.append(f"RL-1 {where}: replaced_by must be a rule ID")
    if text(rule.get("statement")) and TRACE_IN_TEXT.search(rule["statement"]):
        problems.append(f"RL-5 {where}: the statement contains a requirement ID, project ID or link; "
                        "move it to sources")
    targets = rule.get("applies_to")
    if "applies_to" in rule and not isinstance(targets, list):
        problems.append(f"RL-1 {where}: applies_to must be a list")
    for k, t in enumerate(targets if isinstance(targets, list) else []):
        at = f"{where}.applies_to[{k}]"
        if not isinstance(t, dict) or t.get("type") not in TARGETS:
            problems.append(f"RL-1 {at}: type must be one of {', '.join(TARGETS)}")
        elif t["type"] != "process" and not text(t.get("ref")):
            problems.append(f"RL-1 {at}: a target of type {t['type']} needs a ref")
    sources = rule.get("sources")
    if "sources" in rule and (not isinstance(sources, list) or not sources):
        problems.append(f"RL-4 {where}: sources must name at least one source (type unknown, with a note, counts)")
    for k, s in enumerate(sources if isinstance(sources, list) else []):
        at = f"{where}.sources[{k}]"
        if not isinstance(s, dict) or s.get("type") not in SOURCE_FIELDS:
            problems.append(f"RL-4 {at}: type must be one of {', '.join(SOURCE_FIELDS)}")
            continue
        missing = [f for f in SOURCE_FIELDS[s["type"]] if not text(s.get(f))]
        if missing:
            problems.append(f"RL-4 {at}: a {s['type']} source needs {', '.join(missing)}")
        if "quote" in s and (not text(s["quote"]) or len(s["quote"]) > QUOTE_MAX):
            problems.append(f"RL-4 {at}: quote must be 1 to {QUOTE_MAX} characters")
    return problems


def check(model):
    """Shape problems of a rules.json or a rules-proposal.json, as 'RL-n where: what' strings."""
    if not isinstance(model, dict):
        return ["RL-1 model: not a JSON object"]
    if "proposals" in model:
        return check_proposal(model)
    problems = [f"RL-1 model: missing {f}" for f in MODEL_FIELDS if f not in model]
    if "model_path" in model and not text(model["model_path"]):
        problems.append("RL-1 model: model_path must be a non-empty string")
    if "changelog" in model and (not isinstance(model["changelog"], list) or not model["changelog"]):
        problems.append("RL-1 model: changelog must be a non-empty list")
    rules = model.get("rules")
    if "rules" in model and not isinstance(rules, list):
        return problems + ["RL-1 model: rules must be a list"]
    seen = set()
    for n, rule in enumerate(rules or []):
        problems += check_rule(rule, f"rules[{n}]")
        rid = rule.get("rule_id") if isinstance(rule, dict) else None
        if text(rid):
            if rid in seen:
                problems.append(f"RL-2 {rid}: rule_id used more than once in this file")
            seen.add(rid)
    return problems


def check_proposal(proposal):
    """Shape problems of a rules-proposal.json: proposals of rules for models, and statements judged not rules."""
    problems = [f"RL-1 proposal: missing {f}" for f in ("project_id", "proposals") if f not in proposal]
    if not isinstance(proposal.get("proposals"), list):
        return problems + ["RL-1 proposal: proposals must be a list"]
    seen = set()
    for n, item in enumerate(proposal["proposals"]):
        where = f"proposals[{n}]"
        if not isinstance(item, dict):
            problems.append(f"RL-1 {where}: not a JSON object")
            continue
        if item.get("action") not in ACTIONS:
            problems.append(f"RL-1 {where}: action must be one of {', '.join(ACTIONS)}")
        if not text(item.get("model_path")):
            problems.append(f"RL-1 {where}: model_path must name the rule's home model")
        problems += check_rule(item.get("rule"), where)
        rid = item.get("rule", {}).get("rule_id") if isinstance(item.get("rule"), dict) else None
        if text(rid):
            if rid in seen:
                problems.append(f"RL-2 {rid}: proposed more than once")
            seen.add(rid)
    for n, item in enumerate(proposal.get("not_rules") or []):
        if not isinstance(item, dict) or not text(item.get("text")) or not text(item.get("reason")):
            problems.append(f"RL-1 not_rules[{n}]: needs the text and the reason it is not a rule")
    return problems


def heading(folder):
    """The model's name from the first heading of its main.md, when there is one."""
    main = Path(folder) / "main.md"
    if main.is_file():
        for line in main.read_text(encoding="utf-8").splitlines():
            if line.startswith("# "):
                return line[2:].strip()
    return None


def labels(folder):
    """{participant id: label} from the model's collaboration.md, when there is one."""
    collab = Path(folder) / "collaboration.md"
    if not collab.is_file():
        return {}
    return {p["id"]: p.get("label") or p["id"] for p in parse_collaboration_doc(collab).participants}


def applies_to(rule, names):
    """'Org Model Update (participant) · ChangeRecord (entity)', grouping refs of the same type."""
    groups = {}
    for t in rule.get("applies_to") or []:
        groups.setdefault(t["type"], []).append(names.get(t.get("ref"), t.get("ref")))
    parts = []
    for typ, refs in groups.items():
        if typ == "process":
            parts.append(TARGET_LABEL[typ])
        else:
            plural = "entities" if typ == "entity" and len(refs) > 1 else TARGET_LABEL[typ] + ("s" if len(refs) > 1 else "")
            parts.append(f"{', '.join(refs)} ({plural})")
    return " · ".join(parts) if parts else "nothing yet"


def source(s):
    """One source as a line of Markdown."""
    g = lambda f: s.get(f, "")
    quote = f": \"{g('quote')}\"" if g("quote") else ""
    if s["type"] == "unknown":
        return f"Unknown: {g('note')}"
    if s["type"] in ("requirement", "decision"):
        where = f", {g('location')}" if g("location") else ""
        return f"{g('project')} {g(s['type'])}, `{g('document')}`{where}{quote}"
    return f"`{g('document')}`, {g('location')}{quote}"


def rule_block(rule, names, level="##"):
    kind = rule["kind"].replace("-", " ")
    out = [f"{level} {rule['rule_id']} {rule['title']} *({kind}, {rule['strength']})*", rule["statement"], ""]
    if rule.get("rationale"):
        out += [f"**Why**: {rule['rationale']}  "]
    out.append(f"**Applies to**: {applies_to(rule, names)}  ")
    srcs = rule.get("sources") or []
    if len(srcs) == 1:
        out.append(f"**Source**: {source(srcs[0])}")
    else:
        out += ["**Sources**:"] + [f"- {source(s)}" for s in srcs]
    return out + [""]


def pointer(model):
    """The line that replaces a domain model's Business Rules list (contract Section 3.5)."""
    ids = [r["rule_id"] for r in model.get("rules") or [] if r.get("status") == "active"]
    if not ids:
        return "This model has no rules of its own; see [rules.md](rules.md) for any it has retired."
    numbers = [int(i[3:]) for i in ids]
    contiguous = len(ids) > 2 and numbers == list(range(numbers[0], numbers[0] + len(ids)))
    listed = f"{ids[0]} to {ids[-1]}" if contiguous else ", ".join(ids)
    return f"This model's rules are in [rules.md](rules.md): {listed}."


def render(model, folder=None):
    """rules.md for a rules.json, or rules-proposal.md for a proposal."""
    if "proposals" in model:
        return render_proposal(model)
    names = labels(folder) if folder else {}
    name = (heading(folder) if folder else None) or model.get("model_path", "")
    rules = model.get("rules") or []
    active = [r for r in rules if r.get("status") == "active"]
    retired = [r for r in rules if r.get("status") == "retired"]
    out = [f"# {name} — Rules", "",
           "The business rules and constraints that govern this model and every model below it. "
           "Sources are for tracing only: each statement is meant to be enough on its own.", ""]
    if model.get("generated_at"):
        out += [f"**Generated**: {model['generated_at']}", ""]
    if not active:
        out += ["No active rules.", ""]
    for rule in active:
        out += rule_block(rule, names)
    if retired:
        out += ["## Retired", "", "| Rule | Title | Replaced by |", "|---|---|---|"]
        out += [f"| {r['rule_id']} | {r['title']} | {r.get('replaced_by', '—')} |" for r in retired] + [""]
    out += ["## Changelog", "", "| Version | Date | Change |", "|---|---|---|"]
    out += [f"| {c.get('version', '')} | {c.get('date', '')} | {c.get('change', '')} |" for c in model.get("changelog") or []]
    return "\n".join(out) + "\n"


def render_proposal(proposal):
    out = [f"# Rules Proposal — {proposal.get('project_id', '')}", ""]
    if proposal.get("generated_at"):
        out += [f"**Generated**: {proposal['generated_at']}  "]
    out += [f"**Proposals**: {len(proposal['proposals'])} · **Not rules**: {len(proposal.get('not_rules') or [])}", "",
            "Nothing here is in the orgModel until the owner accepts it and edps-orgmodel-update applies it.", ""]
    by_model = {}
    for item in proposal["proposals"]:
        by_model.setdefault(item["model_path"], []).append(item)
    for path in sorted(by_model):
        out += [f"## Model {path}", ""]
        for item in by_model[path]:
            out += rule_block(item["rule"], {}, "###")[:-1]
            if item.get("reason"):
                out.append(f"**{item['action'].title()}**: {item['reason']}")
            else:
                out.append(f"**{item['action'].title()}**")
            out.append("")
    if proposal.get("not_rules"):
        out += ["## Not Rules", "", "| Statement | Why not | Source |", "|---|---|---|"]
        for n in proposal["not_rules"]:
            src = n.get("source")
            where = source(src) if isinstance(src, dict) and src.get("type") in SOURCE_FIELDS else "—"
            out.append(f"| {n['text']} | {n['reason']} | {where} |")
    return "\n".join(out).rstrip("\n") + "\n"


def used_ids(orgmodel):
    """Every rule ID in every rules.json under orgmodel, retired ones included."""
    ids = set()
    for path in Path(orgmodel).rglob("rules.json"):
        model, error = load(path)
        if not error and isinstance(model, dict):
            ids |= {r.get("rule_id") for r in model.get("rules") or [] if isinstance(r, dict) and text(r.get("rule_id"))}
    return ids


def next_id(ids):
    numbers = [int(i[3:]) for i in ids if RULE_ID.match(i)]
    return f"BR-{max(numbers, default=0) + 1:03d}"


def load(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8")), None
    except (OSError, ValueError) as exc:
        return None, f"RL-1 {path}: cannot be read as JSON ({exc})"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", nargs="+", metavar="FILE")
    mode.add_argument("--render", metavar="FILE")
    mode.add_argument("--next-id", metavar="ORGMODEL")
    ap.add_argument("--out")
    ap.add_argument("--proposal", help="with --next-id: also count the IDs this proposal uses")
    args = ap.parse_args(argv)
    if args.check:
        code = 0
        for path in args.check:
            model, error = load(path)
            problems = [error] if error else [f"{path}: {p}" for p in check(model)]
            print("\n".join(problems) if problems else f"{path}: valid")
            code = 1 if problems else code
        return code
    if args.next_id:
        ids = used_ids(args.next_id)
        if args.proposal:
            proposal, error = load(args.proposal)
            if error:
                print(error, file=sys.stderr)
                return 1
            ids |= {p["rule"]["rule_id"] for p in proposal.get("proposals") or []
                    if isinstance(p.get("rule"), dict) and text(p["rule"].get("rule_id"))}
        print(next_id(ids))
        return 0
    model, error = load(args.render)
    problems = [error] if error else [f"{args.render}: {p}" for p in check(model)]
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    default = "rules-proposal.md" if "proposals" in model else "rules.md"
    out = Path(args.out) if args.out else Path(args.render).with_name(default)
    out.write_text(render(model, Path(args.render).parent), encoding="utf-8")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
