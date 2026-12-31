#!/usr/bin/env python3
"""Read the Lifecycles section of a domain-model.md and check each lifecycle's structure.

A lifecycle is a Mermaid stateDiagram-v2 block under `### <Class>` in a `## Lifecycles` section of the domain-model.md
where the class is defined (references/lifecycle-format.md). This module reads the section and reports:

  LC-1 error    a block that cannot be read, or syntax outside the supported subset
  LC-2 error    a lifecycle or "Without a lifecycle" row for a class not defined in the file, or a class given twice
  LC-3 error    a lifecycle without exactly one initial transition ([*] --> State)
  LC-4 error    a state that cannot be reached from the initial state
  LC-7 warning  a transition without a label, other than into the final state
  LC-9 error    a "Transition rules" entry that is not 'From --> To: BR-###' or names a transition the lifecycle lacks

The checks against the collaboration diagrams (LC-5, LC-6, LC-8), and whether each cited rule exists (LC-9), are
check_lifecycles.py's.

Usage:
  python3 lifecycle_format.py FILE [FILE ...] [--json]

Exit code 1 when any file has an error.
"""
import argparse
import json
import re
import sys
from pathlib import Path

SECTION = "Lifecycles"
WITHOUT = "Without a lifecycle"
UNCHANGED = "Changes without a state change"
RULES = "Transition rules"
RULE_CITATION = re.compile(r"^(\S+)\s*-->\s*(\S+)\s*:\s*(.+)$")
SEPARATOR = " / "
START = "[*]"

LEVELS = {"LC-1": "error", "LC-2": "error", "LC-3": "error", "LC-4": "error", "LC-5": "warning", "LC-6": "warning",
          "LC-7": "warning", "LC-8": "warning", "LC-9": "error"}

STATE_ID = r"(?:\[\*\]|[A-Za-z_][\w]*)"
TRANSITION = re.compile(rf"^({STATE_ID})\s*-->\s*({STATE_ID})\s*(?::\s*(.*))?$")
STATE_AS = re.compile(r'^state\s+"([^"]*)"\s+as\s+([A-Za-z_]\w*)$')
STATE_DESCRIPTION = re.compile(r"^([A-Za-z_]\w*)\s*:\s*(.+)$")
BARE_STATE = re.compile(r"^[A-Za-z_]\w*$")
NOTE_LINE = re.compile(r"^note\s+(?:left|right)\s+of\s+[A-Za-z_]\w*\s*:")
NOTE_BLOCK = re.compile(r"^note\s+(?:left|right)\s+of\s+[A-Za-z_]\w*\s*$")
DIRECTION = re.compile(r"^direction\s+(?:TB|TD|BT|LR|RL)$")
TABLE_ROW = re.compile(r"^\|(.+)\|\s*$")


def finding(code, line, message, cls=None, path=None):
    return {"code": code, "level": LEVELS[code], "file": str(path) if path else None, "line": line, "class": cls,
            "message": message}


def split_label(label):
    """("messages", [texts]) for message text, ("reason", text) for a parenthesised cause, ("none", None) for no label."""
    label = (label or "").strip()
    if not label:
        return "none", None
    if label.startswith("(") and label.endswith(")"):
        return "reason", label[1:-1].strip()
    return "messages", [part.strip() for part in label.split(SEPARATOR.strip()) if part.strip()]


def normalise(text):
    """Message text compared ignoring case and repeated spaces."""
    return " ".join(text.split()).lower()


def section_bounds(lines):
    """(start, end) line indexes of the ## Lifecycles section's body, or None."""
    start = next((i for i, l in enumerate(lines) if l.strip() == f"## {SECTION}"), None)
    if start is None:
        return None
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return start + 1, end


def table_rows(lines):
    """Rows of the first Markdown table in `lines` as lists of cells, with their line indexes; header and rule skipped."""
    rows, seen_rule = [], False
    for i, line in lines:
        m = TABLE_ROW.match(line.strip())
        if not m:
            if rows or seen_rule:
                break
            continue
        cells = [c.strip() for c in m.group(1).split("|")]
        if all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
            seen_rule = True
            continue
        if seen_rule:
            rows.append((i, cells))
    return rows


