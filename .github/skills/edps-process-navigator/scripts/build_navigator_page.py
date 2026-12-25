#!/usr/bin/env python3
"""Write the Process Navigator page: one self-contained HTML file with the scene data and figure set embedded.

Usage:
  python3 build_navigator_page.py --out FILE [--data FILE | --orgmodel DIR [--refresh] [--repo-root DIR]]
                                  [--figures FILE] [--map HREF | --no-map]

  --out       HTML file to write (required; the orgModel holds model data only, so the page goes elsewhere, for
              example a project's artifacts; the per-level pages are edps-model-navigation's)
  --data      embed this scene data file instead of building it from the orgModel
  --orgmodel  orgModel folder (default: OrgDocument/orgModel)
  --refresh   first refresh every process's hierarchy-metadata.json and the orgModel index
              (edps-hierarchy-management build_metadata.py --index), so one command brings the page up to date
  --figures   figure set to embed (default: the orgModel's navigator-figure-set.js, else the skill's neutral set)
  --map       the Org Model Map page relative to this page, for "Show on the map" (default: org-model-map.html when
              it exists beside --out; --no-map leaves the link out)

The page opens on the scene named in its address, #scene=<folder> ("01/03"); the map links to it that way.

The scene data is checked with scene_format.validate and the figure set with check_figures before they are
embedded; the exit code is 1 if either is invalid or the refresh fails. The page loads nothing from the
network: every script, style and drawing is inside the file.
"""
import argparse
import contextlib
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
HIERARCHY_SCRIPTS = HERE.parents[1] / "edps-hierarchy-management" / "scripts"
sys.path.insert(0, str(HERE))
import check_figures  # noqa: E402
from build_scene_data import SettingsError, build  # noqa: E402
from scene_format import validate  # noqa: E402

FIGURE_SET_FILE = "navigator-figure-set.js"
PAGE_FILE = "process-navigator.html"
MAP_PAGE = "org-model-map.html"  # edps-org-model-map's page, when it is built into the same folder


def refresh_metadata(orgmodel):
    """Run edps-hierarchy-management's build/refresh over the whole orgModel. Returns its exit code."""
    sys.path.insert(0, str(HIERARCHY_SCRIPTS))
    try:
        import build_metadata
    finally:
        sys.path.remove(str(HIERARCHY_SCRIPTS))
    with contextlib.redirect_stdout(sys.stderr):
        return build_metadata.main(["--index", str(orgmodel)])


def figure_set_for(orgmodel, figures=None):
    """The figure set file to embed: the one given, else the organization's, else the neutral default."""
    if figures:
        return Path(figures)
    own = Path(orgmodel) / FIGURE_SET_FILE
    return own if own.exists() else check_figures.DEFAULT_SET


def script(path):
    # "</" would end the <script> element early; "<\/" means the same inside JavaScript strings and regexes
    return Path(path).read_text(encoding="utf-8").replace("</", "<\\/")


