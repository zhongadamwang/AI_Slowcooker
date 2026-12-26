"""Place the business classes of one orgModel process by the entity placement rule.

Preview (writes nothing):
    python3 place_classes.py PROCESS_FOLDER [--home Class=folder ...] [--master Class,...] [--diff]

Apply:
    python3 place_classes.py --apply PROCESS_FOLDER [--home Class=folder ...] [--master Class,...]

Every business class gets one home (references/entity-placement.md):
- its definition (class block with attributes and methods, and its entities-table row) is kept in the home
  only, with the attributes, comments and table text of every other copy merged in: a cell that another copy
  says more fully takes that copy's text, requirement references (R-001, FR-2.1) of every copy are kept, and a
  wording that cannot be merged is reported for a manual merge; other models draw it by name only;
- each relationship is stated once: in the home of both classes; in the home of the class that uses a shared
  class (organization master data, or a class the process root defines, which every sub-model may use); or in
  the lowest model containing both homes; a model it leaves gets a line under Relationships to Other Models;
- a model showing a class whose home is below it lists it under Exposed from Sub-Domains, or drops it
  when no relationship crosses that sub-domain's boundary.

Homes come from edps-hierarchy-validation's placement. A suggested home (a class defined more than once, or one
whose owner is decomposed) must be confirmed with --home, or with --accept-suggested. --master marks classes
as organization master data: they move to the organization's domain-model.md in the orgModel folder (created
when missing), with `Organization` as owner, and every process draws them by name. Actors and
other classes outside the rule are left as they are. Running it again on a placed process changes nothing.
"""
import argparse
import difflib
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "edps-hierarchy-validation" / "scripts"))
from build_metadata import (MASTER_OWNER, ORGANIZATION_DOMAIN_MODEL, REF, REF_COLUMN, markdown_tables,  # noqa: E402
                            model_project, ref_parts, ref_projects, table_column as column)
from check_decomposition_coverage import analyse, inside  # noqa: E402

FENCE = re.compile(r"(```mermaid\n\s*classDiagram\s*\n)(.*?)(```)", re.S)
CLASS = re.compile(r"^\s*class\s+(\w+)(?:\s*:::\s*(\w+))?\s*(\{)?\s*(\})?\s*$")
REL = re.compile(r'^\s*(\w+)\s*(?:"[^"]*")?\s*(?:<\|--|<\|\.\.|\*--|o--|<--|<\.\.|--|\.\.)'
                 r'(?:\|>|>|\*|o(?=[\s"]))?\s*(?:"[^"]*")?\s*(\w+)\s*(?::\s*(.*))?$')
TABLE_HEADING = re.compile(r"entit|business class", re.I)
KEPT_COLUMNS = {"class", "owner", "defined"}  # entities-table columns the home decides, never merged
NOTE = re.compile(r"^- .* \(stated in \[[^\]]*\]\([^)]*\)\)\.\n", re.M)
ORG = "@organization"  # the organization's domain model, in the orgModel folder above the process
ORG_SKELETON = """# Organization — Domain Model

Organization master data: the classes that set up the organization's fundamental concepts. The Organization owns them,
and every process references them by name, at any level.

## Domain Class Diagram

```mermaid
classDiagram

    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

## Entities

| Class | What it is | Where it lives | Owner |
|---|---|---|---|
"""


def doc_path(proc, rel):
    if rel == ORG:
        return proc.parent / ORGANIZATION_DOMAIN_MODEL
    return proc / rel / "domain-model.md" if rel else proc / "domain-model.md"


def link(proc, frm, to):
    return Path(os.path.relpath(doc_path(proc, to), doc_path(proc, frm).parent)).as_posix()


def model_title(proc, rel):
    if rel == ORG:
        return "Organization"
    main = (proc / rel / "main.md") if rel else proc / "main.md"
    if main.is_file():
        for line in main.read_text(encoding="utf-8").splitlines():
            if line.startswith("# "):
                return line[2:].split(" — ")[0].strip()
    return rel or "process root"


def short(rel):
    return {"": "the process root", ORG: "the organization"}.get(rel, rel)


