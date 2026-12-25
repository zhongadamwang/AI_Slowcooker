#!/usr/bin/env python3
"""Build the Model navigation folder: the map and navigator data for every model level, the shared files, and each
level's pages, writing only what changed.

Usage:
  python3 build_navigation.py [--orgmodel DIR] [--out DIR] [--repo-root DIR] [--refresh] [--folder F ...] [--quiet]

  --orgmodel  orgModel folder (default: OrgDocument/orgModel)
  --out       the Model navigation folder (default: "Model navigation" beside the orgModel)
  --refresh   first refresh every process's hierarchy-metadata.json and the orgModel index
              (edps-hierarchy-management build_metadata.py --index)
  --folder    rebuild these levels whatever their inputs ("01/05"; "" or "." for the organization level); repeatable
  --quiet     print only the summary

What is rebuilt:
  - Each process's inputs (every .md and .json under its folder), the organization's (the index's processes and
    models, the organization's domain model, navigator-settings.json, the figure set) and the builder's scripts,
    page scripts and page templates are hashed. A
    process whose hash matches build-state.json is not read at all. A change to the organization's inputs or the
    builder reads every process.
  - Each level read is written only when its data changed, so a change inside one model rewrites only that level's
    level-data.js. Levels of models that no longer exist are removed.
  - The shared files (page scripts, figure set, model index) are written when their content changed.
  - Page files are written by the page skills' level shells when their text changed.

Nothing is ever written under the orgModel. The exit code is 1 when the orgModel cannot be read or the result is
invalid.
"""
import argparse
import contextlib
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import shared_files as sf  # noqa: E402
from build_map_data import build as build_map  # noqa: E402
from build_scene_data import SettingsError, build as build_scenes  # noqa: E402
from level_data import level_data, model_folders  # noqa: E402
from level_scenes import level_scene  # noqa: E402
from map_format import validate_level as validate_map_level  # noqa: E402
from scene_format import validate_level as validate_scene_level  # noqa: E402

HIERARCHY_SCRIPTS = sf.SKILLS / "edps-hierarchy-management" / "scripts"
STATE_FILE = "build-state.json"
STATE_FORMAT, STATE_VERSION = "model-navigation-state", "1.0"
LEVEL_FILE = "level-data.js"
ORG = ""  # the organization level's folder, and its key in build-state.json
BUILDER_SOURCES = [sf.MAP_SKILL / "scripts" / n for n in ("build_map_data.py", "level_data.py", "map_format.py")] + \
                  [sf.NAV_SKILL / "scripts" / n for n in ("build_scene_data.py", "level_scenes.py", "scene_format.py")] + \
                  [HERE / "build_navigation.py"]


def page_shells():
    """{file name: function(folder, context) -> text} of each page a level has. The page skills provide them; a skill
    whose level page is not available yet adds nothing. `context` holds `repo_base`: the repository root as an address
    relative to that level's folder, for links to the model files."""
    shells = {}
    for skill, module in ((sf.MAP_SKILL, "build_map_page"), (sf.NAV_SKILL, "build_navigator_page")):
        try:
            mod = __import__(module)
        except ImportError:
            continue
        if hasattr(mod, "LEVEL_PAGE") and hasattr(mod, "level_shell"):
            shells[mod.LEVEL_PAGE] = mod.level_shell
    return shells


def _hash(parts):
    h = hashlib.sha256()
    for name, data in parts:
        h.update(name.encode("utf-8") + b"\0" + (data if isinstance(data, bytes) else data.encode("utf-8")) + b"\0")
    return h.hexdigest()


