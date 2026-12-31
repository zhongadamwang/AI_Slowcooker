#!/usr/bin/env python3
"""Apply an accepted rules proposal to the orgModel: the write edps-orgmodel-update makes for rules.

For each accepted proposal, in its model folder: add the rule to rules.json (creating the file), replace it
(revise) or mark it retired (retire); add one changelog entry per changed model; write rules.md from rules.json;
and make the domain model's "## Business Rules" section the pointer to rules.md (contract Section 3.5). Nothing
else in the orgModel is touched. The proposal is checked first, and nothing is written when any accepted
proposal cannot be applied.

Usage:
  python3 apply_rules.py PROPOSAL --orgmodel ORGMODEL (--accept-all | --accept BR-001,BR-004) [--date YYYY-MM-DD]
                         [--change TEXT] [--dry-run]

  --accept-all  apply every proposal; --accept applies only the listed rule IDs
  --change      the changelog text for each changed model (default: "Rules from <project>")
  --dry-run     report what would change, write nothing
"""
import argparse
import copy
import datetime
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rules_model as rm  # noqa: E402

SECTION = re.compile(r"^## Business Rules[ \t]*\n(?:(?!## |---).*\n?)*", re.M)


def next_version(changelog):
    """'1.0' for a new file, otherwise the last version's minor number plus one."""
    if not changelog:
        return "1.0"
    m = re.match(r"^(\d+)\.(\d+)", str(changelog[-1].get("version", "")))
    return f"{m.group(1)}.{int(m.group(2)) + 1}" if m else "1.0"


def apply(proposal, orgmodel, accepted, date, change):
    """({model folder: new rules.json content}, problems). Pure: reads the orgModel, writes nothing."""
    problems = [p for p in rm.check(proposal)]
    if problems:
        return {}, problems
    orgmodel = Path(orgmodel)
    models, done = {}, {}
    for item in proposal["proposals"]:
        rule = item["rule"]
        if accepted is not None and rule["rule_id"] not in accepted:
            continue
        folder = orgmodel / item["model_path"]
        if not folder.is_dir():
            problems.append(f"{rule['rule_id']}: model {item['model_path']} is not a folder of the orgModel")
            continue
        if folder not in models:
            current, error = rm.load(folder / "rules.json") if (folder / "rules.json").is_file() else (None, None)
            if error:
                problems.append(error)
                continue
            models[folder] = current or {"model_path": item["model_path"], "changelog": [], "rules": []}
            done[folder] = []
        model = models[folder]
        ids = [r["rule_id"] for r in model["rules"]]
        if item["action"] == "add":
            if rule["rule_id"] in ids:
                problems.append(f"{rule['rule_id']}: already in {item['model_path']}; propose revise instead")
                continue
            model["rules"].append(copy.deepcopy(rule))
        else:
            if rule["rule_id"] not in ids:
                problems.append(f"{rule['rule_id']}: cannot {item['action']}, not in {item['model_path']}")
                continue
            new = copy.deepcopy(rule)
            if item["action"] == "retire":
                new["status"] = "retired"
            model["rules"][ids.index(rule["rule_id"])] = new
        done[folder].append(f"{item['action']} {rule['rule_id']}")
    if accepted is not None:
        proposed = {p["rule"]["rule_id"] for p in proposal["proposals"]}
        problems += [f"{rid}: accepted but not proposed" for rid in sorted(accepted - proposed)]
    for folder, model in models.items():
        model["generated_at"] = f"{date}T00:00:00Z"
        model["changelog"].append({"version": next_version(model["changelog"]), "date": date,
                                   "change": f"{change}: {', '.join(done[folder])}"})
        problems += [f"{folder / 'rules.json'}: {p}" for p in rm.check(model)]
    return models, problems


def with_pointer(text, model):
    """The domain model's text with its Business Rules section replaced by (or given) the pointer."""
    section = f"## Business Rules\n\n{rm.pointer(model)}\n\n"
    m = SECTION.search(text)
    if m:
        rest = text[m.end():].lstrip("\n")
        return text[:m.start()] + (section + rest if rest else section.rstrip("\n") + "\n")
    return text.rstrip("\n") + "\n\n" + section.rstrip("\n") + "\n"


def write(models):
    """Write rules.json, rules.md and the domain model's pointer for each model; the files written."""
    written = []
    for folder, model in models.items():
        (folder / "rules.json").write_text(json.dumps(model, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        (folder / "rules.md").write_text(rm.render(model, folder), encoding="utf-8")
        written += [folder / "rules.json", folder / "rules.md"]
        dm = folder / "domain-model.md"
        if dm.is_file():
            old = dm.read_text(encoding="utf-8")
            new = with_pointer(old, model)
            if new != old:
                dm.write_text(new, encoding="utf-8")
                written.append(dm)
    return written


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("proposal")
    ap.add_argument("--orgmodel", required=True)
    who = ap.add_mutually_exclusive_group(required=True)
    who.add_argument("--accept-all", action="store_true")
    who.add_argument("--accept", help="comma-separated rule IDs")
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    ap.add_argument("--change")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)
    proposal, error = rm.load(args.proposal)
    if error:
        print(error, file=sys.stderr)
        return 1
    accepted = None if args.accept_all else {s.strip() for s in args.accept.split(",") if s.strip()}
    change = args.change or f"Rules from {proposal.get('project_id', 'the proposal')}"
    models, problems = apply(proposal, args.orgmodel, accepted, args.date, change)
    if problems:
        print("\n".join(problems), file=sys.stderr)
        print("Nothing written.", file=sys.stderr)
        return 1
    for folder, model in models.items():
        print(f"{folder}: {model['changelog'][-1]['change']}")
    if args.dry_run:
        print("Dry run: nothing written.")
        return 0
    for path in write(models):
        print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