def member_key(line):
    if line.startswith("%%"):  # a comment is its own key
        return line
    return re.split(r"[:(\s]", line.lstrip("+-#~"), maxsplit=1)[0]


def plain(cell):
    return re.sub(r"[`*_]|\[|\]\([^)]*\)", "", cell).strip()


def words(text):
    return " ".join(re.findall(r"\w+", text.lower()))


def prose(text):
    """The words of a cell without its references."""
    return words(REF.sub("", text))


def covered(ref, project, refs):
    """True when one of refs, (reference, project) pairs, is this reference of this project, or a range of the
    same series and project holding it."""
    s, a, b = ref_parts(ref)[1:]
    for other, q in refs:
        t, c, d = ref_parts(other)[1:]
        if (project, s) != (q, t):
            continue
        if (a, b) == (c, d):
            return True
        if all(isinstance(x, int) for x in (a, b, c, d)) and c <= a and b <= d:
            return True
    return False


def merge_cell(values, projects=None):
    """One entities-table cell from the copies' values, the home's first: (text, values it could not merge,
    references whose project is unknown). A value another copy contains is replaced by that fuller value;
    references of every copy are kept, a range (R-010 to R-016) whole, and with the project that names it
    (PRJ-01 R-003).

    `projects` ({model: the project its Source Requirements name, or None}) is given for a column of references.
    A reference that names no project then belongs to its model's project, and when the cell would cite more
    than one project, each reference is written with its own; one whose project is unknown is returned."""
    values = [(rel, v.strip()) for rel, v in values if v and v.strip()]
    if not values:
        return "", [], []
    source = projects or {}
    rel0, text = values[0]
    for rel, v in values[1:]:
        if prose(text) in prose(v) and prose(text) != prose(v):  # v says more, not only more references
            rel0, text = rel, v
    kept = ref_projects(text, source.get(rel0))
    missing = []
    for rel, v in values:
        for ref, project, named in ref_projects(v, source.get(rel)):
            if not covered(ref, project, [(r, p) for r, p, _ in kept] + [(r, p) for r, p, _, _ in missing]):
                missing.append((ref, project, named, rel))
    unclear = []
    mixed = projects is not None and len({p for _, p, _ in kept} | {p for _, p, _, _ in missing}) > 1
    if mixed:  # every reference names its own project
        unnamed = [(ref, project) for ref, project, named in kept if not named]  # all of the home model's project
        if unnamed and unnamed[0][1]:  # the first names it; the rest of the list takes it from the first
            text = re.sub(rf"(?<![\w-]){re.escape(unnamed[0][0])}(?![\w-])", f"{unnamed[0][1]} {unnamed[0][0]}", text, count=1)
        elif unnamed:
            unclear += [(rel0, ref) for ref, _ in unnamed]
        unclear += [(rel, ref) for ref, project, named, rel in missing if not project and not ref_parts(ref)[0]]
    written = [f"{project} {ref}" if mixed and project and not ref_parts(ref)[0] else ref
               for ref, project, _, _ in missing]
    if written:
        text += (", " + ", ".join(written)) if not prose(text) else f" ({', '.join(written)})"
    differing = [(rel, v) for rel, v in values if prose(v) not in prose(text)]
    return text, differing, unclear


def row_cells(line):
    return [c.strip().replace("\x00", "|") for c in line.strip().strip("|").replace("\\|", "\x00").split("|")]


class Model:
    """One domain-model.md: its class diagram, entities table and notes."""

    def __init__(self, text):
        self.text = text
        self.classes, self.order, self.rels, self.raw = {}, [], [], {}
        m = FENCE.search(self.text)
        self.has_diagram = bool(m)
        self.block = m.group(2) if m else ""
        cur = None
        for line in self.block.splitlines():
            if cur:
                self.raw[cur].append(line)
                if line.strip() == "}":
                    cur = None
                elif line.strip():
                    self.classes[cur][1].append(line.strip())
                continue
            c = CLASS.match(line)
            r = REL.match(line)
            if c:
                self.classes.setdefault(c.group(1), [c.group(2), []])
                self.classes[c.group(1)][0] = self.classes[c.group(1)][0] or c.group(2)
                if c.group(1) not in self.order:
                    self.order.append(c.group(1))
                    self.raw[c.group(1)] = [line]
                cur = c.group(1) if c.group(3) and not c.group(4) and len(self.raw[c.group(1)]) == 1 else None
            elif r:
                self.rels.append({"a": r.group(1), "b": r.group(2), "label": (r.group(3) or "").strip(),
                                  "line": line.rstrip()})