def defined_classes(text):
    """Classes defined in this domain-model.md: rows of the Entities table whose Defined cell is "here" (every row when
    the table has no Defined column); without an Entities table, the classes the class diagram gives a body."""
    lines = text.splitlines()
    start = next((i for i, l in enumerate(lines) if l.strip() == "## Entities"), None)
    if start is not None:
        end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
        block = [(i, lines[i]) for i in range(start + 1, end)]
        first = next((TABLE_ROW.match(l.strip()) for _, l in block if TABLE_ROW.match(l.strip())), None)
        if first:
            header = [c.strip() for c in first.group(1).split("|")]
            defined_col = next((k for k, h in enumerate(header) if h.lower() == "defined"), None)
            return {cells[0].strip("`*") for _, cells in table_rows(block)
                    if cells and (defined_col is None or (len(cells) > defined_col and cells[defined_col].lower() == "here"))}
    return set(re.findall(r"^\s*class\s+(\w+)(?::::\w+)?\s*\{", text, re.M))


def parse_block(body, first_line, cls, path=None):
    """One stateDiagram-v2 block → (lifecycle dict, findings). `body` is the list of lines between the fences;
    `first_line` the 1-based file line of body[0]."""
    out = []
    life = {"class": cls, "line": first_line - 1, "states": {}, "transitions": [], "unchanged": [], "rules": []}
    lines = [(first_line + k, raw.strip()) for k, raw in enumerate(body)]
    lines = [(n, l) for n, l in lines if l and not l.startswith("%%")]
    if not lines or lines[0][1] != "stateDiagram-v2":
        out.append(finding("LC-1", lines[0][0] if lines else first_line, "the block must start with stateDiagram-v2", cls, path))
        return life, out
    in_note = False
    for n, l in lines[1:]:
        if in_note:
            in_note = l != "end note"
            continue
        if DIRECTION.match(l) or NOTE_LINE.match(l):
            continue
        if NOTE_BLOCK.match(l):
            in_note = True
            continue
        m = TRANSITION.match(l)
        if m:
            src, dst, label = m.group(1), m.group(2), (m.group(3) or "").strip()
            for s in (src, dst):
                if s != START:
                    life["states"].setdefault(s, s)
            life["transitions"].append({"from": src, "to": dst, "label": label, "line": n})
            continue
        m = STATE_AS.match(l)
        if m:
            life["states"][m.group(2)] = m.group(1)
            continue
        if BARE_STATE.match(l):
            life["states"].setdefault(l, l)
            continue
        m = STATE_DESCRIPTION.match(l)
        if m:
            life["states"].setdefault(m.group(1), m.group(1))
            continue
        out.append(finding("LC-1", n, f"unsupported line: {l}", cls, path))
    if in_note:
        out.append(finding("LC-1", lines[-1][0], "a note block is not closed with 'end note'", cls, path))
    return life, out


def rule_citations(life, text, line, path=None):
    """Parse a '**Transition rules**:' line into life["rules"]; LC-9 for a part that is not 'From --> To: BR-###'
    or names a transition the lifecycle does not have. Whether each rule exists is check_lifecycles.py's check."""
    out, cls = [], life["class"]
    for part in (p.strip() for p in text.split(" · ") if p.strip()):
        m = RULE_CITATION.match(part)
        ids = [r.strip() for r in m.group(3).split(",") if r.strip()] if m else []
        if not m or not all(re.fullmatch(r"BR-\d{3}", r) for r in ids):
            out.append(finding("LC-9", line, f"'{part}' is not 'From --> To: BR-###'", cls, path))
            continue
        if not any(t["from"] == m.group(1) and t["to"] == m.group(2) for t in life["transitions"]):
            out.append(finding("LC-9", line, f"{m.group(1)} --> {m.group(2)} is not a transition of {cls}'s lifecycle", cls, path))
            continue
        life["rules"].append({"from": m.group(1), "to": m.group(2), "rules": ids, "line": line})
    return out


