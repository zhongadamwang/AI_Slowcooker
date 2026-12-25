#!/usr/bin/env python3
"""Links from each model folder's main.md to that level's pages in the Model navigation folder.

Every model folder's main.md carries one line, right after the key-value lines under its heading:

  **Browse**: [Map](../../../Model%20navigation/01/05/org-model-map.html) · [Navigator](../../../Model%20navigation/01/05/process-navigator.html)

The path follows from the folder's depth alone, so the line never changes once written. The skills that create model
folders write it; this script reports the folders that lack it and, with --add, adds it once. It is the only part of
edps-model-navigation that writes into the orgModel, and only when asked to: the build never does.

Usage:
  python3 model_links.py [--orgmodel DIR] [--add]

  --add   add the line to every model folder's main.md that lacks it (otherwise only report them; exit 1 if any)
"""
import argparse
import json
import re
import sys
from pathlib import Path

NAV_DIR = "Model navigation"
PAGES = (("Map", "org-model-map.html"), ("Navigator", "process-navigator.html"))
KEY_VALUE = re.compile(r"^\*\*[^*]+\*\*:")


def browse_line(folder):
    """The **Browse** line for the main.md of model folder `folder` ("01/05"), relative to that main.md."""
    up = "../" * (len(folder.split("/")) + 1)  # to the folder that holds the orgModel
    base = f"{up}{NAV_DIR.replace(' ', '%20')}/{folder}"
    return "**Browse**: " + " · ".join(f"[{label}]({base}/{page})" for label, page in PAGES)


def has_link(text, folder):
    return f"{NAV_DIR.replace(' ', '%20')}/{folder}/{PAGES[0][1]}" in text


def with_link(text, folder):
    """main.md text with the Browse line added as its own paragraph after the heading's key-value lines."""
    lines = text.split("\n")
    head = next((i for i, line in enumerate(lines) if line.startswith("# ")), None)
    if head is None:
        return browse_line(folder) + "\n\n" + text
    i = head + 1
    while i < len(lines) and not lines[i].strip():
        i += 1
    end = head + 1
    while i < len(lines) and KEY_VALUE.match(lines[i]):
        i += 1
        end = i
    return "\n".join(lines[:end] + ["", browse_line(folder)] + lines[end:])


def model_folders(orgmodel_dir):
    """Every model folder the orgModel index lists: each process and each of its models."""
    index = json.loads((Path(orgmodel_dir) / "hierarchy-index.json").read_text(encoding="utf-8"))
    out = []
    for proc in index.get("processes", []):
        out.append(proc["folder"])
        out += [m["path"] for m in proc.get("models", [])]
    return out


def missing(orgmodel_dir):
    """Model folders whose main.md lacks the link (or has no main.md)."""
    org = Path(orgmodel_dir)
    return [f for f in model_folders(org)
            if not (org / f / "main.md").is_file() or not has_link((org / f / "main.md").read_text(encoding="utf-8"), f)]


def add_links(orgmodel_dir):
    """Add the line where it is missing; returns the folders changed. A folder without main.md is left alone."""
    org = Path(orgmodel_dir)
    changed = []
    for f in missing(org):
        path = org / f / "main.md"
        if path.is_file():
            path.write_text(with_link(path.read_text(encoding="utf-8"), f), encoding="utf-8")
            changed.append(f)
    return changed


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--orgmodel", default="OrgDocument/orgModel")
    ap.add_argument("--add", action="store_true")
    args = ap.parse_args(argv)
    if args.add:
        changed = add_links(args.orgmodel)
        for f in changed:
            print(f"ADDED {f}/main.md")
        left = missing(args.orgmodel)
        for f in left:
            print(f"NO MAIN.MD {f}", file=sys.stderr)
        print(f"{len(changed)} main.md files linked; {len(left)} model folders without a main.md")
        return 0
    left = missing(args.orgmodel)
    for f in left:
        print(f"MISSING {f}/main.md has no link to its pages")
    print(f"{len(left)} model folders without the link" if left else "every model folder links to its pages")
    return 1 if left else 0


if __name__ == "__main__":
    sys.exit(main())