def entities_table(text):
    """(header, rows, span) of a domain-model.md's entities table, span being its (start, end) in the text."""
    for heading, header, rows in markdown_tables(text):
        if TABLE_HEADING.search(heading) and header and header[0].strip().lower() == "class":
            m = re.search(r"## " + re.escape(heading.strip()) + r"\n\n(?:[^|\n].*\n\n)*((?:\|.*\n)+)", text)
            if m:
                return header, rows, m.span(1)
    return None, [], None


def plan(proc, homes_given=None, master_given=(), accept_suggested=False):
    """New text of every domain-model.md of the process, and the problems that block an apply."""
    findings, p = analyse(proc)
    homes, master = dict(p.homes), set(p.master) | set(master_given)
    problems = []
    org_path = doc_path(proc, ORG)
    for name, rel in (homes_given or {}).items():
        if rel not in p.models:
            problems.append(f"--home {name}={rel}: {rel!r} is not a model of this process")
        homes[name] = rel
    for name in master:
        if name not in homes and name not in p.master and name not in p.master_rows:
            problems.append(f"--master {name}: no model defines it")
        homes[name] = ORG
    for name in sorted(p.homes):
        suggested = p.defined_in[name] != [p.homes[name]]
        if suggested and name not in (homes_given or {}) and name not in master and not accept_suggested:
            problems.append(f"{name}: suggested home {short(p.homes[name])} (defined in "
                            f"{', '.join(short(r) for r in p.defined_in[name])}); confirm with --home {name}=<folder>")

    models = {rel: Model(doc_path(proc, rel).read_text(encoding="utf-8")) for rel in p.models if doc_path(proc, rel).is_file()}
    if org_path.is_file() or master:
        models[ORG] = Model(org_path.read_text(encoding="utf-8") if org_path.is_file() else ORG_SKELETON)
    # shared at every level: organization master data, and the classes the process root defines
    spanning = master | {c for c, h in homes.items() if h == ""}

    def meet(a, b):
        if a == b:
            return homes[a]
        if {a, b} <= master:
            return ORG
        ends = [homes[c] for c in (a, b) if c not in spanning] or [""]
        return max((m for m in models if m != ORG and all(inside(h, m) for h in ends)), key=len)

    # the merged definition and the table row of each class
    full, rows, manual_rows = {}, {}, []
    for name, home in homes.items():
        style, members = (models[home].classes.get(name) if home in models else None) or [None, []]
        members = list(members)
        for rel, mod in models.items():
            if rel != home and name in mod.classes:
                s, extra = mod.classes[name]
                style = style or s
                have = {member_key(x) for x in members}
                members += [x for x in extra if member_key(x) not in have]
        full[name] = (style or "entity", members)
    copies, labels = {}, {}  # labels: a column's heading as first written
    for rel in sorted(models, key=lambda r: (r != ORG, r != "", len(r))):
        header, trows, _ = entities_table(models[rel].text)
        for r in trows:
            name = plain(r[0])
            if name in homes:
                row = (rel, dict(zip([column(h) for h in header], r)))
                for h in header:
                    labels.setdefault(column(h), h.strip())
                copies.setdefault(name, []).insert(0 if rel == homes[name] else len(copies.get(name, [])), row)
    merged = {}  # the merged text of each class's cells, column by column

    def project_of(rel):
        return model_project(doc_path(proc, rel).parent)
    for name, cs in copies.items():
        rows[name] = cs[0][1]
        merged[name] = {}
        for col in dict.fromkeys(c for _, row in cs for c in row):
            if col in KEPT_COLUMNS:
                continue
            projects = {rel: project_of(rel) for rel, _ in cs} if col == REF_COLUMN else None
            merged[name][col], differing, unclear = merge_cell([(rel, row.get(col, "")) for rel, row in cs], projects)
            label = next((h for h in entities_table(models[cs[0][0]].text)[0] or [] if column(h) == col), labels[col])
            for rel, v in differing:
                manual_rows.append(f"{short(homes[name])}: {name}'s {label} differs in {short(rel)}: {v!r}; "
                                   f"kept {merged[name][col]!r}, merge the wording by hand")
            for rel, ref in unclear:
                manual_rows.append(f"{short(homes[name])}: {name}'s {label} cites {ref} from {short(rel)}, which names no "
                                   "project, beside references of another project; write its project by hand")

    # one statement per relationship
    groups = {}
    for rel, mod in models.items():
        for r in mod.rels:
            groups.setdefault((frozenset((r["a"], r["b"])), r["label"]), []).append(dict(r, model=rel))
    stated = {rel: [] for rel in models}
    for rs in groups.values():
        if not all(c in homes for c in (rs[0]["a"], rs[0]["b"])):
            for r in rs:
                stated[r["model"]].append(r)
            continue
        target = meet(rs[0]["a"], rs[0]["b"])
        best = max(rs, key=lambda r: (r["line"].count('"'), r["model"] == target, -rs.index(r)))
        stated[target].append(best)

    out, manual = {}, manual_rows
    for rel, mod in models.items():
        if not mod.has_diagram:
            continue
        drawn = list(mod.order) + sorted(c for c, h in homes.items() if h == rel and c not in mod.order)
        for r in stated[rel]:
            drawn += [n for n in (r["a"], r["b"]) if n not in drawn]
        exposed, shown, decl = {}, set(), {}
        for n in drawn:
            home = homes.get(n)
            if home not in (None, rel, ORG) and rel != ORG and inside(home, rel):
                branch = next(m for m in p.models if m != rel and inside(m, rel) and inside(home, m)
                              and "/" not in m[len(rel):].strip("/"))
                others = {r["b"] if r["a"] == n else r["a"] for r in stated[rel] if n in (r["a"], r["b"])}
                why = sorted(o for o in others if o in homes and o not in spanning and not inside(homes[o], branch))
                if not why and (rel, n) in p.participants:
                    manual.append(f"{short(rel)}: entity participant {n} has its home in {home}; move the participant "
                                  f"to {home} in the collaboration diagrams, or show who else uses it here")
                elif not why:
                    continue
                else:
                    exposed[n] = why
            shown.add(n)
            if home is None and n in mod.classes:  # outside the rule: as written
                decl[n] = mod.raw[n]
                continue
            style, members = full[n] if home == rel else ((mod.classes.get(n) or full.get(n) or [None])[0], [])
            style = style or "entity"
            if n in mod.classes and mod.classes[n][1] == members and (mod.classes[n][0] or "entity") == style:
                decl[n] = mod.raw[n]  # unchanged: keep its formatting
            elif members:
                decl[n] = [f"    class {n}:::{style} {{"] + [f"        {x}" for x in members] + ["    }"]
            else:
                decl[n] = [f"    class {n}:::{style}"]
        keep = {}
        for r in stated[rel]:
            if r["model"] == rel:
                keep[r["line"]] = keep.get(r["line"], 0) + 1
        lines, cur, emitted = [], False, set()
        for line in mod.block.splitlines():
            if cur:
                cur = line.strip() != "}"
                continue
            c, r = CLASS.match(line), REL.match(line)
            if c:
                n = c.group(1)
                cur = bool(c.group(3) and not c.group(4))
                if n in shown and n not in emitted:
                    lines += decl[n]
                    emitted.add(n)
            elif r:
                if keep.get(line.rstrip(), 0) > 0:
                    keep[line.rstrip()] -= 1
                    lines.append(line)
            else:
                lines.append(line)
        extra = [x for n in drawn if n in shown and n not in emitted for x in decl[n]]
        extra += [r["line"] for r in stated[rel] if r["model"] != rel and r["a"] in shown and r["b"] in shown]
        if extra:
            at = next((i for i, x in enumerate(lines) if x.strip().startswith("classDef")), len(lines))
            while at > 0 and not lines[at - 1].strip():
                at -= 1
            lines[at:at] = extra + ([""] if at < len(lines) and lines[at].strip() else [])
        block = re.sub(r"\n{3,}", "\n\n", "\n".join(lines).strip("\n") + "\n")
        text = FENCE.sub(lambda x: x.group(1) + block + x.group(3), mod.text, count=1)

        # entities table: the classes homed here
        header, _, span = entities_table(text)
        if header is not None:
            cols = [column(h) for h in header]
            body = text[span[0]:span[1]].splitlines(True)
            # text of another copy with no column here: references get a column, anything else is reported
            for n in sorted(c for c, h in homes.items() if h == rel):
                for col, value in merged.get(n, {}).items():
                    if not value or col in cols:
                        continue
                    if col == REF_COLUMN:
                        body[0] = body[0].rstrip() + f" {labels[col]} |\n"
                        body[1] = body[1].rstrip() + "---|\n"
                        cols.append(col)
                        continue
                    for where, row in copies[n]:
                        if row.get(col, "").strip():
                            manual.append(f"{short(rel)}: {n}'s {labels[col]} in {short(where)} has no column in its "
                                          f"home's table: {row[col].strip()!r}; add it by hand")
            keep = body[:2]
            for line in body[2:]:
                cells = row_cells(line)
                n = plain(cells[0])
                if homes.get(n, rel) != rel:
                    continue
                new = [merged.get(n, {}).get(c, cell) if c not in KEPT_COLUMNS and c in merged.get(n, {}) else cell
                       for c, cell in zip(cols, cells + [""] * (len(cols) - len(cells)))]
                if len(cells) < len(cols) or new != cells[:len(cols)]:
                    line = "| " + " | ".join(x.replace("|", "\\|") for x in new) + " |\n"
                keep.append(line)
            listed = {plain(row_cells(line)[0]) for line in keep[2:]}
            here = {k.split(".")[-1] for k, node in p.nodes.items()
                    if node.get("source_diagram") == (f"{rel}/collaboration.md" if rel else "collaboration.md")}
            for n in sorted(c for c, h in homes.items() if h == rel and c not in listed):
                src = rows.get(n, {})
                cells = [n] + [merged.get(n, {}).get(c) or src.get(c, "here" if c == "defined" else "") for c in cols[1:]]
                owner = re.sub(r"[`*_]|\[|\]\([^)]*\)", "", src.get("owner", "")).strip()
                if "owner" in cols and n not in master and owner not in here:
                    manual.append(f"{short(rel)}: {n} moved here; its owner {owner or '(none)'} is not a participant "
                                  "of this model, so set its Owner cell")
                keep.append("| " + " | ".join(cells) + " |\n")
            text = text[:span[0]] + "".join(keep) + text[span[1]:]
            if "owner" in cols:
                oc = cols.index("owner")
                for n in master:
                    if homes.get(n) == rel == ORG:
                        text = re.sub(rf"^(\|\s*{re.escape(n)}\s*\|(?:[^|\n]*\|){{{oc - 1}}})\s*[^|\n]*?\s*\|",
                                      rf"\1 {MASTER_OWNER} |", text, count=1, flags=re.M)

        # tables of the replaced carry-down rule, and the exposed table, rebuilt
        text = re.sub(r"## Carry-Down Exclusions\n(?:(?!## ).*\n)*", "", text)
        text = re.sub(r"## Exposed from Sub-Domains\n(?:(?!## ).*\n)*", "", text)
        if exposed:
            table = ("## Exposed from Sub-Domains\n\nClasses defined in a sub-domain, shown here because a relationship "
                     "crosses that sub-domain's boundary.\n\n| Class | Home | Exposed because |\n|---|---|---|\n" +
                     "".join(f"| {n} | [{model_title(proc, homes[n])}]({link(proc, rel, homes[n])}) | "
                             f"Relates to {' and '.join(why)} |\n" for n, why in sorted(exposed.items())) + "\n")
            m = re.search(r"## (?:Entities|Business Classes)[^\n]*\n(?:(?!## ).*\n)*", text)
            at = m.end() if m else next((text.index(h) for h in ("## Participant Summary", "## Relationships",
                                                                 "## Business Rules") if h in text), len(text))
            text = text[:at] + table + text[at:]

        # relationships stated elsewhere
        mine = {c for c, h in homes.items() if h == rel}
        elsewhere = [(r, where) for where, rs in stated.items() if where != rel for r in rs
                     if r["a"] in homes and r["b"] in homes and {r["a"], r["b"]} & mine and not {r["a"], r["b"]} & spanning]

        def current(note):
            """A 'stated in' note is kept, as worded, while it still names a relationship stated there."""
            return any(r["a"] in note and r["b"] in note and f"]({link(proc, rel, where)})" in note for r, where in elsewhere)
        text = NOTE.sub(lambda m: m.group(0) if current(m.group(0)) else "", text)
        notes = []
        sect = re.search(r"## Relationships to Other Models\n\n((?:- .*\n)*)", text)
        existing = sect.group(1) if sect else ""
        for r, where in sorted(elsewhere, key=lambda x: (x[1], x[0]["a"], x[0]["b"])):
            if any(r["a"] in line and r["b"] in line for line in existing.splitlines() + notes):
                continue
            notes.append(f"- {r['a']} **{r['label'] or 'relates to'}** {r['b']} "
                         f"(stated in [{short(where) if where else 'the process root'}]({link(proc, rel, where)})).")
        if notes:
            add = "".join(n + "\n" for n in notes)
            if sect:
                text = text[:sect.end()] + add + text[sect.end():]
            else:
                at = text.index("## Business Rules") if "## Business Rules" in text else len(text)
                text = text[:at].rstrip("\n") + "\n\n## Relationships to Other Models\n\n" + add + "\n" + text[at:]
        text = re.sub(r"\n{3,}", "\n\n", text)
        if text != mod.text:
            out[rel] = text
    move_lifecycles(models, out, homes)
    return out, problems, homes, master, manual


