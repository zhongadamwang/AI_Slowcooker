#!/usr/bin/env python3
"""Measure the rebuild cost of the per-level pages against the single pages (T13).

For an orgModel (this repository's, and a generated large one), each in a copy kept in its own git repository:
  single pages  build_map_page.py and build_navigator_page.py write one map and one navigator for the whole orgModel
  per level     edps-model-navigation's build_navigation.py writes the Model navigation folder
Each is built once and committed; then one leaf model's diagram gets one changed message and one new entity, and the
pages are rebuilt. Recorded for the rebuild: time, files written, bytes written, and the git diff (lines, bytes).
The assisted refresh is measured by its proxy: the commands the update workflow runs and the output it reads.

Usage: python3 measure_rebuild.py [--out DIR] [--processes N --branching B --depth D [D ...]]   (writes rebuild-cost.json)
"""
import argparse
import contextlib
import io
import json
import os
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
SKILLS = REPO / ".github" / "skills"
ORGMODEL = REPO / "OrgDocument" / "orgModel"
MAP = SKILLS / "edps-org-model-map" / "scripts" / "build_map_page.py"
NAV = SKILLS / "edps-process-navigator" / "scripts" / "build_navigator_page.py"
LEVELS = SKILLS / "edps-model-navigation" / "scripts" / "build_navigation.py"
sys.path.insert(0, str(SKILLS / "edps-hierarchy-management" / "scripts"))
import build_metadata  # noqa: E402


# ---------------------------------------------------------------- a generated orgModel

def generate(org, processes, branching, depth, entities=3):
    """An orgModel of `processes` processes, each control decomposed `depth` levels down with `branching` controls
    per model and `entities` entities per model. Returns the number of models and one leaf folder."""
    org.mkdir(parents=True)
    leaf = None
    count = 0

    def model(folder, path, name, parent_actor, level):
        nonlocal leaf, count
        count += 1
        folder.mkdir(parents=True, exist_ok=True)
        tag = path.replace("/", "_")
        number = path.split("/")[-1]
        lines = ["```mermaid", "sequenceDiagram"]
        actor = parent_actor or "User"
        lines.append(f'    participant {actor}@{{ "type": "actor", "label": "{actor}" }}')
        lines.append("    box Work")
        controls = [f"C{tag}_{i}" for i in range(1, branching + 1)]
        ents = [f"E{tag}_{i}" for i in range(1, entities + 1)]
        for i, c in enumerate(controls, 1):
            lines.append(f'        participant {c}@{{ "type": "control", "label": "Step {path}.{i}" }}')
            if level < depth:
                lines.append(f"        %% Decomposition: {c} → {i:02d}/collaboration.md")
        for i, e in enumerate(ents, 1):
            lines.append(f'        participant {e}@{{ "type": "entity", "label": "Record {path}.{i}" }}')
        lines.append("    end")
        for i, c in enumerate(controls):
            lines.append(f"    {actor}->>{c}: Do step {i + 1}")
            lines.append(f"    {c}->>{ents[i % entities]}: Write record {i % entities + 1}")
            lines.append(f"    {c}->>{ents[(i + 1) % entities]}: Read record {(i + 1) % entities + 1}")
        lines.append(f"    {controls[0]}-->>{actor}: Done")
        lines.append("```")
        (folder / "collaboration.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        cls = ["```mermaid", "classDiagram"] + [f"    class {e} {{\n        +id: String\n        +status: String\n    }}" for e in ents]
        cls += [f"    {ents[i]} --> {ents[i + 1]} : refers to" for i in range(len(ents) - 1)] + ["```", "", "## Entities", "",
                "| Class | Owner |", "|---|---|"] + [f"| {e} | {controls[i % branching]} |" for i, e in enumerate(ents)]
        (folder / "domain-model.md").write_text("\n".join(cls) + "\n", encoding="utf-8")
        (folder / "process.md").write_text(f"# {number} - {name} — Process Flow\n\n1. Do the steps\n", encoding="utf-8")
        (folder / "main.md").write_text(f"# {number} - {name}\n\nA generated model.\n", encoding="utf-8")
        if level < depth:
            for i, c in enumerate(controls, 1):
                model(folder / f"{i:02d}", f"{path}/{i:02d}", f"Step {path}.{i} Boundary", c, level + 1)
        else:
            leaf = leaf or path

    for p in range(1, processes + 1):
        model(org / f"{p:02d}", f"{p:02d}", f"Process {p}", None, 1)
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        for p in range(1, processes + 1):
            build_metadata.refresh(org / f"{p:02d}")
        build_metadata.write_index(org)
    return count, leaf


# ---------------------------------------------------------------- measuring

def run(cmd, cwd):
    t0 = time.perf_counter()
    res = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"{' '.join(map(str, cmd))} failed:\n{res.stderr[-2000:]}")
    return time.perf_counter() - t0, res.stdout + res.stderr


def git(cwd, *args):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True).stdout


def snapshot(folder):
    return {p: p.stat().st_mtime_ns for p in folder.rglob("*") if p.is_file()} if folder.exists() else {}