def input_hashes(org, index):
    """{process folder: hash of its input files}, and ORG: the organization's inputs and the builder's code."""
    out = {}
    for proc in index.get("processes", []):
        folder = org / proc["folder"]
        files = sorted(p for p in folder.rglob("*") if p.is_file() and p.suffix in (".md", ".json"))
        out[proc["folder"]] = _hash((p.relative_to(org).as_posix(), p.read_bytes()) for p in files)
    shape = [{"folder": p["folder"], "name": p.get("name"), "models": p.get("models", [])} for p in index.get("processes", [])]
    org_parts = [("index", json.dumps(shape, sort_keys=True))]
    for name in ("domain-model.md", "navigator-settings.json"):
        if (org / name).is_file():
            org_parts.append((name, (org / name).read_bytes()))
    # the builder, the page scripts and templates, and the figure set: a change to any of them rebuilds every level
    templates = [sf.MAP_SKILL / "assets" / "org-model-map.html", sf.NAV_SKILL / "assets" / "navigator-page.html"]
    code = BUILDER_SOURCES + list(sf.PAGE_SCRIPTS.values()) + templates + [sf.figure_set_source(org)]
    org_parts += [(p.as_posix(), p.read_bytes()) for p in code]
    out[ORG] = _hash(org_parts)
    return out


def level_script(folder, data):
    text = json.dumps(data, ensure_ascii=False, indent=1).replace("</", "<\\/")
    label = folder or "the organization level"
    return (f"/* Model navigation level data for {label}: its map and scene data. Written by the build. */\n"
            "((window.ModelNavigation = window.ModelNavigation || {}).levels = window.ModelNavigation.levels || {})"
            f"[{json.dumps(folder)}] = {text};\n")


def read_state(nav):
    path = nav / STATE_FILE
    try:
        state = json.loads(path.read_text(encoding="utf-8"))
        return state.get("inputs", {}) if state.get("format") == STATE_FORMAT else {}
    except (OSError, ValueError):
        return {}


def refresh_metadata(org):
    sys.path.insert(0, str(HIERARCHY_SCRIPTS))
    import build_metadata
    with contextlib.redirect_stdout(sys.stderr):
        return build_metadata.main(["--index", str(org)])


def build(orgmodel_dir, nav_dir=None, repo_root=None, force=(), log=print):
    """Build the Model navigation folder. Returns a report: {written, removed, levels, read, skipped, problems}."""
    org = Path(orgmodel_dir)
    nav = Path(nav_dir) if nav_dir else org.parent / "Model navigation"
    if sf.inside(nav, org):
        raise ValueError(f"{nav} is inside the orgModel {org}; the build never writes there")
    index = json.loads((org / "hierarchy-index.json").read_text(encoding="utf-8"))
    hashes = input_hashes(org, index)
    old = read_state(nav)
    force = {f.strip("/").replace(".", "") if f in (".", "./") else f.strip("/") for f in force}
    forced_procs = {f.split("/")[0] for f in force if f}
    whole = old.get(ORG) != hashes[ORG] or ORG in force or not (nav / sf.SHARED_DIR / sf.INDEX_FILE).is_file()
    procs = [p["folder"] for p in index.get("processes", [])]
    to_read = set(procs) if whole else {p for p in procs if old.get(p) != hashes[p] or p in forced_procs}
    report = {"written": [], "removed": [], "levels": 0, "read": sorted(to_read), "skipped": sorted(set(procs) - to_read),
              "problems": [], "warnings": []}

    if whole or to_read:
        with contextlib.redirect_stderr(sys.stderr):
            map_doc, map_warnings = build_map(org, repo_root, now="-", only=None if whole else to_read)
            scene_doc = build_scenes(org, repo_root, only=None if whole else to_read)
        report["warnings"] = list(dict.fromkeys(map_warnings + scene_doc["warnings"]))
        folders = model_folders(map_doc)
        shells = page_shells()
        repo = Path(repo_root).resolve() if repo_root else org.resolve().parents[1]
        levels = sorted(f for f in folders.values() if f == ORG and whole or f != ORG)
        for folder in levels:
            data = {"folder": folder, "map": level_data(map_doc, folder, org)}
            try:
                data["scene"] = level_scene(scene_doc, folder)
            except KeyError:  # a model whose diagram the scene data does not hold
                data["scene"] = None
            problems = validate_map_level(data["map"]) + (validate_scene_level(data["scene"]) if data["scene"] else [])
            report["problems"] += [f"{folder or '(organization)'}: {p}" for p in problems]
            target = nav / folder if folder else nav
            files = {LEVEL_FILE: level_script(folder, data)}
            context = {"repo_base": Path(os.path.relpath(repo, target.resolve())).as_posix()}
            files.update({name: shell(folder, context) for name, shell in shells.items()})
            for name, text in files.items():
                path = target / name
                if folder in force and path.is_file():
                    path.unlink()  # a named level is rewritten whatever its inputs
                if sf.write_if_changed(path, text):
                    report["written"].append(path.relative_to(nav).as_posix())
            report["levels"] += 1
        if whole:
            written, removed = sf.write_shared(nav, sf.shared_files(org, map_doc), org)
            report["written"] += written
            report["removed"] += removed
            report["removed"] += remove_stale(nav, set(folders.values()), set(shells) | {LEVEL_FILE})
        else:
            report["removed"] += remove_stale(nav, set(folders.values()) | _built_elsewhere(nav, to_read, folders),
                                              set(shells) | {LEVEL_FILE}, within=to_read)

    state = {"format": STATE_FORMAT, "format_version": STATE_VERSION, "inputs": dict(sorted(hashes.items()))}
    if sf.write_if_changed(nav / STATE_FILE, json.dumps(state, indent=1) + "\n"):
        report["written"].append(STATE_FILE)
    for line in report["written"]:
        log(f"WROTE {line}")
    for line in report["removed"]:
        log(f"REMOVED {line}")
    return report


