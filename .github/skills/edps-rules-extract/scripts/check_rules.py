#!/usr/bin/env python3
"""Check the orgModel's rules and the citations of them (contract Section 3.5, checks RL-1 to RL-10).

Reads every rules.json under the orgModel, so rule IDs are checked across the whole tree, and reports findings for
the whole tree or only for the model folders given. A finding is an error, a warning, or, for a reference carrying
an [UNRESOLVED marker, a clarification.

  RL-1, RL-4, RL-5  the shape of each rules.json (rules_model.py's checks)
  RL-2  a rule ID used twice in the orgModel
  RL-3  a target that does not resolve in the rule's model
  RL-6  a rule that applies to nothing yet (warning)
  RL-7  the same statement in two models (warning)
  RL-8  a use-case script or API error citing a missing, retired or out-of-scope rule
  RL-9  a domain model whose Business Rules section lists rules instead of the pointer, or names other IDs (warning)
  RL-10 a link into a project's artifacts/ outside a trace place (warning)

Usage:
  python3 check_rules.py ORGMODEL [--folder REL ...] [--json]

Exit code 1 when there is an error.
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILLS = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(SKILLS / "edps-model-validatealignment" / "scripts"))
sys.path.insert(0, str(SKILLS / "edps-entity-lifecycle" / "scripts"))
import rules_model as rm  # noqa: E402
from alignment_loader import parse_collaboration_doc, parse_domain_model, process_context  # noqa: E402
import lifecycle_format  # noqa: E402

UNRESOLVED = "[UNRESOLVED"
MODEL_FOLDER = re.compile(r"^\d{2}$")
CITATION = re.compile(r"\*\(Rule:\s*([^)]*)\)\*")
TRANSITION_REF = re.compile(r"^\s*(?P<cls>[^:]+?)\s*:\s*(?P<src>\S+)\s*-->\s*(?P<dst>\S+)\s*$")
SECTION = re.compile(r"^## Business Rules[ \t]*\n((?:(?!## |---).*\n?)*)", re.M)
LISTED = re.compile(r"^\s*(?:\d+\.|[-*])\s+\S", re.M)
POINTED = re.compile(r"\[rules\.md\]\(rules\.md\)")
RULE_IDS = re.compile(r"\bBR-\d{3}\b")
RANGE = re.compile(r"\b(BR-\d{3}) to (BR-\d{3})\b")
PROJECT_LINK = re.compile(r"\]\(([^)]*projects/[^)]*artifacts[^)]*)\)")
TRACE_LINES = ("**Source Requirements**", "**Source Analysis**", "**See also**")
TRACE_SECTIONS = ("Requirements Source",)


def finding(code, level, path, message):
    return {"code": code, "level": level, "path": str(path), "message": message}


def orgmodel_root(folder):
    """The folder above the outermost numbered model folder holding `folder` (the orgModel, a fixture or an example)."""
    folder = Path(folder).resolve()
    chain = [p for p in [folder, *folder.parents] if MODEL_FOLDER.match(p.name)]
    return chain[-1].parent if chain else folder


def model_folders(root):
    """Every model folder under root: numbered folders, at any depth below numbered folders."""
    found, todo = [], [p for p in sorted(Path(root).iterdir()) if p.is_dir() and MODEL_FOLDER.match(p.name)]
    while todo:
        folder = todo.pop(0)
        found.append(folder)
        todo[0:0] = [p for p in sorted(folder.iterdir()) if p.is_dir() and MODEL_FOLDER.match(p.name)]
    return found


def load_rules(root):
    """({rule_id: (model path, rule)}, {model path: rules.json model}, findings) for every rules.json under root.
    A rule ID used twice keeps its first home and is reported (RL-2)."""
    root = Path(root)
    index, models, out = {}, {}, []
    for folder in model_folders(root):
        path = folder / "rules.json"
        if not path.is_file():
            continue
        rel = folder.relative_to(root).as_posix()
        model, error = rm.load(path)
        if error:
            out.append(finding("RL-1", "error", path, error.split(": ", 1)[-1]))
            continue
        for problem in rm.check(model):
            code, text = problem.split(" ", 1)
            out.append(finding(code, "error", path, text))
        if not isinstance(model, dict) or not isinstance(model.get("rules"), list):
            continue
        if model.get("model_path") != rel:
            out.append(finding("RL-1", "error", path, f"model_path is {model.get('model_path')!r}; this file is in {rel}"))
        models[rel] = model
        for rule in model["rules"]:
            rid = rule.get("rule_id") if isinstance(rule, dict) else None
            if not rm.text(rid):
                continue
            if rid in index:
                if index[rid][0] != rel:  # a repeat within one file is rules_model.py's RL-2
                    out.append(finding("RL-2", "error", path, f"{rid} is also used in {index[rid][0]}"))
                continue
            index[rid] = (rel, rule)
    return index, models, out


def cite(rid, citing, index):
    """None when the rule may be cited from model `citing`, otherwise why not (RL-8, LC-9)."""
    rid = rid.strip()
    if rid not in index:
        return f"{rid} is not a rule of the orgModel"
    home, rule = index[rid]
    if rule.get("status") == "retired":
        replaced = f"; it was replaced by {rule['replaced_by']}" if rule.get("replaced_by") else ""
        return f"{rid} is retired{replaced}"
    if not (citing == home or citing.startswith(home + "/")):
        return f"{rid} lives in {home}, which is neither this model ({citing}) nor one of its ancestors"
    return None


class Targets:
    """What a rule's targets may name in one model folder."""

    def __init__(self, root, folder, homes):
        self.root, self.folder, self.homes = Path(root), Path(folder), homes
        collab = self.folder / "collaboration.md"
        self.participants = {p["id"] for p in parse_collaboration_doc(collab).participants} if collab.is_file() else set()
        dm = self.folder / "domain-model.md"
        self.domain = parse_domain_model(dm, "") if dm.is_file() else None
        if self.domain is not None:
            self.domain.master_data, self.domain.models = process_context(self.folder)
        self.use_cases = self._ids("use-case-model.json", "use_cases", "use_case_id")
        self.operations = self._ids("api-model.json", "operations", "operation_id")

    def _ids(self, name, key, field):
        path = self.folder / name
        if not path.is_file():
            return set()
        try:
            return {item.get(field) for item in json.loads(path.read_text(encoding="utf-8")).get(key) or []
                    if isinstance(item, dict)}
        except (ValueError, AttributeError):
            return set()

    def entity(self, ref):
        return self.domain is not None and self.domain.resolves(ref)

    def transition(self, ref):
        m = TRANSITION_REF.match(ref)
        if not m or not self.entity(m.group("cls")):
            return False
        cls = m.group("cls").split(":")[-1].strip()
        home = self.homes.get(cls)
        if home is None:
            return False
        lives = lifecycle_format.read(Path(home).read_text(encoding="utf-8"))["lifecycles"]
        return any(life["class"] == cls and any(t["from"] == m.group("src") and t["to"] == m.group("dst")
                                                for t in life["transitions"]) for life in lives)

    def resolves(self, target):
        kind, ref = target.get("type"), str(target.get("ref", ""))
        return {"process": lambda: True, "participant": lambda: ref in self.participants,
                "entity": lambda: self.entity(ref), "transition": lambda: self.transition(ref),
                "use-case": lambda: ref in self.use_cases, "operation": lambda: ref in self.operations}[kind]()