def lifecycle_blocks(text):
    """[(class, start, end)] of each `### <Class>` block of the text's Lifecycles section, and the section's end;
    ([], None) without a section. A `Without a lifecycle` table is listed by its rows' classes."""
    sect = re.search(r"^## Lifecycles[ \t]*\n", text, re.M)
    if not sect:
        return [], None
    nxt = re.search(r"^## ", text[sect.end():], re.M)
    end = sect.end() + nxt.start() if nxt else len(text)
    heads = [m for m in re.finditer(r"^### (.+?)[ \t]*$", text[:end], re.M) if m.start() >= sect.end()]
    blocks = []
    for k, m in enumerate(heads):
        stop = heads[k + 1].start() if k + 1 < len(heads) else end
        if m.group(1).strip() == "Without a lifecycle":
            for row in re.finditer(r"^\|\s*`?(\w+)`?\s*\|.*\n", text[m.start():stop], re.M):
                if row.group(1) not in ("Class",):
                    blocks.append((row.group(1), m.start() + row.start(), m.start() + row.end(), "row"))
        else:
            blocks.append((m.group(1).strip().strip("`"), m.start(), stop, "block"))
    return blocks, end


def add_lifecycle(text, piece, kind):
    """The text with a lifecycle block (or a Without-a-lifecycle row) added to its Lifecycles section, which is
    created after the Entities section (and Exposed from Sub-Domains), or before Business Rules, or at the end."""
    if lifecycle_blocks(text)[1] is None:
        at = len(text)
        ent = re.search(r"^## Entities[ \t]*\n", text, re.M)
        nxt = re.search(r"^## (?!Exposed from Sub-Domains)", text[ent.end():], re.M) if ent else None
        if nxt:
            at = ent.end() + nxt.start()
        elif not ent and "## Business Rules" in text:
            at = text.index("## Business Rules")
        rest = text[at:].lstrip("\n")
        text = text[:at].rstrip("\n") + "\n\n## Lifecycles\n\n" + ("\n" + rest if rest else "")
    if kind == "row":
        rows = [b for b in lifecycle_blocks(text)[0] if b[3] == "row"]
        if rows:
            return text[:rows[-1][2]] + piece + text[rows[-1][2]:]
        piece = "### Without a lifecycle\n\n| Class | Reason |\n|---|---|\n" + piece
    at = lifecycle_blocks(text)[1]
    before, after = text[:at].rstrip("\n") + "\n\n" + piece.rstrip("\n") + "\n", text[at:].lstrip("\n")
    return before + ("\n" + after if after else "")


