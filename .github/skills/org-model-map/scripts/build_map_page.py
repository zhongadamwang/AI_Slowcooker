"""Write the Org Model Map page: one self-contained HTML file with the map data embedded (DD-008).

Usage:
  python3 build_map_page.py --out FILE [--data FILE | --orgmodel DIR [--repo-root DIR] [--root-name NAME]]

  --out       HTML file to write
  --data      embed this map data file instead of building it from the orgModel
  --orgmodel  orgModel folder to build the data from (default: OrgDocument/orgModel)

The data is checked with map_format.validate before it is embedded; the exit code is 1 if it is invalid.
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
sys.path.insert(0, str(HERE))
from build_map_data import build  # noqa: E402
from map_format import validate  # noqa: E402


def render_page(doc):
    """Return the page HTML with `doc` embedded."""
    template = (ASSETS / "org-model-map.html").read_text(encoding="utf-8")
    # "</" would end the <script> element early; "<\/" is the same JSON string
    data = json.dumps(doc, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    parts = {"__MAP_DATA__": data,
             "/*__MAP_SCENE__*/": (ASSETS / "map-scene.js").read_text(encoding="utf-8"),
             "/*__MAP_PAGE__*/": (ASSETS / "map-page.js").read_text(encoding="utf-8")}
    for marker, text in parts.items():
        if template.count(marker) != 1:
            raise ValueError(f"template must contain {marker} exactly once")
        template = template.replace(marker, text)
    return template


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--out", required=True)
    ap.add_argument("--data")
    ap.add_argument("--orgmodel", default="OrgDocument/orgModel")
    ap.add_argument("--repo-root")
    ap.add_argument("--root-name", default="Organisation")
    args = ap.parse_args(argv)
    if args.data:
        doc = json.loads(Path(args.data).read_text(encoding="utf-8"))
    else:
        doc, warnings = build(args.orgmodel, args.repo_root, root_name=args.root_name)
        for w in warnings:
            print(f"WARNING {w}", file=sys.stderr)
    problems = validate(doc)
    for p in problems:
        print(f"INVALID {p}", file=sys.stderr)
    if problems:
        return 1
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render_page(doc), encoding="utf-8")
    print(f"WROTE {out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