def class_homes(root):
    """{class: domain-model.md path} for every class defined under root (its lifecycle lives there)."""
    homes = {}
    for path in sorted(Path(root).rglob("domain-model.md")):
        for cls in lifecycle_format.defined_classes(path.read_text(encoding="utf-8")):
            homes.setdefault(cls, str(path))
    return homes


def norm(text):
    return re.sub(r"\s+", " ", text).strip().casefold()


def pointed_ids(body):
    ids = set(RULE_IDS.findall(body))
    for a, b in RANGE.findall(body):
        ids |= {f"BR-{n:03d}" for n in range(int(a[3:]), int(b[3:]) + 1)}
    return ids


def check_folder(root, folder, index, models, homes):
    """Findings for one model folder: its rules' targets (RL-3, RL-6), its citations (RL-8), its domain model's
    section (RL-9) and its links into projects (RL-10)."""
    out = []
    rel = folder.relative_to(root).as_posix()
    model = models.get(rel)
    path = folder / "rules.json"
    if model is not None:
        targets = Targets(root, folder, homes)
        for rule in model["rules"]:
            if not isinstance(rule, dict) or not isinstance(rule.get("applies_to"), list):
                continue
            rid = rule.get("rule_id", "?")
            if rule.get("status") == "active" and not rule["applies_to"]:
                out.append(finding("RL-6", "warning", path, f"{rid} applies to nothing yet"))
            for t in rule["applies_to"]:
                if not isinstance(t, dict) or t.get("type") not in rm.TARGETS:
                    continue
                ref = str(t.get("ref", ""))
                if UNRESOLVED in ref:
                    out.append(finding("RL-3", "clarification", path, f"{rid} has an unresolved {t['type']} target: {ref}"))
                elif not targets.resolves(t):
                    out.append(finding("RL-3", "error", path, f"{rid}'s {t['type']} target {ref!r} is not in model {rel}"))
    scripts = folder / "use-case-scripts"
    for script in sorted(scripts.glob("*.md")) if scripts.is_dir() else []:
        for n, line in enumerate(script.read_text(encoding="utf-8").splitlines(), 1):
            for group in CITATION.findall(line):
                for rid in [r for r in group.split(",") if r.strip()]:
                    out += cited(rid, rel, index, f"{script}:{n}", "RL-8")
    api = folder / "api-model.json"
    if api.is_file():
        try:
            ops = json.loads(api.read_text(encoding="utf-8")).get("operations") or []
        except (ValueError, AttributeError):
            ops = []
        for op in ops:
            for err in (op.get("errors") or []) if isinstance(op, dict) else []:
                if isinstance(err, dict) and "rule_ref" in err:
                    out += cited(str(err["rule_ref"]), rel, index, f"{api}: {op.get('operation_id')} {err.get('code')}", "RL-8")
    dm = folder / "domain-model.md"
    if dm.is_file():
        m = SECTION.search(dm.read_text(encoding="utf-8"))
        if m and LISTED.search(m.group(1)):
            out.append(finding("RL-9", "warning", dm, "the Business Rules section lists rules; move them to rules.json "
                                                      "and leave the pointer to rules.md"))
        elif m and POINTED.search(m.group(1)):
            active = {r.get("rule_id") for r in (model or {}).get("rules", []) if r.get("status") == "active"}
            stray = sorted(pointed_ids(m.group(1)) - active)
            if stray:
                out.append(finding("RL-9", "warning", dm, f"the pointer names {', '.join(stray)}, which rules.json does not have as active rules"))
    for doc in documents(folder):
        section = ""
        for n, line in enumerate(doc.read_text(encoding="utf-8").splitlines(), 1):
            if line.startswith("#"):
                section = line.lstrip("#").strip()
            if section in TRACE_SECTIONS or line.startswith(TRACE_LINES):
                continue
            for target in PROJECT_LINK.findall(line):
                out.append(finding("RL-10", "warning", f"{doc}:{n}", f"a link into a project's artifacts outside a trace place: {target}"))
    return out