def drop_empty_section(text):
    """The text without a Without-a-lifecycle table, or a Lifecycles section, that holds nothing any more."""
    text = re.sub(r"^### Without a lifecycle[ \t]*\n\n\|[^\n]*\|\n\|[-| :]+\|\n(?!\|)\n*", "", text, flags=re.M)
    blocks, end = lifecycle_blocks(text)
    sect = re.search(r"^## Lifecycles[ \t]*\n", text, re.M)
    if sect and not blocks and not text[sect.end():end].strip():
        rest = text[end:].lstrip("\n")
        return text[:sect.start()] + rest if rest else text[:sect.start()].rstrip("\n") + "\n"
    return text


def move_lifecycles(models, out, homes):
    """Move each class's lifecycle (and its Without-a-lifecycle row) to the class's home, in `out`."""
    moving = []
    for rel in list(models):
        text = out.get(rel, models[rel].text)
        blocks, _ = lifecycle_blocks(text)
        for cls, start, stop, kind in sorted(blocks, key=lambda b: -b[1]):
            home = homes.get(cls)
            if home is not None and home != rel and home in models:
                moving.append((home, text[start:stop], kind))
                text = text[:start] + text[stop:]
        if blocks and text != out.get(rel, models[rel].text):
            out[rel] = drop_empty_section(re.sub(r"\n{3,}", "\n\n", text))
    for home, piece, kind in reversed(moving):
        out[home] = add_lifecycle(out.get(home, models[home].text), piece, kind)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("folder", help="orgModel process folder")
    ap.add_argument("--apply", action="store_true", help="write the changes")
    ap.add_argument("--home", action="append", default=[], metavar="CLASS=FOLDER",
                    help="confirm or set a class's home ('' or root for the process root)")
    ap.add_argument("--master", default="", help="comma-separated classes to make organization master data")
    ap.add_argument("--accept-suggested", action="store_true", help="accept every suggested home")
    ap.add_argument("--diff", action="store_true", help="print a unified diff of each change")
    args = ap.parse_args(argv)
    proc = Path(args.folder)
    homes = {}
    for item in args.home:
        name, _, rel = item.partition("=")
        homes[name.strip()] = "" if rel.strip() in ("", "root") else rel.strip().strip("/")
    master = [c.strip() for c in args.master.split(",") if c.strip()]
    out, problems, final, master, manual = plan(proc, homes, master, args.accept_suggested)
    for rel in sorted({h for h in final.values()}, key=lambda r: (len(r), r)):
        names = sorted(c for c, h in final.items() if h == rel)
        print(f"  {short(rel)}: " + ", ".join(c + ("^" if c in master else "") for c in names))
    for rel, text in sorted(out.items()):
        path = doc_path(proc, rel)
        print(f"CHANGE {path}")
        if args.diff:
            old = path.read_text(encoding="utf-8") if path.is_file() else ""  # a new organization domain model
            sys.stdout.writelines(difflib.unified_diff(old.splitlines(True),
                                                       text.splitlines(True), str(path), str(path)))
    for problem in problems:
        print(f"NEEDS  {problem}")
    for item in manual:
        print(f"MANUAL {item}")
    if not out:
        print("No change: every class is placed.")
    if args.apply:
        if problems:
            print("Nothing written: confirm the homes above first.")
            return 1
        for rel, text in out.items():
            doc_path(proc, rel).write_text(text, encoding="utf-8")
        print(f"Wrote {len(out)} file(s). Refresh the metadata and run check_decomposition_coverage.py.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
