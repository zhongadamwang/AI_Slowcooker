#!/usr/bin/env python3
"""Check every entity lifecycle of an orgModel against its collaboration diagrams.

Reads every domain-model.md (their Lifecycles sections, see references/lifecycle-format.md) and every collaboration.md
under the orgModel, and reports, besides lifecycle_format.py's structural findings (LC-1 to LC-4, LC-7):

  LC-5 warning  a message that changes an entity matches no transition or "changes without a state change" entry
  LC-6 warning  a transition names a message no collaboration diagram sends to that class
  LC-8 warning  an entity that needs a lifecycle has neither a lifecycle nor a "Without a lifecycle" row
  LC-9 error    a transition rule cites a rule that does not exist, is retired, or is not in the lifecycle's model or
                an ancestor (edps-rules-extract's rules.json files)

A participant's class is its hierarchy-metadata node's domain_class, else its id. A class's home is the domain-model.md
that defines it, at any level; its lifecycle there covers the messages sent to it from every level. A message changes
an entity when its first word is a deliverable verb of edps-process-navigator (with the organization's
navigator-settings.json override).

Usage:
  python3 check_lifecycles.py [--orgmodel DIR] [--needs] [--json] [--report FILE]

  --needs        list the entities that need a lifecycle, with the reason and the decision recorded for each
  --json         print the findings (or, with --needs, the list) as JSON
  --report FILE  also write the JSON report (error, warning and undecided counts, counts per code, the list,
                 the findings) to FILE; the completion gate reads it

Exit code 1 when there is an error; warnings never fail the check.
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from lifecycle_format import LEVELS, defined_classes, finding, normalise, read, split_label  # noqa: E402

SKILLS = HERE.parents[1]
sys.path.insert(0, str(SKILLS / "edps-hierarchy-management" / "scripts"))
from build_metadata import FENCE, parse_diagram  # noqa: E402

sys.path.insert(0, str(SKILLS / "edps-process-navigator" / "scripts"))
from build_scene_data import MESSAGE, load_verbs  # noqa: E402

METADATA = "hierarchy-metadata.json"
CREATING = ("write", "create", "draft", "generate", "produce")
STATE_PROPERTY = re.compile(r"^\s*[+\-#~]?\s*(status|state)\s*:", re.I | re.M)
CLASS_BODY = re.compile(r"^\s*class\s+(\w+)(?::::\w+)?\s*\{(.*?)\}", re.S | re.M)


def class_overrides(orgmodel):
    """{(collaboration.md path, participant id): domain_class} from every hierarchy-metadata.json."""
    out = {}
    for meta_path in sorted(orgmodel.rglob(METADATA)):
        try:
            nodes = json.loads(meta_path.read_text(encoding="utf-8")).get("nodes", {})
        except ValueError:
            continue
        for key, node in (nodes.items() if isinstance(nodes, dict) else []):
            if node.get("type") == "entity" and node.get("domain_class") and node.get("source_diagram"):
                out[((meta_path.parent / node["source_diagram"]).resolve(), key.split(".")[-1])] = node["domain_class"]
    return out


def messages_to_entities(orgmodel):
    """Every message sent to an entity participant: {"class", "text", "verb", "file", "line"}."""
    overrides, out = class_overrides(orgmodel), []
    for path in sorted(orgmodel.rglob("collaboration.md")):
        text = path.read_text(encoding="utf-8")
        entities = {}
        for block in FENCE.findall(text):
            if block.lstrip().startswith("sequenceDiagram"):
                for p in parse_diagram(block)[0]:
                    if p["type"] == "entity":
                        entities[p["id"]] = overrides.get((path.resolve(), p["id"]), p["id"])
        if not entities:
            continue
        in_fence = False
        for n, line in enumerate(text.splitlines(), 1):
            if line.strip().startswith("```"):
                in_fence = not in_fence
                continue
            m = MESSAGE.match(line) if in_fence else None
            if m and m.group(3) in entities and (m.group(4) or "").strip():
                body = m.group(4).strip()
                out.append({"class": entities[m.group(3)], "text": body, "verb": body.split()[0].lower(),
                            "file": str(path), "line": n})
    return out


def state_classes(text):
    """Classes whose body in the class diagram has a status or state property."""
    return {name for name, body in CLASS_BODY.findall(text) if STATE_PROPERTY.search(body)}


def class_homes(orgmodel):
    """{class: path of the domain-model.md that defines it} for every class defined under the orgModel."""
    homes = {}
    for path in sorted(Path(orgmodel).rglob("domain-model.md")):
        for cls in defined_classes(path.read_text(encoding="utf-8")):
            homes.setdefault(cls, str(path))
    return homes


def check(orgmodel):
    """{"findings", "needs", "lifecycles"} for the orgModel at `orgmodel`."""
    orgmodel = Path(orgmodel)
    deliverable = set(load_verbs(orgmodel)[0]["deliverable"])
    findings, homes, lifecycles, without, with_state = [], class_homes(orgmodel), {}, {}, set()
    for path in sorted(orgmodel.rglob("domain-model.md")):
        text = path.read_text(encoding="utf-8")
        section = read(text, path)
        findings += section["findings"]
        with_state |= state_classes(text) & defined_classes(text)
        for life in section["lifecycles"]:
            lifecycles.setdefault(life["class"], dict(life, file=str(path)))
        for row in section["without"]:
            without.setdefault(row["class"], dict(row, file=str(path)))
    messages = messages_to_entities(orgmodel)
    sent = {}
    for msg in messages:
        sent.setdefault(msg["class"], set()).add(normalise(msg["text"]))
    covered = {}
    for cls, life in lifecycles.items():
        names = set(normalise(u) for u in life["unchanged"])
        for t in life["transitions"]:
            kind, value = split_label(t["label"])
            if kind != "messages":
                continue
            for text in value:
                names.add(normalise(text))
                if normalise(text) not in sent.get(cls, set()):
                    findings.append(finding("LC-6", t["line"], f"{cls}: '{text}' is not a message sent to {cls} in any collaboration diagram",
                                            cls, life["file"]))
        for text in life["unchanged"]:
            if normalise(text) not in sent.get(cls, set()):
                findings.append(finding("LC-6", life["line"], f"{cls}: '{text}' (changes without a state change) is not a message sent to {cls}",
                                        cls, life["file"]))
        covered[cls] = names
    needs = {}
    for cls in sorted(with_state):
        needs.setdefault(cls, []).append("has a status or state property")
    for msg in messages:
        if msg["verb"] in deliverable:
            if msg["class"] in lifecycles and normalise(msg["text"]) not in covered[msg["class"]]:
                findings.append(finding("LC-5", msg["line"], f"'{msg['text']}' changes {msg['class']} but matches no transition of its lifecycle",
                                        msg["class"], msg["file"]))
            if msg["verb"] not in CREATING:
                reason = f"changed by '{msg['text']}'"
                if reason not in needs.setdefault(msg["class"], []):
                    needs[msg["class"]].append(reason)
    listed = []
    for cls in sorted(needs):
        decision = "lifecycle" if cls in lifecycles else ("without" if cls in without else None)
        entry = {"class": cls, "home": homes.get(cls), "reasons": needs[cls], "decision": decision,
                 "reason_without": without[cls]["reason"] if cls in without else None}
        listed.append(entry)
        if decision is None:
            where = f"its home {homes[cls]}" if cls in homes else "the domain model that defines it (none found)"
            findings.append(finding("LC-8", None, f"{cls} needs a lifecycle ({'; '.join(needs[cls])}): add one, or a 'Without a lifecycle' row, in {where}",
                                    cls, homes.get(cls)))
    findings += rule_findings(orgmodel, lifecycles)
    findings.sort(key=lambda f: (f["file"] or "", f["line"] or 0, f["code"]))
    return {"findings": findings, "needs": listed, "lifecycles": sorted(lifecycles)}


def rule_findings(orgmodel, lifecycles):
    """LC-9 for each cited rule that may not be cited from the lifecycle's model (contract Section 3.5)."""
    cited = [(cls, life, c) for cls, life in lifecycles.items() for c in life.get("rules", [])]
    if not cited:
        return []
    sys.path.insert(0, str(SKILLS / "edps-rules-extract" / "scripts"))
    from check_rules import cite, load_rules
    index = load_rules(orgmodel)[0]
    out = []
    for cls, life, c in cited:
        model = Path(life["file"]).parent.relative_to(orgmodel).as_posix()
        for rid in c["rules"]:
            why = cite(rid, model, index)
            if why:
                out.append(finding("LC-9", c["line"], f"{cls}: {c['from']} --> {c['to']} cites {why}", cls, life["file"]))
    return out


