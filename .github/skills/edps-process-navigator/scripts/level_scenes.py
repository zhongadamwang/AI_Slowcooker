"""Level scene data (format 2.0, references/level-scene-format.md): the scene data for one model level.

A level is one model folder of the orgModel ("01", "01/05") or the organization level (""). Its data holds what that
level's navigator page plays: the level's scene (participants, steps, blocks, items, documents), with each decomposed
participant naming the child level it opens and the scene naming the parent level. The organization level has no
scene; it lists the processes to start from. Names of other levels come from the model index the page loads beside
it, so a level's data changes only when that level's own model changes.

`shared` lists the organization master-data classes this scene's entities use (the page tags them), not every
master-data class, so a change to master data rewrites only the levels that use the changed class.

The output is deterministic (no timestamp), so an unchanged level gives identical text.

Usage:
  python3 level_scenes.py FOLDER [--orgmodel DIR] [--repo-root DIR]     print one level's data ("" for the organization)
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build_scene_data import SettingsError, build  # noqa: E402
from scene_format import LEVEL_FORMAT, LEVEL_VERSION, validate_level  # noqa: E402


def level_scene(doc, folder):
    """The level scene data for `folder` ("" for the organization level), from a whole scene document (build)."""
    if folder == "":
        return {"format": LEVEL_FORMAT, "format_version": LEVEL_VERSION, "folder": "", "scene": None,
                "processes": [{"id": p["id"], "name": p["name"]} for p in doc["processes"]], "shared": [],
                "warnings": []}
    scene = next((s for s in doc["scenes"] if s["id"] == folder), None)
    if scene is None:
        raise KeyError(f"no scene in folder {folder!r}")
    master = set(doc["organization"]["classes"])
    shared = sorted({p["class"] for p in scene["participants"] if p["class"] in master})
    where = scene["path"].rsplit("/", 1)[0] + "/"
    warnings = [w for w in doc["warnings"] if w.startswith(scene["path"]) or w.startswith(where)]
    return {"format": LEVEL_FORMAT, "format_version": LEVEL_VERSION, "folder": folder, "scene": scene,
            "processes": [], "shared": shared, "warnings": warnings}


def levels(orgmodel_dir, repo_root=None):
    """{folder: level scene data} for the organization level and every scene of the orgModel."""
    doc = build(orgmodel_dir, repo_root, now=None)
    folders = [""] + sorted(s["id"] for s in doc["scenes"])
    return {f: level_scene(doc, f) for f in folders}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("folder")
    ap.add_argument("--orgmodel", default="OrgDocument/orgModel")
    ap.add_argument("--repo-root")
    args = ap.parse_args(argv)
    try:
        data = level_scene(build(args.orgmodel, args.repo_root), args.folder.strip("/"))
    except (KeyError, SettingsError) as exc:
        print(f"ERROR {exc.args[0] if isinstance(exc, KeyError) else exc}", file=sys.stderr)
        return 1
    problems = validate_level(data)
    for p in problems:
        print(f"INVALID {p}", file=sys.stderr)
    print(json.dumps(data, indent=2, ensure_ascii=False))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