def written_since(folder, before):
    after = snapshot(folder)
    return [p for p, t in after.items() if before.get(p) != t]


def diff_size(cwd, paths):
    """Lines and bytes of the git diff of `paths` against the last commit."""
    num = git(cwd, "diff", "--numstat", "--", *paths)
    lines = sum(int(a) + int(d) for a, d, _ in (l.split("\t", 2) for l in num.splitlines() if l and l[0].isdigit()))
    return lines, len(git(cwd, "diff", "--", *paths).encode("utf-8"))


def change_leaf(org, leaf):
    """One message changed and one entity added in a leaf model's diagram."""
    path = org / leaf / "collaboration.md"
    text = path.read_text(encoding="utf-8")
    text = text.replace(": Do step 1\n", ": Do step 1 carefully\n", 1)
    text = text.replace("    end\n", '        participant Note_added@{ "type": "entity", "label": "Added Note" }\n    end\n', 1)
    path.write_text(text, encoding="utf-8")
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        build_metadata.refresh(org / leaf.split("/")[0])
        build_metadata.write_index(org)


def measure(source_org, leaf, label, generated=False, repeats=3):
    """Both approaches on a copy of `source_org`; returns the measurements."""
    out = {"orgmodel": label}
    for approach in ("single pages", "per level"):
        times, results = [], None
        for r in range(repeats):
            with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
                root = Path(tmp)
                org = root / "OrgDocument" / "orgModel"
                shutil.copytree(source_org, org, ignore=shutil.ignore_patterns("*.html"))
                pages = root / "OrgDocument" / ("pages" if approach == "single pages" else "Model navigation")
                git(root, "init", "-q")
                git(root, "config", "user.email", "m@example.com")
                git(root, "config", "user.name", "measure")
                git(root, "config", "gc.auto", "0")  # no background maintenance while the folder is removed
                git(root, "config", "core.fsmonitor", "false")

                def build():
                    if approach == "single pages":
                        t1, o1 = run([sys.executable, MAP, "--orgmodel", org, "--out", pages / "org-model-map.html"], root)
                        t2, o2 = run([sys.executable, NAV, "--orgmodel", org, "--out", pages / "process-navigator.html"], root)
                        return t1 + t2, o1 + o2, 2
                    t, o = run([sys.executable, LEVELS, "--orgmodel", org, "--out", pages], root)
                    return t, o, 1

                first, _, _ = build()
                git(root, "add", "-A")
                git(root, "commit", "-qm", "built")
                change_leaf(org, leaf)
                git(root, "add", "-A", "OrgDocument/orgModel")
                git(root, "commit", "-qm", "model changed")
                before = snapshot(pages)
                t, output, commands = build()
                times.append(t)
                if results is None:
                    written = written_since(pages, before)
                    lines, diff_bytes = diff_size(root, [str(pages.relative_to(root))])
                    results = {
                        "first_build_s": round(first, 3),
                        "files_total": len(snapshot(pages)),
                        "size_total_bytes": sum(p.stat().st_size for p in snapshot(pages)),
                        "files_written": len(written),
                        "written": sorted(str(p.relative_to(pages)) for p in written),
                        "bytes_written": sum(p.stat().st_size for p in written),
                        "diff_lines": lines,
                        "diff_bytes": diff_bytes,
                        "refresh_commands": commands,
                        "output_chars": len(output),
                    }
        results["rebuild_s_median"] = round(statistics.median(times), 3)
        results["rebuild_s_runs"] = [round(x, 3) for x in times]
        out[approach] = results
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--out", default=str(HERE))
    ap.add_argument("--processes", type=int, default=10)
    ap.add_argument("--branching", type=int, default=3)
    ap.add_argument("--depth", type=int, nargs="+", default=[4, 5], help="levels of each generated orgModel (one run per value)")
    args = ap.parse_args(argv)
    results = {"date": time.strftime("%Y-%m-%d"), "python": sys.version.split()[0], "machine": os.uname().machine, "runs": []}
    # this repository's orgModel: change a leaf of model 01
    results["runs"].append(measure(ORGMODEL, "01/05/01", "this orgModel (14 models)"))
    for depth in args.depth:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            gen = Path(tmp) / "orgModel"
            count, leaf = generate(gen, args.processes, args.branching, depth)
            label = f"generated ({count} models: {args.processes} processes, {args.branching} controls per model, {depth} levels)"
            results["runs"].append(measure(gen, leaf, label, generated=True))
    path = Path(args.out) / "rebuild-cost.json"
    path.write_text(json.dumps(results, indent=1) + "\n", encoding="utf-8")
    for r in results["runs"]:
        print(r["orgmodel"])
        for approach in ("single pages", "per level"):
            x = r[approach]
            print(f"  {approach:13} rebuild {x['rebuild_s_median']:.3f} s, {x['files_written']} files / {x['bytes_written']} bytes written, "
                  f"diff {x['diff_lines']} lines / {x['diff_bytes']} bytes, {x['refresh_commands']} command(s), {x['output_chars']} output chars")
    print(f"WROTE {path}")


if __name__ == "__main__":
    sys.exit(main())
