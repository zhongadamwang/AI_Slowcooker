#!/usr/bin/env python3
"""Draft a lifecycle for an entity from the messages that change it, and optionally add it to its home.

The draft follows the collaboration diagrams in file order:

  - the first message with a creating verb (write, create, draft, generate, produce) is the initial transition into
    Created; without one, the initial transition says "(created elsewhere)";
  - every other changing message leads to a state named after its verb ("Update status" → Updated, "Mark implemented"
    → Implemented), messages with the same verb sharing one state, in the order they first appear;
  - later messages with a creating verb rewrite the entity without changing its state and go on the
    "Changes without a state change" line; the last state leads to the final state.

A draft is a starting point: its first line says it was proposed, and the states and transitions need review before
they are relied on. It passes the structural checks and covers every changing message (LC-5).

Usage:
  python3 propose_lifecycle.py --class NAME [--class NAME ...] [--orgmodel DIR] [--apply]
  python3 propose_lifecycle.py --undecided [--orgmodel DIR] [--apply]

  --undecided  every entity that needs a lifecycle and has no decision yet (check_lifecycles.py --needs)
  --apply      add each draft to the Lifecycles section of its class's home domain-model.md, before its Without a
               lifecycle table (the section is created after the Entities section, and Exposed from Sub-Domains, when
               missing); nothing else in the file changes. A class that already has a
               lifecycle or a "Without a lifecycle" row is left alone. Without --apply the drafts are printed.
"""
import argparse
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_lifecycles import CREATING, check, class_homes, load_verbs, messages_to_entities  # noqa: E402
from lifecycle_format import SECTION, SEPARATOR, UNCHANGED, WITHOUT, normalise, read  # noqa: E402

PROPOSED = "%% Proposed from the model: review the states and transitions"
IRREGULAR = {"log": "Logged", "set": "Set", "put": "Put"}


def state_name(text):
    """The state a changing message leads to: "Mark implemented" → Implemented, "Update status" → Updated."""
    words = text.split()
    verb = words[0].lower()
    if verb == "mark" and len(words) > 1:
        return re.sub(r"\W", "", words[1].title()) or "Marked"
    if verb in IRREGULAR:
        return IRREGULAR[verb]
    return verb.title() + ("d" if verb.endswith("e") else "ed")


def draft(cls, messages, deliverable):
    """(markdown text of the lifecycle under ### cls, its states) from `messages` sent to `cls`, in order."""
    changing = [m for m in messages if m["class"] == cls and m["verb"] in deliverable]
    seen, ordered = set(), []
    for m in changing:
        if normalise(m["text"]) not in seen:
            seen.add(normalise(m["text"]))
            ordered.append(m)
    first = next((m for m in ordered if m["verb"] in CREATING), None)
    lines = [f"[*] --> Created : {first['text'] if first else '(created elsewhere)'}"]
    groups, unchanged = {}, []
    for m in ordered:
        if m is first:
            continue
        if m["verb"] in CREATING:
            unchanged.append(m["text"])
        else:
            groups.setdefault(state_name(m["text"]), []).append(m["text"])
    prev = "Created"
    for state, texts in groups.items():
        if state == prev:
            state = state + "Again"
        lines.append(f"{prev} --> {state} : {SEPARATOR.join(texts)}")
        prev = state
    lines.append(f"{prev} --> [*]")
    body = "```mermaid\nstateDiagram-v2\n    " + PROPOSED + "\n" + "".join(f"    {l}\n" for l in lines) + "```\n"
    text = f"### {cls}\n\n{body}"
    if unchanged:
        text += f"\n**{UNCHANGED}**: {SEPARATOR.join(unchanged)}\n"
    return text + "\n", ["Created", *groups]


def insert(home_text, block):
    """`home_text` with `block` added after the last lifecycle of its Lifecycles section (before the Without a
    lifecycle table), creating the section right after the Entities section and its Exposed from Sub-Domains table (or
    at the end of the file) when missing. Only the inserted lines are new."""
    lines = home_text.split("\n")
    start = next((i for i, l in enumerate(lines) if l.strip() == f"## {SECTION}"), None)
    if start is not None:
        end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
        at = next((i for i in range(start + 1, end) if lines[i].strip() == f"### {WITHOUT}"), end)
        while at > start + 1 and lines[at - 1].strip() == "":
            at -= 1
        rest = lines[at:]
        while rest and rest[0].strip() == "":
            rest = rest[1:]
        return "\n".join(lines[:at] + [""] + block.rstrip("\n").split("\n") + [""] + rest)
    ent = next((i for i, l in enumerate(lines) if l.strip() == "## Entities"), None)
    section = [f"## {SECTION}", ""] + block.rstrip("\n").split("\n") + [""]
    if ent is not None:
        nxt = next((i for i in range(ent + 1, len(lines))
                    if lines[i].startswith("## ") and lines[i].strip() != "## Exposed from Sub-Domains"), None)
        if nxt is not None:
            return "\n".join(lines[:nxt] + section + lines[nxt:])
    body = home_text.rstrip("\n")
    return body + "\n\n" + "\n".join(section).rstrip("\n") + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--orgmodel", default="OrgDocument/orgModel")
    ap.add_argument("--class", dest="classes", action="append", default=[])
    ap.add_argument("--undecided", action="store_true")
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args(argv)
    org = Path(args.orgmodel)
    if not org.is_dir():
        print(f"no orgModel folder at {org}", file=sys.stderr)
        return 1
    classes = list(args.classes)
    if args.undecided:
        classes += [e["class"] for e in check(org)["needs"] if e["decision"] is None and e["class"] not in classes]
    if not classes:
        if args.undecided:
            print("every entity that needs a lifecycle has a decision; nothing to draft")
            return 0
        ap.error("name a class with --class, or use --undecided")
    homes, messages = class_homes(org), messages_to_entities(org)
    deliverable = set(load_verbs(org)[0]["deliverable"])
    code = 0
    for cls in classes:
        home = homes.get(cls)
        if home is None:
            print(f"{cls}: no domain-model.md under {org} defines it", file=sys.stderr)
            code = 1
            continue
        text, _ = draft(cls, messages, deliverable)
        if not args.apply:
            print(f"<!-- {cls}: for the Lifecycles section of {home} -->\n{text}")
            continue
        home_text = Path(home).read_text(encoding="utf-8")
        section = read(home_text)
        if any(x["class"] == cls for x in section["lifecycles"] + section["without"]):
            print(f"{cls}: {home} already has a decision for it; left unchanged")
            continue
        Path(home).write_text(insert(home_text, text), encoding="utf-8")
        print(f"{cls}: draft added to {home}")
    return code


if __name__ == "__main__":
    sys.exit(main())
