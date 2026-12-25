#!/usr/bin/env python3
"""Check a navigator figure set against the contract in references/figure-set.md.

Loads the set with assets/figure-core.js under Node.js, draws every figure, icon and badge, and checks that each
drawing is well-formed SVG, takes its colours from the page's tokens and stays inside its box. With --orgmodel
it also lists how each entity in the org model's collaboration diagrams gets its icon: listed in the set's
entityIcons, by one of its iconRules, or the default icon.

Exit status: 0 when the set can be used, 1 when it breaks the contract (or, with --strict, when an entity in
the model is not listed), 2 when Node.js is missing.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
CORE = ASSETS / "figure-core.js"
DEFAULT_SET = ASSETS / "default-figure-set.js"

FIGURE_BOX = {"left": -48, "right": 48, "top": -130, "bottom": 0}
ICON_BOX = 13  # icons stay within -13..13 in x and y
ENTITY = re.compile(r'^\s*participant\s+(\w+)@\{\s*"type":\s*"entity"(?:,\s*"label":\s*"([^"]+)")?', re.M)

DRAW_JS = r"""
const [core, setFile] = process.argv.slice(1);
const Core = require(core);
const set = require(setFile);
const names = JSON.parse(require("fs").readFileSync(0, "utf8"));
const found = Core.problems(set);
if (found.length) { console.log(JSON.stringify({ problems: found })); process.exit(0); }
const F = Core.load(set);
const out = { name: F.name, figures: {}, entities: {}, icons: {}, badges: {}, choices: {} };
for (const k of F.FIGURE_KINDS) out.figures[k] = F.figure(k, F.defaultIcon);
for (const k of F.ICON_KINDS) {
  out.entities[k] = F.figure("entity", k);
  out.icons[k] = F.icon(k);
  for (const role of F.ROLES) out.badges[k + "/" + role] = F.itemBadge(k, role);
}
for (const n of names) out.choices[n] = F.iconChoice(n);
console.log(JSON.stringify(out));
"""


def model_entities(orgmodel):
    """Entity names in every collaboration.md under the orgModel folder, sorted and without repeats."""
    names = set()
    for path in sorted(Path(orgmodel).rglob("collaboration.md")):
        for alias, label in ENTITY.findall(path.read_text(encoding="utf-8")):
            names.add(label or alias)
    return sorted(names)


def draw(set_file, names=()):
    node = shutil.which("node")
    if not node:
        raise RuntimeError("node is not installed; the figure set runs under Node.js")
    res = subprocess.run([node, "-e", DRAW_JS, str(CORE), str(Path(set_file).resolve())], input=json.dumps(list(names)),
                         capture_output=True, text=True, timeout=60)
    if res.returncode != 0:
        return {"problems": [f"the set does not load: {res.stderr.strip().splitlines()[-1] if res.stderr.strip() else 'node failed'}"]}
    return json.loads(res.stdout)


def parse(markup):
    return ET.fromstring(f'<svg xmlns="http://www.w3.org/2000/svg">{markup}</svg>')


def extents(root):
    """(left, right, top, bottom) of the top-level rects and circles; paths, text and groups are not measured."""
    xs, ys = [], []
    for el in root:
        tag = el.tag.split("}")[1]
        if tag == "rect" and "transform" not in el.attrib:
            x, y = float(el.get("x", 0)), float(el.get("y", 0))
            xs += [x, x + float(el.get("width", 0))]
            ys += [y, y + float(el.get("height", 0))]
        elif tag == "circle":
            cx, cy, r = float(el.get("cx", 0)), float(el.get("cy", 0)), float(el.get("r", 0))
            xs += [cx - r, cx + r]
            ys += [cy - r, cy + r]
    return (min(xs), max(xs), min(ys), max(ys)) if xs else None


def check(doc):
    """Contract problems in a drawn set, as sentences."""
    if "problems" in doc:
        return doc["problems"]
    out = []
    drawings = [(f"figure {k}", v) for k, v in doc["figures"].items()] + \
               [(f"entity with icon {k}", v) for k, v in doc["entities"].items()] + \
               [(f"icon {k}", v) for k, v in doc["icons"].items()] + \
               [(f"badge {k}", v) for k, v in doc["badges"].items()]
    parsed = {}
    for name, svg in drawings:
        try:
            parsed[name] = parse(svg)
        except ET.ParseError as exc:
            out.append(f"{name}: not well-formed SVG ({exc})")
            continue
        if not len(parsed[name]):
            out.append(f"{name}: draws nothing")
        bare = re.sub(r"var\(--[\w-]+, #[0-9A-Fa-f]{3,8}\)", "", svg)
        if re.search(r"#[0-9A-Fa-f]{3,8}\b", bare):
            out.append(f"{name}: uses a colour that is not a page token (write h.C.<token>)")
    for kind in doc["figures"]:
        root = parsed.get(f"figure {kind}")
        ext = extents(root) if root is not None else None
        if ext:
            left, right, top, bottom = ext
            b = FIGURE_BOX
            if left < b["left"] or right > b["right"] or top < b["top"] or bottom > b["bottom"] + 0.001:
                out.append(f"figure {kind}: outside its box (x {left:g}..{right:g}, y {top:g}..{bottom:g}; "
                           f"allowed x {b['left']}..{b['right']}, y {b['top']}..{b['bottom']})")
    for kind in doc["icons"]:
        root = parsed.get(f"icon {kind}")
        ext = extents(root) if root is not None else None
        if ext and max(abs(v) for v in ext) > ICON_BOX:
            out.append(f"icon {kind}: outside its 24-unit square")
    seen = {}
    for kind, svg in doc["icons"].items():
        if svg in seen:
            out.append(f"icon {kind}: draws the same as icon {seen[svg]}")
        seen.setdefault(svg, kind)
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("set", nargs="?", default=str(DEFAULT_SET), help="figure set file (default: the skill's neutral set)")
    parser.add_argument("--orgmodel", metavar="DIR", help="also report how each entity in this orgModel gets its icon")
    parser.add_argument("--strict", action="store_true", help="fail when an entity in the model is not listed in entityIcons")
    args = parser.parse_args(argv)
    names = model_entities(args.orgmodel) if args.orgmodel else []
    try:
        doc = draw(args.set, names)
    except RuntimeError as exc:
        print(f"ERROR {exc}", file=sys.stderr)
        return 2
    found = check(doc)
    for p in found:
        print(f"ERROR {p}")
    if found:
        print(f"FAILED {args.set}: {len(found)} problem(s)")
        return 1
    print(f"OK figure set '{doc['name']}': {len(doc['figures'])} figures, {len(doc['icons'])} icons")
    if not args.orgmodel:
        return 0
    by = {"listed": [], "rule": [], "default": []}
    for name, choice in doc["choices"].items():
        by[choice["by"]].append(f"{name} ({choice['kind']})")
    print(f"Entities in the model: {len(names)}; listed {len(by['listed'])}, by rule {len(by['rule'])}, default {len(by['default'])}")
    for how in ("rule", "default"):
        for item in by[how]:
            print(f"WARNING not listed in entityIcons, icon by {how}: {item}")
    return 1 if args.strict and (by["rule"] or by["default"]) else 0


if __name__ == "__main__":
    sys.exit(main())