def structure_findings(life, path=None):
    """LC-3, LC-4 and LC-7 for one read lifecycle."""
    out, cls = [], life["class"]
    starts = [t for t in life["transitions"] if t["from"] == START]
    if len(starts) != 1:
        out.append(finding("LC-3", life["line"], f"{len(starts)} initial transitions ([*] --> State); a lifecycle needs exactly one", cls, path))
    if starts:
        reach, todo = set(), [t["to"] for t in starts]
        while todo:
            s = todo.pop()
            if s in reach or s == START:
                continue
            reach.add(s)
            todo += [t["to"] for t in life["transitions"] if t["from"] == s]
        for s in life["states"]:
            if s not in reach:
                out.append(finding("LC-4", life["line"], f"state {s} cannot be reached from the initial state", cls, path))
    for t in life["transitions"]:
        if not t["label"] and t["to"] != START and t["from"] != START:
            out.append(finding("LC-7", t["line"], f"transition {t['from']} --> {t['to']} has no label", cls, path))
        elif t["from"] == START and not t["label"]:
            out.append(finding("LC-7", t["line"], f"initial transition to {t['to']} has no label", cls, path))
    return out


def read(text, path=None):
    """The Lifecycles section of a domain-model.md: {"present", "lifecycles", "without", "findings"}.
    Findings are LC-1 to LC-4 and LC-7."""
    lines = text.splitlines()
    result = {"present": False, "lifecycles": [], "without": [], "findings": []}
    bounds = section_bounds(lines)
    if bounds is None:
        return result
    result["present"] = True
    start, end = bounds
    headings = [i for i in range(start, end) if lines[i].startswith("### ")] + [end]
    for a, b in zip(headings, headings[1:]):
        name = lines[a][4:].strip()
        if name == WITHOUT:
            for i, cells in table_rows([(k, lines[k]) for k in range(a + 1, b)]):
                result["without"].append({"class": cells[0].strip("`*"), "reason": cells[1] if len(cells) > 1 else "",
                                          "line": i + 1})
            continue
        cls = name.strip("`")
        fences = [k for k in range(a + 1, b) if lines[k].strip().startswith("```")]
        opens = [k for k in fences if lines[k].strip() == "```mermaid"]
        if len(opens) != 1:
            result["findings"].append(finding("LC-1", a + 1, f"{len(opens)} mermaid blocks under {cls}; a lifecycle has exactly one", cls, path))
            continue
        close = next((k for k in fences if k > opens[0]), None)
        if close is None:
            result["findings"].append(finding("LC-1", opens[0] + 1, "the mermaid block is not closed", cls, path))
            continue
        life, found = parse_block(lines[opens[0] + 1:close], opens[0] + 2, cls, path)
        life["line"] = a + 1
        for k in range(close + 1, b):
            m = re.match(rf"^\*\*{re.escape(UNCHANGED)}\*\*:\s*(.+)$", lines[k].strip())
            if m:
                life["unchanged"] += [p.strip() for p in m.group(1).split(SEPARATOR.strip()) if p.strip()]
            m = re.match(rf"^\*\*{re.escape(RULES)}\*\*:\s*(.+)$", lines[k].strip())
            if m:
                found += rule_citations(life, m.group(1), k + 1, path)
        result["findings"] += found
        if not any(f["code"] == "LC-1" for f in found):
            result["findings"] += structure_findings(life, path)
        result["lifecycles"].append(life)
    defined = defined_classes(text)
    seen = {}
    for item in result["lifecycles"] + result["without"]:
        cls = item["class"]
        if cls not in defined:
            result["findings"].append(finding("LC-2", item["line"], f"{cls} is not defined in this file; its lifecycle belongs in its home's domain-model.md", cls, path))
        if cls in seen:
            result["findings"].append(finding("LC-2", item["line"], f"{cls} is given more than once (also line {seen[cls]})", cls, path))
        seen.setdefault(cls, item["line"])
    result["findings"].sort(key=lambda f: (f["line"] or 0, f["code"]))
    return result


def check_file(path):
    path = Path(path)
    return read(path.read_text(encoding="utf-8"), path)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("files", nargs="+")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    findings = []
    for f in args.files:
        findings += check_file(f)["findings"]
    if args.json:
        print(json.dumps(findings, indent=2))
    else:
        for f in findings:
            print(f"{f['level'].upper()} {f['code']} {f['file']}:{f['line']}: {f['message']}")
        errors = sum(f["level"] == "error" for f in findings)
        print(f"{len(args.files)} file(s): {errors} error(s), {len(findings) - errors} warning(s)")
    return 1 if any(f["level"] == "error" for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
