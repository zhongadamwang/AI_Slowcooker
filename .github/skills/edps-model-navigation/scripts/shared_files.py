"""The shared files of the Model navigation folder: what every level's pages load from `shared/`.

  model-navigation.js                  where a page sits, links to other levels, loading another level's data
  map-scene.js, map-page.js            the Org Model Map's page scripts (edps-org-model-map)
  figure-core.js, navigator-*.js       the Process Navigator's page scripts (edps-process-navigator)
  navigator-figure-set.js              the organization's figure set, copied from the orgModel (the skill's neutral
                                       set when the orgModel has none)
  model-index.js                       every model's folder, id, name, level, parent and children

Every file is a classic script, so a page opened from file:// loads it with <script src>; data files assign to
`window.ModelNavigation`. A file is written only when its content changed, and nothing is ever written under the
orgModel: the figure set is read there and copied here.

Usage (as a module): files = shared_files(orgmodel_dir, map_doc); written = write_shared(nav_dir, files, orgmodel_dir)
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILLS = HERE.parents[1]
MAP_SKILL = SKILLS / "edps-org-model-map"
NAV_SKILL = SKILLS / "edps-process-navigator"
sys.path.insert(0, str(MAP_SKILL / "scripts"))
sys.path.insert(0, str(NAV_SKILL / "scripts"))
import check_figures  # noqa: E402
from level_data import model_folders  # noqa: E402

SHARED_DIR = "shared"
FIGURE_SET_FILE = "navigator-figure-set.js"
INDEX_FILE = "model-index.js"
INDEX_FORMAT, INDEX_VERSION = "model-navigation-index", "1.0"
PAGE_SCRIPTS = {
    "model-navigation.js": HERE.parent / "assets" / "model-navigation.js",
    "map-scene.js": MAP_SKILL / "assets" / "map-scene.js",
    "map-page.js": MAP_SKILL / "assets" / "map-page.js",
    "figure-core.js": check_figures.CORE,
    "navigator-stage.js": NAV_SKILL / "assets" / "navigator-stage.js",
    "navigator-play.js": NAV_SKILL / "assets" / "navigator-play.js",
    "navigator-docs.js": NAV_SKILL / "assets" / "navigator-docs.js",
    "navigator-page.js": NAV_SKILL / "assets" / "navigator-page.js",
}


def figure_set_source(orgmodel_dir):
    """The organization's figure set in the orgModel, or the skill's neutral set when there is none."""
    own = Path(orgmodel_dir) / FIGURE_SET_FILE
    return own if own.is_file() else check_figures.DEFAULT_SET


def model_index(map_doc):
    """Every model of the map data (format 2.2) by folder: {folder, id, name, level, parent, children}, in folder order.
    The organization level's folder is ""; parent and children are folders."""
    folders = model_folders(map_doc)
    models = []
    for m in map_doc["models"]:
        if m["id"] not in folders:
            continue
        models.append({"folder": folders[m["id"]], "id": m["id"], "name": m["name"], "level": m["level"],
                       "parent": folders.get(m["parent"]) if m["parent"] else None,
                       "children": [folders[c] for c in m["children"] if c in folders]})
    return {"format": INDEX_FORMAT, "format_version": INDEX_VERSION,
            "models": sorted(models, key=lambda x: [int(p) if p.isdigit() else p for p in x["folder"].split("/") if p])}


def index_script(index):
    data = json.dumps(index, ensure_ascii=False, indent=1).replace("</", "<\\/")
    return ("/* Model navigation index: every model's folder, name, level, parent and children. Written by the build. */\n"
            f"(window.ModelNavigation = window.ModelNavigation || {{}}).index = {data};\n")


def shared_files(orgmodel_dir, map_doc):
    """{file name in shared/: text} for this orgModel."""
    files = {name: path.read_text(encoding="utf-8") for name, path in PAGE_SCRIPTS.items()}
    files[FIGURE_SET_FILE] = figure_set_source(orgmodel_dir).read_text(encoding="utf-8")
    files[INDEX_FILE] = index_script(model_index(map_doc))
    return files


def write_if_changed(path, text):
    """Write `text` to `path` unless it already holds exactly that; True when it wrote."""
    path = Path(path)
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return True


def inside(path, folder):
    path, folder = Path(path).resolve(), Path(folder).resolve()
    return path == folder or folder in path.parents


def write_shared(nav_dir, files, orgmodel_dir):
    """Write `files` into nav_dir/shared, only those whose content changed, and remove files no longer produced.
    Returns (written, removed) as lists of paths relative to nav_dir. Refuses to write inside the orgModel."""
    if inside(nav_dir, orgmodel_dir):
        raise ValueError(f"{nav_dir} is inside the orgModel {orgmodel_dir}; the build never writes there")
    shared = Path(nav_dir) / SHARED_DIR
    written = [f"{SHARED_DIR}/{name}" for name, text in sorted(files.items()) if write_if_changed(shared / name, text)]
    removed = []
    if shared.is_dir():
        for p in sorted(shared.iterdir()):
            if p.is_file() and p.name not in files:
                p.unlink()
                removed.append(f"{SHARED_DIR}/{p.name}")
    return written, removed