def report(result):
    errors = sum(f["level"] == "error" for f in result["findings"])
    return {"format": "lifecycle-check", "format_version": "1.0", "errors": errors,
            "warnings": len(result["findings"]) - errors,
            "undecided": sum(e["decision"] is None for e in result["needs"]),
            "counts": {code: sum(f["code"] == code for f in result["findings"]) for code in LEVELS},
            "lifecycles": result["lifecycles"], "needs": result["needs"], "findings": result["findings"]}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--orgmodel", default="OrgDocument/orgModel")
    ap.add_argument("--needs", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--report")
    args = ap.parse_args(argv)
    if not Path(args.orgmodel).is_dir():
        print(f"no orgModel folder at {args.orgmodel}", file=sys.stderr)
        return 1
    result = check(args.orgmodel)
    rep = report(result)
    if args.report:
        Path(args.report).parent.mkdir(parents=True, exist_ok=True)
        Path(args.report).write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8")
    if args.json:
        print(json.dumps(result["needs"] if args.needs else result["findings"], indent=2))
    elif args.needs:
        for e in result["needs"]:
            decision = {"lifecycle": "has a lifecycle", "without": f"without a lifecycle: {e['reason_without']}"}.get(e["decision"], "no decision")
            print(f"{e['class']} ({e['home'] or 'no home found'}): {'; '.join(e['reasons'])} — {decision}")
        print(f"{len(result['needs'])} entities need a lifecycle; {sum(e['decision'] is None for e in result['needs'])} without a decision")
    else:
        for f in result["findings"]:
            where = f"{f['file']}:{f['line']}" if f["line"] else (f["file"] or "-")
            print(f"{f['level'].upper()} {f['code']} {where}: {f['message']}")
        print(f"{len(result['lifecycles'])} lifecycles: {rep['errors']} error(s), {rep['warnings']} warning(s)")
    return 1 if rep["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
