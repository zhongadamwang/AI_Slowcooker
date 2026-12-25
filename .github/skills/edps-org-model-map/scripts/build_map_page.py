"""Write the Org Model Map page: one self-contained HTML file with the map data embedded (DD-008).

Usage:
  python3 build_map_page.py --out FILE [--data FILE | --orgmodel DIR [--refresh] [--repo-root DIR] [--root-name NAME]]
                            [--navigator HREF | --no-navigator]

  --out       HTML file to write
  --data      embed this map data file instead of building it from the orgModel
  --orgmodel  orgModel folder to build the data from (default: OrgDocument/orgModel)
  --refresh   first refresh every process's hierarchy-metadata.json and the orgModel index
              (edps-hierarchy-management build_metadata.py --index), so one command brings the page
              up to date after an orgModel edit (PRJ-08 T14)
  --navigator the Process Navigator page relative to the map; a focused model then links to its scene there
              (default: process-navigator.html when it exists beside --out; --no-navigator leaves the link out)

The map opens on a model named in its address, #model=<folder>, the model's folder relative to the orgModel
("01/03"); the Process Navigator links to it that way.

The data is checked with map_format.validate before it is embedded; the exit code is 1 if it is invalid
or if the refresh fails.
"""
import argparse
import contextlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
HIERARCHY_SCRIPTS = HERE.parents[1] / "edps-hierarchy-management" / "scripts"
sys.path.insert(0, str(HERE))
from build_map_data import build  # noqa: E402
from map_format import validate  # noqa: E402


def refresh_metadata(orgmodel):
    """Run edps-hierarchy-management's build/refresh over the whole orgModel. Returns its exit code."""
    sys.path.insert(0, str(HIERARCHY_SCRIPTS))
    try:
        import build_metadata
    finally:
        sys.path.remove(str(HIERARCHY_SCRIPTS))
    with contextlib.redirect_stdout(sys.stderr):  # keep stdout free, as for the rest of this script
        return build_metadata.main(["--index", str(orgmodel)])


NAVIGATOR_PAGE = "process-navigator.html"  # edps-process-navigator's page, when it is built into the same folder


def render_page(doc, navigator=None):
    """Return the page HTML with `doc` embedded. `navigator` is the Process Navigator page's address relative to
    the map; with it, the map links a focused model to its scene there."""
    template = (ASSETS / "org-model-map.html").read_text(encoding="utf-8")
    # "</" would end the <script> element early; "<\/" is the same JSON string
    data = json.dumps(doc, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    config = json.dumps({"navigator": navigator}).replace("</", "<\\/")
    parts = {"__MAP_DATA__": data, "__MAP_CONFIG__": config,
             "/*__MAP_SCENE__*/": (ASSETS / "map-scene.js").read_text(encoding="utf-8"),
             "/*__MAP_PAGE__*/": (ASSETS / "map-page.js").read_text(encoding="utf-8")}
    for marker, text in parts.items():
        if template.count(marker) != 1:
            raise ValueError(f"template must contain {marker} exactly once")
        template = template.replace(marker, text)
    return template


LEVEL_PAGE = "org-model-map.html"  # a level's map page in a Model navigation folder (edps-model-navigation)


def level_shell(folder, context=None):
    """The map page of one level in a Model navigation folder: the page template with its scripts loaded from shared/
    and its data from the level's level-data.js beside it, instead of embedded. It depends only on the level's depth,
    so it changes only when this skill's template changes."""
    up = "../" * (len(folder.split("/")) if folder else 0)
    template = (ASSETS / "org-model-map.html").read_text(encoding="utf-8")
    scripts = "".join(f'<script src="{up}shared/{n}"></script>\n' for n in ("model-index.js", "model-navigation.js")) + \
        '<script src="level-data.js"></script>\n' + f'<script src="{up}shared/map-scene.js"></script>'
    parts = {'<script type="application/json" id="org-model-map-data">__MAP_DATA__</script>\n': "",
             '<script type="application/json" id="org-model-map-config">__MAP_CONFIG__</script>\n': "",
             "<script>\n/*__MAP_SCENE__*/\n</script>": scripts,
             "<script>\n/*__MAP_PAGE__*/\n</script>": f'<script src="{up}shared/map-page.js"></script>',
             "<body>": f"<body data-folder=\"{folder}\">"}
    for marker, text in parts.items():
        if template.count(marker) != 1:
            raise ValueError(f"template must contain {marker!r} exactly once")
        template = template.replace(marker, text)
    return template


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--out", required=True)
    ap.add_argument("--data")
    ap.add_argument("--orgmodel", default="OrgDocument/orgModel")
    ap.add_argument("--repo-root")
    ap.add_argument("--root-name", default="Organisation")
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--navigator", help="address of the Process Navigator page, relative to the map "
                                        f"(default: {NAVIGATOR_PAGE} when it exists beside --out)")
    ap.add_argument("--no-navigator", action="store_true", help="do not link to the Process Navigator")
    args = ap.parse_args(argv)
    if args.refresh and args.data:
        ap.error("--refresh builds from the orgModel; it cannot be used with --data")
    if args.refresh and refresh_metadata(args.orgmodel) != 0:
        print("REFRESH FAILED: hierarchy metadata not refreshed; page not written", file=sys.stderr)
        return 1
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
    navigator = None if args.no_navigator else args.navigator or (NAVIGATOR_PAGE if (out.parent / NAVIGATOR_PAGE).exists() else None)
    out.write_text(render_page(doc, navigator), encoding="utf-8")
    print(f"WROTE {out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