def cited(rid, citing, index, where, code):
    if UNRESOLVED in rid:
        return [finding(code, "clarification", where, f"an unresolved rule citation: {rid.strip()}")]
    why = cite(rid, citing, index)
    return [finding(code, "error", where, why)] if why else []


def documents(folder):
    """The Markdown documents of one model folder, with its non-model sub-folders (scripts, test cases)."""
    docs = sorted(Path(folder).glob("*.md"))
    for sub in sorted(p for p in Path(folder).iterdir() if p.is_dir() and not MODEL_FOLDER.match(p.name)):
        docs += sorted(sub.rglob("*.md"))
    return docs


def check(root, folders=None):
    """Findings for the whole orgModel under root, or only for the given model folders (and the rules.json they hold)."""
    root = Path(root).resolve()
    index, models, loaded = load_rules(root)
    homes = class_homes(root)
    chosen = [Path(f).resolve() for f in folders] if folders else model_folders(root)
    keep = {str(f / "rules.json") for f in chosen}
    out = [f for f in loaded if folders is None or f["path"] in keep]
    for folder in chosen:
        out += check_folder(root, folder, index, models, homes)
    seen = {}
    for rid, (rel, rule) in sorted(index.items()):
        if rule.get("status") != "active" or not rm.text(rule.get("statement")):
            continue
        key = norm(rule["statement"])
        if key in seen and seen[key][0] != rel:
            other = seen[key]
            if folders is None or any(str(root / r / "rules.json") in keep for r in (rel, other[0])):
                out.append(finding("RL-7", "warning", root / rel / "rules.json",
                                   f"{rid} states the same as {other[1]} in {other[0]}; keep one and cite it"))
        seen.setdefault(key, (rel, rid))
    return out


def relative(path, base):
    """path relative to base when it lies below it, otherwise unchanged; a line suffix (":18") is kept."""
    try:
        return Path(path).resolve().relative_to(Path(base).resolve()).as_posix()
    except ValueError:
        name, sep, line = str(path).rpartition(":")
        if sep and line.isdigit():
            rel = relative(name, base)
            return f"{rel}:{line}" if rel != name else str(path)
        return str(path)


def report(findings):
    if not findings:
        return "Rules: no findings."
    lines = [f"{f['code']} {f['level'].upper()} {relative(f['path'], Path.cwd())}: {f['message']}" for f in findings]
    errors = sum(f["level"] == "error" for f in findings)
    return "\n".join(lines + [f"{errors} error(s), {len(findings) - errors} other finding(s)."])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("orgmodel")
    ap.add_argument("--folder", action="append", help="a model folder relative to ORGMODEL; repeat for several")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    root = Path(args.orgmodel)
    folders = [root / f for f in args.folder] if args.folder else None
    findings = check(root, folders)
    print(json.dumps(findings, indent=2) if args.json else report(findings))
    return 1 if any(f["level"] == "error" for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
