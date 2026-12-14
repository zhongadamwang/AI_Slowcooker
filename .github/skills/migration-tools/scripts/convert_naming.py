"""Convert a model tree made with earlier skill versions to index-only folder and script names.

Earlier versions named process folders "[NN] - [Process Name]" and sub-model folders
"[NN]-[Name]Boundary". Deep trees then exceed the Windows path limit. This converter
renames every such folder to its two-digit number and keeps everything that pointed into it
working (PRJ-09 naming convention, section 8):

  1. plans the renames; two siblings that would get the same number stop the run;
  2. rewrites relative Markdown links (and Mermaid `click` paths) that pass through a renamed
     folder, in the tree and in every --fix-links-in folder;
  3. rewrites path strings in .json files (hierarchy-metadata.json, hierarchy-index.json,
     project-metadata.json linked_orgmodel, ...), folder-creation.log entries and
     `**Hierarchy Path**` lines;
  4. inside the tree, link text that is an old folder name becomes "[NN] - [Name]";
     elsewhere only link targets change (records of finished work keep their wording);
  5. puts the number in front of each model main.md heading ("# 01 - Name") and writes every
     `%% Decomposition: <Participant> → NN/collaboration.md` comment in the standard form,
     adding it where it is missing;
  6. renames use-case scripts "use-case-scripts/UC-[###]-[slug].md" to "UC-[###].md" (DD-011);
     links and script_ref values follow, and inside the tree plain mentions of the old file
     name change too; two scripts with the same number in one folder stop the run;
  7. with --apply, renames deepest first, rebuilds hierarchy-metadata.json and the hierarchy
     indexes with hierarchy-management's builder, and checks the result: every link that
     resolved before still resolves, every model name is still found, the builder links every
     sub-model, and a second run would change nothing.

Without --apply (preview) nothing is written.

Usage: python3 convert_naming.py TREE [--fix-links-in DIR ...] [--apply] [--report FILE]
TREE is an orgModel folder (holding process folders) or one process folder.
Exit status 1 when the run is blocked (clash, sub-model that cannot be linked) or a check fails.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "hierarchy-management" / "scripts"))
import build_metadata as bm  # noqa: E402

MODEL = re.compile(r"^\d{2}$")
OLD_PROCESS = bm.OLD_PROCESS_FOLDER
OLD_BOUNDARY = bm.OLD_BOUNDARY_FOLDER
OLD_SCRIPT = re.compile(r"^(UC-\d{3})-[^/\\]+\.md$")
SCRIPT_MENTION = re.compile(r"(?<![\w-])(UC-\d{3})-[A-Za-z0-9][A-Za-z0-9_-]*\.md\b")
SCRIPTS_DIR = "use-case-scripts"
TEXT_SUFFIXES = {".md", ".json", ".log"}
SKIP_DIRS = {".git", "node_modules", "__pycache__", "worktrees"}
LINK = re.compile(r"(!?\[)([^\]\n]*)\]\((<[^>\n]+>|[^)\s]+)((?:\s+\"[^\"\n]*\")?)\)")
CLICK = re.compile(r"^(\s*click\s+\S+\s+\")([^\"]+)(\")", re.M)
DECOMP_ANY = re.compile(r"^(\s*)%%\s*[Dd]ecompos(?:ed|ition)\s*:\s*(\S+)\s*(?:→|->)\s*(\S+?)/collaboration\.md\s*$", re.M)
HIER_PATH = re.compile(r"^(\s*-\s*\*\*Hierarchy Path\*\*:\s*`)([^`]*)(`)", re.M)
LOG_ENTRY = re.compile(r"^(\[[^\]]*\]\s+(?:CREATED|REMOVED)\s+)(\S+?)(/?)\s*$", re.M)
SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
GENERATED = {bm.INDEX_MD}  # rebuilt by the builder after apply


class Blocked(Exception):
    """The conversion cannot run; nothing is written."""


def find_repo_root(start):
    start = Path(start).resolve()
    for folder in [start, *start.parents]:
        if (folder / ".git").exists():
            return folder
    return Path.cwd().resolve()


def is_old(name):
    return bool(OLD_PROCESS.match(name) or OLD_BOUNDARY.match(name))


def first_heading(text):
    return bm.HEADING.search(text)


def pascal_words(name):
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", " ", name)


class Model:
    def __init__(self, path, parent, process):
        self.old = path                 # absolute path before conversion
        self.parent = parent            # parent Model or None
        self.process = process or self  # the process Model this one belongs to
        self.number = path.name[:2]
        self.new = None
        self.name = None
        self.children = []

    @property
    def renamed(self):
        return self.old != self.new

    def number_path(self):
        """Path from the process folder, e.g. '01/02' ('' for the process itself)."""
        parts, m = [], self
        while m.parent is not None:
            parts.append(m.number)
            m = m.parent
        return "/".join(reversed(parts))


class Converter:
    def __init__(self, tree, fix_links_in=(), repo_root=None):
        self.tree = Path(tree).resolve()
        self.repo = Path(repo_root).resolve() if repo_root else find_repo_root(self.tree)
        self.extra = [Path(d).resolve() for d in fix_links_in]
        self.models = []
        self.script_renames = {}  # old script path -> new file name ("UC-001.md")
        self.edits = {}      # original file path -> new text
        self.changes = []    # (kind, location, detail) for the report
        self.problems = []   # blocking problems

    # ---------------------------------------------------------------- discovery
    def is_process_tree(self):
        name = self.tree.name
        return (MODEL.match(name) or OLD_PROCESS.match(name)) and (self.tree / "collaboration.md").is_file()

    def discover(self):
        self.process_tree = bool(self.is_process_tree())
        processes = [self.tree] if self.process_tree else sorted(
            d for d in self.tree.iterdir() if d.is_dir() and (MODEL.match(d.name) or OLD_PROCESS.match(d.name)))
        for p in processes:
            self._walk(Model(p, None, None))

    def _walk(self, model):
        self.models.append(model)
        for d in sorted(model.old.iterdir()):
            if d.is_dir() and (MODEL.match(d.name) or OLD_BOUNDARY.match(d.name)):
                child = Model(d, model, model.process)
                model.children.append(child)
                self._walk(child)

    def plan_renames(self):
        for m in self.models:  # parents come before children
            base = m.parent.new if m.parent else m.old.parent
            m.new = base / m.number
        siblings = {}
        for m in self.models:
            siblings.setdefault(m.new, []).append(m)
        for new, group in siblings.items():
            if len(group) > 1:
                self.problems.append(f"clash: {', '.join(self.rel(g.old) for g in group)} would all become "
                                     f"{self.rel(new)}; renumber one of them first")
            elif new.exists() and new != group[0].old:
                self.problems.append(f"clash: {self.rel(group[0].old)} would become {self.rel(new)}, which already exists")

    def plan_script_renames(self):
        for m in self.models:
            folder = m.old / SCRIPTS_DIR
            if not folder.is_dir():
                continue
            targets = {}
            for f in sorted(folder.iterdir()):
                match = OLD_SCRIPT.match(f.name)
                if f.is_file() and match:
                    targets.setdefault(match.group(1) + ".md", []).append(f)
            for new_name, group in targets.items():
                if len(group) > 1:
                    self.problems.append(f"clash: {', '.join(self.rel(g) for g in group)} would all become "
                                         f"{new_name}; give one of them a free number first")
                elif (folder / new_name).exists():
                    self.problems.append(f"clash: {self.rel(group[0])} would become {new_name}, which already exists")
                else:
                    self.script_renames[group[0]] = new_name

    # ---------------------------------------------------------------- names
    def metadata(self, process):
        path = process.old / bm.METADATA_FILE
        try:
            return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
        except json.JSONDecodeError:
            return {}

    def node_for_folder(self, model):
        meta = self.metadata(model.process)
        old_rel = model.old.relative_to(model.process.old).as_posix()
        for key, node in meta.get("nodes", {}).items():
            if node.get("folder") in (old_rel, old_rel + "/"):
                return key, node
        return None, None

    def find_names(self):
        for m in self.models:
            main = m.old / "main.md"
            heading = bm.heading_name(main)
            if heading:
                m.name = heading
            elif m.parent is None:
                m.name = self.metadata(m).get("root_process", {}).get("name") or re.sub(r"^\d{2}\s*-\s*", "", m.old.name)
            else:
                _, node = self.node_for_folder(m)
                if node and node.get("label"):
                    m.name = node["label"] + " Boundary"
                else:
                    stem = re.sub(r"^\d{2}-?", "", m.old.name)
                    stem = re.sub(r"Boundary$", "", stem)
                    m.name = (pascal_words(stem) + " Boundary").strip() if stem else m.number

    # ---------------------------------------------------------------- path mapping
    def rel(self, path):
        try:
            return Path(path).relative_to(self.repo).as_posix()
        except ValueError:
            return Path(path).as_posix()

    def map_path(self, abs_path):
        """New location of abs_path (a normalised absolute path string), or None if nothing on it is renamed."""
        p = Path(abs_path)
        if p in self.script_renames:
            return (self.map_path(str(p.parent)) or p.parent) / self.script_renames[p]
        best = None
        for m in self.models:
            if m.renamed and (p == m.old or m.old in p.parents):
                if best is None or len(m.old.parts) > len(best.old.parts):
                    best = m
        if best is None:
            return None
        return best.new / p.relative_to(best.old) if p != best.old else best.new

    def new_location(self, path):
        return self.map_path(str(path)) or Path(path)

    def model_by_old(self, path):
        for m in self.models:
            if m.old == path:
                return m
        return None

    def rewrite_target(self, raw, file_dir, new_file_dir):
        """Rewritten link target, or None when it does not pass through a renamed folder."""
        inner, angle = (raw[1:-1], True) if raw.startswith("<") and raw.endswith(">") else (raw, False)
        if not inner or inner.startswith(("#", "/")) or SCHEME.match(inner):
            return None
        path_part, sep, anchor = inner.partition("#")
        decoded = unquote(path_part)
        target = os.path.normpath(os.path.join(file_dir, decoded))
        new_target = self.map_path(target)
        if new_target is None:
            return None
        if Path(os.path.normpath(os.path.join(new_file_dir, decoded))) == new_target:
            return None  # still correct from the file's new folder (e.g. "../main.md")
        new_rel = os.path.relpath(new_target, new_file_dir).replace(os.sep, "/")
        if decoded.endswith("/") and not new_rel.endswith("/"):
            new_rel += "/"
        if "%20" in path_part:
            new_rel = new_rel.replace(" ", "%20")
        out = new_rel + (sep + anchor if sep else "")
        return f"<{out}>" if angle else out

    # ---------------------------------------------------------------- text edits
    def files_to_scan(self):
        seen, roots = set(), [self.tree, *self.extra]
        for root in roots:
            if root.is_file():
                candidates = [root]
            else:
                candidates = (p for p in root.rglob("*") if p.is_file() and not SKIP_DIRS.intersection(p.relative_to(root).parts))
            for p in candidates:
                if p.suffix in TEXT_SUFFIXES and p not in seen:
                    seen.add(p)
                    yield p

    def in_tree(self, path):
        return path == self.tree or self.tree in path.parents

    def edit_markdown(self, path, text):
        file_dir, new_dir = str(path.parent), str(self.new_location(path.parent))
        own_tree = self.in_tree(path)

        def link(m):
            bang, label, raw, title = m.group(1), m.group(2), m.group(3), m.group(4)
            new_raw = self.rewrite_target(raw, file_dir, new_dir)
            new_label = label
            if own_tree:
                for model in self.models:
                    if model.renamed and label.strip("`") == model.old.name:
                        new_label = f"{model.number} - {model.name}"
            if new_raw is None and new_label == label:
                return m.group(0)
            if new_raw is not None:
                self.changes.append(("link", self.rel(path), f"{raw} → {new_raw}"))
            if new_label != label:
                self.changes.append(("link text", self.rel(path), f"[{label}] → [{new_label}]"))
            return f"{bang}{new_label}]({new_raw or raw}{title})"

        text = LINK.sub(link, text)

        def click(m):
            new_raw = self.rewrite_target(m.group(2), file_dir, new_dir)
            if new_raw is None:
                return m.group(0)
            self.changes.append(("click path", self.rel(path), f"{m.group(2)} → {new_raw}"))
            return m.group(1) + new_raw + m.group(3)

        text = CLICK.sub(click, text)
        if own_tree and path.name not in GENERATED and self.script_renames:
            old_names = {f.name for f in self.script_renames}

            def mention(m):
                if m.group(0) not in old_names:
                    return m.group(0)
                self.changes.append(("script name", self.rel(path), f"{m.group(0)} → {m.group(1)}.md"))
                return m.group(1) + ".md"
            text = SCRIPT_MENTION.sub(mention, text)
        return text

    def edit_json(self, path, text):
        try:
            doc = json.loads(text)
        except json.JSONDecodeError:
            return text
        strings = set()

        def walk(value):
            if isinstance(value, dict):
                for k, v in value.items():
                    strings.add(k)
                    walk(v)
            elif isinstance(value, list):
                for v in value:
                    walk(v)
            elif isinstance(value, str):
                strings.add(value)

        walk(doc)
        file_dir, new_dir = str(path.parent), str(self.new_location(path.parent))
        for s in sorted(strings, key=len, reverse=True):
            if not s or SCHEME.match(s) or not ("/" in s or s.endswith((".md", ".json")) or is_old(s)):
                continue
            new = self.rewrite_target(s, file_dir, new_dir)
            if new is None and s.startswith("OrgDocument/"):
                target = self.map_path(os.path.normpath(os.path.join(self.repo, s)))
                if target is not None:
                    new = self.rel(target) + ("/" if s.endswith("/") else "")
            if new is None:
                continue
            replacements = 0

            def replace_literal(match):
                nonlocal replacements
                if json.loads(match.group(0)) == s:
                    replacements += 1
                    return json.dumps(new, ensure_ascii=False)
                return match.group(0)

            text = re.sub(r'"(?:[^"\\]|\\.)*"', replace_literal, text)
            if replacements:
                self.changes.append(("json path", self.rel(path), f"{s} → {new}"))
        return text

    def edit_model_files(self, path, text):
        """Hierarchy Path lines, folder-creation.log entries and Decomposition comments."""
        model = self.model_by_old(path.parent)
        if model is None:
            return text
        if path.name == "main.md":
            if model.parent is not None:
                def hier(m):
                    value = model.number_path() + ("/" if m.group(2).endswith("/") else "")
                    if value == m.group(2):
                        return m.group(0)
                    self.changes.append(("hierarchy path", self.rel(path), f"{m.group(2)} → {value}"))
                    return m.group(1) + value + m.group(3)
                text = HIER_PATH.sub(hier, text)
            text = self.edit_heading(model, path, text)
        elif path.name == "folder-creation.log":
            def entry(m):
                target = self.map_path(os.path.normpath(os.path.join(str(path.parent), m.group(2))))
                if target is None:
                    return m.group(0)
                new = os.path.relpath(target, model.new).replace(os.sep, "/")
                self.changes.append(("log entry", self.rel(path), f"{m.group(2)} → {new}"))
                return m.group(1) + new + "/"
            text = LOG_ENTRY.sub(entry, text)
        elif path.name == "collaboration.md" and model.children:
            text = self.edit_decompositions(model, path, text)
        return text

    def edit_heading(self, model, path, text):
        m = first_heading(text)
        if m is None:
            lines = text.splitlines(keepends=True)
            i = 0
            while i < len(lines) and (not lines[i].strip() or lines[i].lstrip().startswith("<!--")):
                i += 1
            new = f"# {model.number} - {model.name}\n\n"
            self.changes.append(("heading", self.rel(path), f"added '{new.strip()}'"))
            return "".join(lines[:i]) + new + "".join(lines[i:])
        heading = m.group(1)
        num = re.match(r"^(\d{2})\s+-\s+", heading)
        if num:
            if num.group(1) != model.number:
                self.changes.append(("warning", self.rel(path),
                                     f"heading number {num.group(1)} differs from folder number {model.number}; left as is"))
            return text
        new = f"{model.number} - {heading}"
        self.changes.append(("heading", self.rel(path), f"'# {heading}' → '# {new}'"))
        return text[:m.start(1)] + new + text[m.end(1):]

    def edit_decompositions(self, parent, path, text):
        linked = {}

        def comment(m):
            indent, pid, folder = m.group(1), m.group(2), m.group(3)
            child = next((c for c in parent.children if folder in (c.old.name, c.number)), None)
            if child is None:
                return m.group(0)
            linked[child.old] = pid
            new = f"{indent}%% Decomposition: {pid} → {child.number}/collaboration.md"
            if new != m.group(0):
                self.changes.append(("decomposition", self.rel(path), f"{m.group(0).strip()} → {new.strip()}"))
            return new

        text = DECOMP_ANY.sub(comment, text)
        logged = bm.log_decompositions(parent.old)
        for child in parent.children:
            if child.old in linked:
                continue
            pid = logged.get(child.old.name)
            if pid is None:
                pid, _ = self.node_for_folder(child)
            if pid is None:
                self.problems.append(f"cannot link {self.rel(child.old)} to a participant: add "
                                     f"'%% Decomposition: <ParticipantId> → {child.old.name}/collaboration.md' "
                                     f"to {self.rel(path)}")
                continue
            decl = re.compile(r"^(\s*)(?:participant|actor)\s+" + re.escape(pid) + r"(?=[\s@]|$).*$", re.M)
            m = decl.search(text)
            if m is None:
                self.problems.append(f"cannot place the Decomposition comment for {self.rel(child.old)}: "
                                     f"participant {pid} is not declared in {self.rel(path)}")
                continue
            new = f"\n{m.group(1)}%% Decomposition: {pid} → {child.number}/collaboration.md"
            text = text[:m.end()] + new + text[m.end():]
            self.changes.append(("decomposition", self.rel(path), f"added '{new.strip()}'"))
        return text

    def plan(self):
        self.discover()
        self.plan_renames()
        self.plan_script_renames()
        self.find_names()
        for m in self.models:
            if m.renamed:
                self.changes.append(("rename", self.rel(m.old), f"→ {self.rel(m.new)}  ({m.number} - {m.name})"))
        for old, new_name in self.script_renames.items():
            self.changes.append(("script rename", self.rel(old), f"→ {new_name}"))
        for m in self.models:
            if not (m.old / "main.md").is_file():
                self.changes.append(("warning", self.rel(m.old), "no main.md; the model's name is only in the metadata"))
        for path in self.files_to_scan():
            original = path.read_text(encoding="utf-8", errors="surrogateescape")
            text = original
            if path.suffix == ".md":
                text = self.edit_markdown(path, text)
            elif path.suffix == ".json":
                text = self.edit_json(path, text)
            if self.in_tree(path):
                text = self.edit_model_files(path, text)
            if text != original:
                self.edits[path] = text
        return self

    @property
    def change_count(self):
        return len([c for c in self.changes if c[0] != "warning"])

    # ---------------------------------------------------------------- apply and check
    def link_snapshot(self):
        """{(new file path, index): resolves} for every relative link in the scanned Markdown files."""
        snap = {}
        for path in self.files_to_scan():
            if path.suffix != ".md" or path.name in GENERATED:
                continue
            text = path.read_text(encoding="utf-8", errors="surrogateescape")
            for i, m in enumerate(LINK.finditer(text)):
                raw = m.group(3)
                inner = raw[1:-1] if raw.startswith("<") else raw
                if not inner or inner.startswith(("#", "/")) or SCHEME.match(inner):
                    continue
                target = Path(os.path.normpath(os.path.join(path.parent, unquote(inner.partition("#")[0]))))
                snap[(path, i)] = target.exists()
        return snap

    def names(self, after):
        found = {}
        for m in self.models:
            folder = m.new if after else m.old
            found[m.number_path() or m.number] = bm.heading_name(folder / "main.md")
        return found

    def apply(self):
        """Write, rename, rebuild and check. Returns a list of failed checks (empty when all pass)."""
        before_links = self.link_snapshot()
        before_names = {k: v for k, v in self.names(after=False).items() if v}
        for path, text in self.edits.items():
            path.write_text(text, encoding="utf-8", errors="surrogateescape")
        for old, new_name in self.script_renames.items():
            old.rename(old.parent / new_name)  # before any folder on its path is renamed
        for m in sorted(self.models, key=lambda m: len(m.old.parts), reverse=True):
            if m.renamed:
                # deepest first, so each folder's parent still has its old name
                m.old.rename(m.old.parent / m.number)
        failures, self.build_results = [], []
        for m in self.models:
            if m.parent is None:
                status, warnings, errors = bm.refresh(m.new)
                self.build_results.append((self.rel(m.new), status, warnings + errors))
                failures += [f"{self.rel(m.new)}: {e}" for e in errors]
                failures += [f"{self.rel(m.new)}: builder: {w}" for w in warnings
                             if "matches this folder" in w or "has no collaboration.md" in w]
        if self.process_tree:
            parent = self.new_location(self.tree).parent
            index_dir = parent if (parent / bm.INDEX_FILE).is_file() else None
        else:
            index_dir = self.tree
        if index_dir is not None:
            try:
                self.build_results.append((self.rel(index_dir), "index " + bm.write_index(index_dir), []))
            except bm.OldNamingError as exc:
                self.build_results.append((self.rel(index_dir), "index not rebuilt", [str(exc)]))
        # checks
        for (path, i), resolved in before_links.items():
            if not resolved:
                continue
            new_path = self.new_location(path)
            text = new_path.read_text(encoding="utf-8", errors="surrogateescape")
            match = list(LINK.finditer(text))[i]
            raw = match.group(3)
            inner = raw[1:-1] if raw.startswith("<") else raw
            target = Path(os.path.normpath(os.path.join(new_path.parent, unquote(inner.partition("#")[0]))))
            if not target.exists():
                failures.append(f"link no longer resolves: {self.rel(new_path)}: {raw}")
        for m in self.models:
            if m.parent is None:
                for idx in (m.new / bm.INDEX_MD,):
                    if idx.is_file():
                        for lm in LINK.finditer(idx.read_text(encoding="utf-8")):
                            if not (idx.parent / unquote(lm.group(3))).exists():
                                failures.append(f"generated index link does not resolve: {self.rel(idx)}: {lm.group(3)}")
        after_names = self.names(after=True)
        for key, name in before_names.items():
            if after_names.get(key) != name:
                failures.append(f"model {key}: name '{name}' became '{after_names.get(key)}'")
        again = Converter(self.new_location(self.tree), [self.new_location(d) for d in self.extra], self.repo).plan()
        if again.change_count or again.problems:
            failures.append(f"a second run would still change {again.change_count} things: "
                            + "; ".join(f"{k} {loc} {d}" for k, loc, d in again.changes[:5]))
        return failures

    # ---------------------------------------------------------------- report
    def report(self, applied, failures=None):
        lines = ["# Model Folder Naming Conversion", "",
                 f"**Tree**: `{self.rel(self.tree)}`  ",
                 f"**Mode**: {'apply' if applied else 'preview (nothing was written)'}  ",
                 f"**Links fixed in**: {', '.join(f'`{self.rel(d)}`' for d in self.extra) or 'the tree only'}", ""]
        if self.problems:
            lines += ["## Blocked", "", *[f"- {p}" for p in self.problems], ""]
        kinds = {}
        for kind, loc, detail in self.changes:
            kinds.setdefault(kind, []).append((loc, detail))
        lines += ["## Summary", "", "| Change | Count |", "|---|---|"]
        lines += [f"| {k} | {len(v)} |" for k, v in kinds.items()] or ["| (none) | 0 |"]
        lines += [""]
        for kind, items in kinds.items():
            lines += [f"## {kind[0].upper() + kind[1:]}", ""]
            lines += [f"- `{loc}`: {detail}" for loc, detail in items]
            lines += [""]
        if applied:
            lines += ["## Rebuilt", ""]
            lines += [f"- `{loc}`: {status}" + (f" ({'; '.join(msgs)})" if msgs else "")
                      for loc, status, msgs in getattr(self, "build_results", [])]
            lines += ["", "## Checks", ""]
            lines += [f"- FAIL: {f}" for f in failures] if failures else [
                "- Every link that resolved before still resolves",
                "- Every model name is still found",
                "- The builder linked every sub-model",
                "- A second run changes nothing"]
            lines += [""]
        return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("tree", type=Path)
    parser.add_argument("--fix-links-in", action="append", default=[], type=Path,
                        help="another folder or file whose links into the tree should be fixed (repeatable)")
    parser.add_argument("--apply", action="store_true", help="make the changes (default: preview only)")
    parser.add_argument("--report", type=Path, help="write the conversion report to this file")
    parser.add_argument("--repo-root", type=Path)
    args = parser.parse_args(argv)
    if not args.tree.is_dir():
        parser.error(f"not a folder: {args.tree}")
    conv = Converter(args.tree, args.fix_links_in, args.repo_root).plan()
    failures = None
    if args.apply and not conv.problems:
        failures = conv.apply()
    text = conv.report(applied=args.apply and not conv.problems, failures=failures)
    if args.report:
        args.report.write_text(text, encoding="utf-8")
    print(text)
    return 1 if conv.problems or failures else 0


if __name__ == "__main__":
    sys.exit(main())
