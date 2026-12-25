"""HN-5 Path Length: report model-tree files whose full path would exceed the Windows limit.

Windows limits a full path to 259 characters. The clone folder is unknown, so the check
assumes one of up to --clone-length characters (default 100, e.g.
C:\\Users\\someone\\Documents\\GitHub\\AI_Slowcooker). For every file in a model tree:

    full length = clone length + 1 + length of the path from the repository root

There is no depth limit: a tree is never reported for its number of levels, only for a
path that is actually too long. As information, the check reports how many more sub-model
levels (3 characters each, "\\NN") the deepest model folder could take if it held a file
whose path inside its model folder is the longest allowed (--file-length, default 80).

Findings:
  ERROR  a full path over --limit, with the folder to shorten
  WARN   a path inside its model folder over --file-length (the naming convention's file rule)

Usage: python3 check_path_length.py TREE [TREE ...] [--clone-length N] [--limit N]
                                    [--file-length N] [--repo-root DIR] [--json]
TREE is an orgModel folder, a process folder, or any folder holding model trees.
Exit status 1 when any ERROR is found.
"""
import argparse
import json
import re
import sys
from pathlib import Path

RULE = "HN-5"
CLONE_LENGTH = 100
LIMIT = 259
FILE_LENGTH = 80
LEVEL_COST = 3  # "\NN"
SKIP_DIRS = {".git", "__pycache__", "node_modules"}

MODEL_FOLDER = re.compile(r"^\d{2}$")
# Old names are measured as they are until the tree is converted (edps-migration-tools).
OLD_MODEL_FOLDER = re.compile(r"^\d{2}\s*-\s*\S.*$|^\d{2}-[A-Za-z][A-Za-z0-9]*Boundary$")


def find_repo_root(start):
    """The nearest folder at or above start that holds .git; else the current folder."""
    start = Path(start).resolve()
    for folder in [start, *start.parents]:
        if (folder / ".git").exists():
            return folder
    return Path.cwd().resolve()


def is_model_folder(folder):
    name = folder.name
    if MODEL_FOLDER.match(name) or OLD_MODEL_FOLDER.match(name):
        return (folder / "main.md").is_file() or (folder / "collaboration.md").is_file()
    return False


def converted(path, tree):
    """Path below tree with every old-named model folder replaced by its two-digit number.
    Folders above the tree (for example a project folder named "08 - ...") are not model folders."""
    parts = path.relative_to(tree).parts
    return "/".join(p[:2] if OLD_MODEL_FOLDER.match(p) else p for p in parts[:-1]) + "/" + parts[-1]


def files_in(tree):
    for path in sorted(tree.rglob("*")):
        if path.is_file() and not SKIP_DIRS.intersection(path.relative_to(tree).parts):
            yield path


def model_folder_of(path, tree):
    """The deepest model folder that contains path (path's own folder included), or None."""
    for folder in path.parents:
        if folder == tree.parent:
            break
        if is_model_folder(folder):
            return folder
    return None


def check(trees, repo_root=None, clone_length=CLONE_LENGTH, limit=LIMIT, file_length=FILE_LENGTH):
    """Return (findings, summaries). Findings are dicts with rule, severity, location, message;
    summaries give, per tree, the longest full path and the remaining sub-model levels."""
    findings, summaries = [], []
    for tree in trees:
        tree = Path(tree).resolve()
        root = Path(repo_root).resolve() if repo_root else find_repo_root(tree)

        def rel(p):
            try:
                return p.relative_to(root).as_posix()
            except ValueError:
                return p.as_posix()

        def full(p):
            return clone_length + 1 + len(rel(p))

        longest, deepest = None, None
        for path in files_in(tree):
            length = full(path)
            if longest is None or length > longest[0]:
                longest = (length, rel(path))
            model = model_folder_of(path, tree)
            inside = path.relative_to(model).as_posix() if model else None
            if model and (deepest is None or len(rel(model)) > len(rel(deepest))):
                deepest = model
            if length > limit:
                below = path.relative_to(tree).as_posix()
                after = length - len(below) + len(converted(path, tree))
                if converted(path, tree) != below:
                    fix = (f"the tree uses old folder names; convert it with edps-migration-tools "
                           f"(the path would then be {after} characters"
                           + (")" if after <= limit else f", still over the limit: also shorten the folders "
                                                         f"above the tree ({rel(tree)}))"))
                elif inside is not None and len(inside) > file_length:
                    fix = (f"shorten '{inside}' inside its model folder {rel(model)} "
                           f"(at most {file_length} characters)")
                else:
                    fix = (f"shorten the folders above the tree ({rel(tree)}) or move the tree "
                           f"higher; the model folders are already named by number only")
                findings.append({"rule": RULE, "severity": "ERROR", "location": rel(path),
                                 "message": f"full path would be {length} characters with a "
                                            f"{clone_length}-character clone folder (limit {limit}); {fix}"})
            elif inside is not None and len(inside) > file_length:
                findings.append({"rule": RULE, "severity": "WARN", "location": rel(path),
                                 "message": f"path inside model folder {rel(model)} is {len(inside)} "
                                            f"characters (file rule: at most {file_length})"})
        summary = {"tree": rel(tree), "longest_path": longest[1] if longest else None,
                   "longest_length": longest[0] if longest else None, "levels_left": None}
        if deepest is not None:
            # A file of the longest allowed path inside a new sub-model below the deepest one.
            spare = limit - (clone_length + 1 + len(rel(deepest)) + 1 + file_length)
            summary["deepest_model"] = rel(deepest)
            summary["levels_left"] = max(spare // LEVEL_COST, 0)
        summaries.append(summary)
    return findings, summaries


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("trees", nargs="+", type=Path)
    parser.add_argument("--clone-length", type=int, default=CLONE_LENGTH)
    parser.add_argument("--limit", type=int, default=LIMIT)
    parser.add_argument("--file-length", type=int, default=FILE_LENGTH)
    parser.add_argument("--repo-root", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    missing = [str(t) for t in args.trees if not t.is_dir()]
    if missing:
        parser.error("not a folder: " + ", ".join(missing))
    findings, summaries = check(args.trees, args.repo_root, args.clone_length, args.limit, args.file_length)
    errors = [f for f in findings if f["severity"] == "ERROR"]
    if args.json:
        print(json.dumps({"rule": RULE, "status": "FAIL" if errors else "PASS",
                          "findings": findings, "trees": summaries}, indent=2))
    else:
        for f in findings:
            print(f"{f['severity']:5}  {f['rule']}  {f['location']}: {f['message']}")
        for s in summaries:
            line = f"INFO   {RULE}  {s['tree']}: longest path {s['longest_length']} characters"
            if s["levels_left"] is not None:
                line += f"; {s['levels_left']} more sub-model levels fit below {s['deepest_model']}"
            print(line)
        print(f"{RULE} Path Length: {'FAIL' if errors else 'PASS'} "
              f"({len(errors)} errors, {len(findings) - len(errors)} warnings)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
