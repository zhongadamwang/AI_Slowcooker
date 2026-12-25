#!/usr/bin/env python3
"""Write the figure sheet: one self-contained HTML page showing a figure set for the owner to review.

The sheet shows every figure at full size and at 80 %, every item icon as input, deliverable and carried item,
the shared marks, and, with --orgmodel, each entity of the model with its icon and how it was chosen. A set
that breaks the contract (check_figures.py) is refused.
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

import check_figures

TEMPLATE = check_figures.ASSETS / "figure-sheet.html"


def script_text(path):
    # "</" would end the <script> element early
    return Path(path).read_text(encoding="utf-8").replace("</", "<\\/")


def build(set_file, entities):
    doc = check_figures.draw(set_file, entities)
    found = check_figures.check(doc)
    if found:
        raise ValueError("; ".join(found))
    html = TEMPLATE.read_text(encoding="utf-8")
    tokens = doc_tokens(set_file)
    for marker, text in (("/*__TOKENS__*/", tokens), ("/*__CORE__*/", script_text(check_figures.CORE)),
                         ("/*__SET__*/", script_text(set_file)),
                         ("/*__ENTITIES__*/", json.dumps(entities, ensure_ascii=False).replace("</", "<\\/"))):
        html = html.replace(marker, text, 1)
    return html


def doc_tokens(set_file):
    """The token CSS for the set, from figure-core.js's tokenCss."""
    js = "const C = require(process.argv[1]); console.log(C.load(require(process.argv[2])).tokenCss());"
    res = subprocess.run([shutil.which("node"), "-e", js, str(check_figures.CORE), str(Path(set_file).resolve())],
                         capture_output=True, text=True, timeout=60, check=True)
    return res.stdout


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("--figures", default=str(check_figures.DEFAULT_SET), help="figure set file (default: the skill's neutral set)")
    parser.add_argument("--orgmodel", metavar="DIR", help="list this orgModel's entities with their icons")
    parser.add_argument("--out", required=True, help="HTML file to write")
    args = parser.parse_args(argv)
    entities = check_figures.model_entities(args.orgmodel) if args.orgmodel else []
    try:
        html = build(args.figures, entities)
    except (ValueError, RuntimeError) as exc:
        print(f"ERROR the figure set cannot be used: {exc}", file=sys.stderr)
        return 1
    Path(args.out).write_text(html, encoding="utf-8")
    print(f"Wrote {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