def _built_elsewhere(nav, to_read, folders):
    """Level folders of processes that were not read this time; they are kept as they are."""
    keep = set()
    for path in nav.rglob(LEVEL_FILE):
        rel = path.parent.relative_to(nav).as_posix()
        rel = "" if rel == "." else rel
        if rel and rel.split("/")[0] not in to_read:
            keep.add(rel)
    return keep


def remove_stale(nav, levels, names, within=None):
    """Remove the level files of folders that are no longer levels (only the files the build writes), then empty
    folders. With `within`, only folders under those processes are considered."""
    removed = []
    for path in sorted(nav.rglob("*"), key=lambda p: -len(p.parts)):
        if not path.is_file() or path.name not in names or sf.SHARED_DIR in path.relative_to(nav).parts:
            continue
        rel = path.parent.relative_to(nav).as_posix()
        rel = "" if rel == "." else rel
        if within is not None and (not rel or rel.split("/")[0] not in within):
            continue
        if rel not in levels:
            path.unlink()
            removed.append(path.relative_to(nav).as_posix())
    for path in sorted(nav.rglob("*"), key=lambda p: -len(p.parts)):
        if path.is_dir() and path.name != sf.SHARED_DIR and not any(path.iterdir()):
            path.rmdir()
    return removed


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--orgmodel", default="OrgDocument/orgModel")
    ap.add_argument("--out")
    ap.add_argument("--repo-root")
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--folder", action="append", default=[])
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args(argv)
    if args.refresh and refresh_metadata(args.orgmodel) != 0:
        print("REFRESH FAILED: hierarchy metadata not refreshed; nothing written", file=sys.stderr)
        return 1
    try:
        report = build(args.orgmodel, args.out, args.repo_root, force=args.folder,
                       log=(lambda line: None) if args.quiet else print)
    except (OSError, ValueError, SettingsError) as exc:
        print(f"ERROR {exc}", file=sys.stderr)
        return 1
    for w in report["warnings"]:
        print(f"WARNING {w}", file=sys.stderr)
    for p in report["problems"]:
        print(f"INVALID {p}", file=sys.stderr)
    print(f"{len(report['written'])} files written, {len(report['removed'])} removed; "
          f"{report['levels']} levels built from {len(report['read'])} processes read, {len(report['skipped'])} unchanged")
    return 1 if report["problems"] else 0


if __name__ == "__main__":
    sys.exit(main())