def render_page(doc, figure_set, repo_base="", map_page=None):
    """Return the page HTML with the scene data `doc` and the figure set file embedded. `repo_base` is the
    repository root as a URL relative to the page, so links to model files work when the page is opened;
    `map_page` is the Org Model Map's address relative to the page, for its "Show on the map" link."""
    template = (ASSETS / "navigator-page.html").read_text(encoding="utf-8")
    data = json.dumps(doc, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    config = json.dumps({"repo_base": repo_base, "map": map_page}).replace("</", "<\\/")
    parts = {"__SCENE_DATA__": data, "__PAGE_CONFIG__": config,
             "/*__FIGURE_CORE__*/": script(check_figures.CORE),
             "/*__FIGURE_SET__*/": script(figure_set),
             "/*__NAVIGATOR_STAGE__*/": script(ASSETS / "navigator-stage.js"),
             "/*__NAVIGATOR_PLAY__*/": script(ASSETS / "navigator-play.js"),
             "/*__NAVIGATOR_DOCS__*/": script(ASSETS / "navigator-docs.js"),
             "/*__NAVIGATOR_PAGE__*/": script(ASSETS / "navigator-page.js")}
    for marker, text in parts.items():
        if template.count(marker) != 1:
            raise ValueError(f"template must contain {marker} exactly once")
        template = template.replace(marker, text)
    return template


LEVEL_PAGE = PAGE_FILE  # a level's navigator page in a Model navigation folder (edps-model-navigation)
LEVEL_START = """  NavigatorPage.start(JSON.parse(document.getElementById("navigator-scene-data").textContent),
                      FigureCore.load(NavigatorFigureSet), document,
                      JSON.parse(document.getElementById("navigator-config").textContent));"""


def level_shell(folder, context=None):
    """The navigator page of one level in a Model navigation folder: the page template with its scripts and the figure
    set loaded from shared/ and its data from the level's level-data.js beside it, instead of embedded. `context`
    gives `repo_base`, the repository root relative to the level's folder, for links to the model files. The page
    depends only on the level's depth and that address, so it changes only when this skill's template changes."""
    up = "../" * (len(folder.split("/")) if folder else 0)
    base = json.dumps({"repo_base": (context or {}).get("repo_base", "")})
    template = (ASSETS / "navigator-page.html").read_text(encoding="utf-8")

    def src(name):
        return f'<script src="{up}shared/{name}"></script>'

    parts = {'<script type="application/json" id="navigator-scene-data">__SCENE_DATA__</script>\n': "",
             '<script type="application/json" id="navigator-config">__PAGE_CONFIG__</script>\n':
                 src("model-index.js") + "\n" + src("model-navigation.js") + '\n<script src="level-data.js"></script>\n',
             "<script>\n/*__FIGURE_CORE__*/\n</script>": src("figure-core.js"),
             "<script>\n/*__FIGURE_SET__*/\n</script>": src("navigator-figure-set.js"),
             "<script>\n/*__NAVIGATOR_STAGE__*/\n</script>": src("navigator-stage.js"),
             "<script>\n/*__NAVIGATOR_PLAY__*/\n</script>": src("navigator-play.js"),
             "<script>\n/*__NAVIGATOR_DOCS__*/\n</script>": src("navigator-docs.js"),
             "<script>\n/*__NAVIGATOR_PAGE__*/\n</script>": src("navigator-page.js"),
             LEVEL_START: f"  NavigatorPage.startLevel(window.ModelNavigation, FigureCore.load(NavigatorFigureSet), document, {base});",
             "<body>": f'<body data-folder="{folder}">'}
    for marker, text in parts.items():
        if template.count(marker) != 1:
            raise ValueError(f"template must contain {marker!r} exactly once")
        template = template.replace(marker, text)
    return template


def check_figure_set(path):
    """Contract problems with the figure set; None when Node.js is missing and the set cannot be checked."""
    try:
        return check_figures.check(check_figures.draw(path))
    except RuntimeError:
        return None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--out", required=True)
    ap.add_argument("--data")
    ap.add_argument("--orgmodel", default="OrgDocument/orgModel")
    ap.add_argument("--repo-root")
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--figures")
    ap.add_argument("--map", help=f"address of the Org Model Map page, relative to this page (default: {MAP_PAGE} when it exists beside --out)")
    ap.add_argument("--no-map", action="store_true", help="do not link to the Org Model Map")
    args = ap.parse_args(argv)
    if args.refresh and args.data:
        ap.error("--refresh builds from the orgModel; it cannot be used with --data")
    if args.refresh and refresh_metadata(args.orgmodel) != 0:
        print("REFRESH FAILED: hierarchy metadata not refreshed; page not written", file=sys.stderr)
        return 1
    if args.data:
        doc = json.loads(Path(args.data).read_text(encoding="utf-8"))
    else:
        try:
            doc = build(args.orgmodel, args.repo_root)
        except SettingsError as exc:
            print(f"ERROR {exc}", file=sys.stderr)
            return 1
        for w in doc["warnings"]:
            print(f"WARNING {w}", file=sys.stderr)
    problems = validate(doc)
    for p in problems:
        print(f"INVALID {p}", file=sys.stderr)
    if problems:
        return 1
    figure_set = figure_set_for(args.orgmodel, args.figures)
    found = check_figure_set(figure_set)
    if found is None:
        print(f"WARNING node is not installed; figure set {figure_set} embedded without checking it", file=sys.stderr)
    elif found:
        for p in found:
            print(f"INVALID figure set {figure_set}: {p}", file=sys.stderr)
        return 1
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    repo_root = Path(args.repo_root) if args.repo_root else Path(args.orgmodel).resolve().parents[1]
    repo_base = Path(os.path.relpath(repo_root.resolve(), out.parent.resolve())).as_posix()
    map_page = None if args.no_map else args.map or (MAP_PAGE if (out.parent / MAP_PAGE).exists() else None)
    out.write_text(render_page(doc, figure_set, "" if repo_base == "." else repo_base, map_page), encoding="utf-8")
    print(f"WROTE {out} (figures: {figure_set})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
