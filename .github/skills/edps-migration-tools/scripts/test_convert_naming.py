"""Tests for convert_naming.py: converting old-named model trees to index-only folders.

The reference tree is built the way edps-hierarchy-management builds a new project (index-only
folders, numbered headings, Decomposition comments, metadata and indexes from the builder).
The old-named fixture is the same tree written the way earlier skill versions wrote it.
Converting the fixture must give back the reference tree.
"""
import json
import os
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "edps-hierarchy-management" / "scripts"))
import build_metadata as bm  # noqa: E402
from convert_naming import LINK, Converter, main  # noqa: E402

ROOT_DIAGRAM = """# 01 - Order Process — Collaboration

```mermaid
sequenceDiagram
    %% Stereotypes: Customer=actor | Web=boundary, Orders=control, Catalog=entity
    participant Customer as "Customer"
    box "Online Store"
        participant Web as "Web Shop"
        participant Orders as "Order Handling"
        %% Decomposition: Orders → 01/collaboration.md
        participant Catalog as "Product Catalog"
    end
    Customer->>Web: Browse
    Web->>Orders: Place order
```

Orders is decomposed into [Order Handling Boundary](01/collaboration.md).
"""

CHILD_DIAGRAM = """```mermaid
sequenceDiagram
    %% Stereotypes: Web=actor | OrderApi=boundary, Pricing=control, OrderRecord=entity
    participant Web as "Web Shop"
    box "Order Intake"
        participant OrderApi as "Order API"
        participant Pricing as "Pricing Engine"
        %% Decomposition: Pricing → 01/collaboration.md
        participant OrderRecord as "Order Record"
    end
    Web->>OrderApi: Submit
    OrderApi->>Pricing: Price
    Pricing->>OrderRecord: Save
```
"""

GRANDCHILD_DIAGRAM = """```mermaid
sequenceDiagram
    participant OrderApi@{ "type": "actor", "label": "Order API" }
    box Price Rules
        participant RuleSet@{ "type": "entity", "label": "Rule Set" }
        participant Calc@{ "type": "control", "label": "Calculator" }
    end
    OrderApi->>Calc: Calculate
```
"""

PROCESS_MAIN = """<!-- Identifier: I-01 -->

# 01 - Order Process

## Sub-Processes

| Sub-Process | Collaboration |
|---|---|
| [01 - Order Handling Boundary](01/main.md) | [diagram](01/collaboration.md) |

See also the [missing appendix](appendix.md) and [vocabulary](vocabulary.md#terms).
"""

CHILD_MAIN = """# 01 - Order Handling Boundary

**Parent Process**: [01 - Order Process](../main.md)

## System Boundary

- **Boundary ID**: `BND-01-Orders`
- **Hierarchy Path**: `01`

## Sub-Processes

| [01 - Pricing Engine Boundary](01/main.md) | [model](01/domain-model.md) |
"""

GRANDCHILD_MAIN = """# 01 - Pricing Engine Boundary

**Breadcrumb**: [Order Process](../../main.md) › [Order Handling Boundary](../main.md) › Pricing Engine Boundary

## System Boundary

- **Hierarchy Path**: `01/01`
"""

USE_CASE_JSON = json.dumps({"use_cases": [{"use_case_id": "UC-001", "name": "Place Order",
                                          "script_ref": "use-case-scripts/UC-001.md"}]}, indent=2) + "\n"
USE_CASE_MD = """# Use-Case Model

### Place Order *(UC-001)*
**Script**: [use-case-scripts/UC-001.md](use-case-scripts/UC-001.md)
"""
SCRIPTS_MAIN = "# Use-Case Scripts\n\n| [UC-001.md](UC-001.md) | Place Order |\n"
SCRIPT = "# Use Case Script — Place Order (UC-001)\n\nModel: [use-case model](../use-case-model.md); file `UC-001.md`.\n"

LOG = "[2026-12-10T00:00:00Z] CREATED  01/\n  Decomposed: Pricing\n"

OLD_NAMES = {"01": "01 - Order Process", "01/01": "01-OrderHandlingBoundary", "01/01/01": "01-PricingEngineBoundary"}


def build_reference(repo):
    """The tree as edps-hierarchy-management writes it for a new project."""
    (repo / ".git").mkdir(parents=True)
    org = repo / "OrgDocument" / "orgModel"
    proc, child = org / "01", org / "01" / "01"
    grandchild = child / "01"
    grandchild.mkdir(parents=True)
    (proc / "test-cases").mkdir()
    (child / "use-case-scripts").mkdir()
    (proc / "test-cases" / "main.md").write_text("# Test Cases\n\n[Process](../main.md)\n", encoding="utf-8")
    files = {proc / "main.md": PROCESS_MAIN, proc / "collaboration.md": ROOT_DIAGRAM,
             proc / "vocabulary.md": "# Vocabulary\n\n## Terms\n",
             child / "main.md": CHILD_MAIN, child / "collaboration.md": CHILD_DIAGRAM,
             child / "folder-creation.log": LOG, child / "domain-model.md": "# Domain\n",
             child / "use-case-model.json": USE_CASE_JSON, child / "use-case-model.md": USE_CASE_MD,
             child / "use-case-scripts" / "main.md": SCRIPTS_MAIN,
             child / "use-case-scripts" / "UC-001.md": SCRIPT,
             grandchild / "main.md": GRANDCHILD_MAIN, grandchild / "collaboration.md": GRANDCHILD_DIAGRAM,
             grandchild / "domain-model.md": "# Domain\n"}
    for path, text in files.items():
        path.write_text(text, encoding="utf-8")
    bm.refresh(proc, now="2026-12-10T00:00:00Z")
    bm.write_index(org)
    project = repo / "OrgDocument" / "projects" / "05 - Order Project"
    project.mkdir(parents=True)
    (project / "notes.md").write_text(
        "See [01-OrderHandlingBoundary](../../orgModel/01/01/main.md) and "
        "[the process](<../../orgModel/01/main.md>). "
        "Script: [UC-001-place-order.md](../../orgModel/01/01/use-case-scripts/UC-001.md)\n", encoding="utf-8")
    (project / "project-metadata.json").write_text(
        json.dumps({"project_id": "PRJ-05", "linked_orgmodel": "OrgDocument/orgModel/01"}, indent=2) + "\n",
        encoding="utf-8")
    return org


def make_old(reference_repo, repo):
    """The same tree written the way earlier skill versions wrote it."""
    shutil.copytree(reference_repo, repo)
    org = repo / "OrgDocument" / "orgModel"
    proc = org / "01"

    def edit(path, *pairs):
        text = path.read_text(encoding="utf-8")
        for a, b in pairs:
            assert a in text, (path, a)
            text = text.replace(a, b)
        path.write_text(text, encoding="utf-8")

    edit(proc / "main.md", ("[01 - Order Handling Boundary](01/main.md) | [diagram](01/collaboration.md)",
                            "[01-OrderHandlingBoundary](01-OrderHandlingBoundary/main.md) | "
                            "[diagram](01-OrderHandlingBoundary/collaboration.md)"))
    edit(proc / "collaboration.md",
         ("%% Decomposition: Orders → 01/collaboration.md", "%% decomposed: Orders → 01-OrderHandlingBoundary/collaboration.md"),
         ("(01/collaboration.md)", "(01-OrderHandlingBoundary/collaboration.md)"))
    edit(proc / "01" / "main.md", ("# 01 - Order Handling Boundary", "# Order Handling Boundary"),
         ("`01`\n", "`01-OrderHandlingBoundary`\n"),
         ("[01 - Pricing Engine Boundary](01/main.md) | [model](01/domain-model.md)",
          "[01-PricingEngineBoundary](01-PricingEngineBoundary/main.md) | [model](01-PricingEngineBoundary/domain-model.md)"))
    edit(proc / "01" / "collaboration.md", ("        %% Decomposition: Pricing → 01/collaboration.md\n", ""))
    child = proc / "01"
    for name in ("use-case-model.json", "use-case-model.md", "use-case-scripts/main.md", "use-case-scripts/UC-001.md"):
        edit(child / name, ("UC-001.md", "UC-001-place-order.md"))
    (child / "use-case-scripts" / "UC-001.md").rename(child / "use-case-scripts" / "UC-001-place-order.md")
    edit(proc / "01" / "folder-creation.log", ("CREATED  01/", "CREATED  01-PricingEngineBoundary/"))
    edit(proc / "01" / "01" / "main.md", ("# 01 - Pricing Engine Boundary", "# Pricing Engine Boundary"),
         ("`01/01`", "`01-OrderHandlingBoundary/01-PricingEngineBoundary`"))
    meta = proc / bm.METADATA_FILE
    edit(meta, ('"folder": "01/01"', '"folder": "01-OrderHandlingBoundary/01-PricingEngineBoundary"'),
         ('"decomposition_link": "01/01/collaboration.md"',
          '"decomposition_link": "01-OrderHandlingBoundary/01-PricingEngineBoundary/collaboration.md"'),
         ('"01/01/collaboration.md"', '"01-OrderHandlingBoundary/01-PricingEngineBoundary/collaboration.md"'),
         ('"folder": "01"', '"folder": "01-OrderHandlingBoundary"'),
         ('"decomposition_link": "01/collaboration.md"', '"decomposition_link": "01-OrderHandlingBoundary/collaboration.md"'),
         ('"01/collaboration.md"', '"01-OrderHandlingBoundary/collaboration.md"'))
    (proc / bm.INDEX_MD).write_text("# Process Hierarchy Index\n\n| [Order Handling](01-OrderHandlingBoundary/main.md) |\n",
                                    encoding="utf-8")
    edit(org / bm.INDEX_FILE, ('"folder": "01"', '"folder": "01 - Order Process"'),
         ('"metadata": "01/hierarchy-metadata.json"', '"metadata": "01 - Order Process/hierarchy-metadata.json"'))
    (org / bm.INDEX_MD).unlink()  # earlier versions wrote no orgModel-level index.md
    project = repo / "OrgDocument" / "projects" / "05 - Order Project"
    edit(project / "notes.md", ("../../orgModel/01/01/main.md",
                                "../../orgModel/01%20-%20Order%20Process/01-OrderHandlingBoundary/main.md"),
         ("../../orgModel/01/01/use-case-scripts/UC-001.md",
          "../../orgModel/01%20-%20Order%20Process/01-OrderHandlingBoundary/use-case-scripts/UC-001-place-order.md"),
         ("<../../orgModel/01/main.md>", "<../../orgModel/01 - Order Process/main.md>"))
    edit(project / "project-metadata.json", ('"OrgDocument/orgModel/01"', '"OrgDocument/orgModel/01 - Order Process"'))
    (proc / "01" / "01").rename(proc / "01" / OLD_NAMES["01/01/01"])
    (proc / "01").rename(proc / OLD_NAMES["01/01"])
    proc.rename(org / OLD_NAMES["01"])
    return org


def snapshot(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in sorted(root.rglob("*"))
            if p.is_file() and ".git" not in p.parts}


def normalised(rel, data):
    """File content with the timestamps that differ between runs removed."""
    text = data.decode("utf-8")
    name = Path(rel).name
    if name == bm.METADATA_FILE:
        return json.dumps(bm.comparable(json.loads(text)), sort_keys=True)
    if name == bm.INDEX_FILE:
        doc = json.loads(text)
        for p in doc["processes"]:
            p.pop("last_updated", None)
        return json.dumps(doc, sort_keys=True)
    if name == bm.INDEX_MD:
        return re.sub(r"\*\*Metadata Last Updated\*\*:.*", "", text)
    return text


class ConvertTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.ref_repo = Path(tmp.name) / "reference"
        self.ref_org = build_reference(self.ref_repo)
        self.repo = Path(tmp.name) / "old"
        self.org = make_old(self.ref_repo, self.repo)
        self.projects = self.repo / "OrgDocument" / "projects"

    def convert(self):
        conv = Converter(self.org, [self.projects]).plan()
        self.assertEqual(conv.problems, [])
        return conv, conv.apply()

    def test_fixture_uses_the_old_names(self):
        proc = self.org / OLD_NAMES["01"]
        self.assertTrue((proc / OLD_NAMES["01/01"] / OLD_NAMES["01/01/01"] / "main.md").is_file())
        self.assertEqual(bm.refresh(proc)[0], "old-naming")

    def test_preview_lists_every_change_and_writes_nothing(self):
        before = snapshot(self.repo)
        conv = Converter(self.org, [self.projects]).plan()
        self.assertEqual(snapshot(self.repo), before)
        kinds = [c[0] for c in conv.changes]
        self.assertEqual(kinds.count("rename"), 3)
        self.assertEqual(kinds.count("heading"), 2)
        self.assertEqual(kinds.count("decomposition"), 2)  # one rewritten, one added
        self.assertEqual(kinds.count("hierarchy path"), 2)
        self.assertEqual(kinds.count("script rename"), 1)
        self.assertIn(("json path", "OrgDocument/orgModel/01 - Order Process/01-OrderHandlingBoundary/use-case-model.json",
                       "use-case-scripts/UC-001-place-order.md → use-case-scripts/UC-001.md"), conv.changes)
        links = [d for k, loc, d in conv.changes if k == "link"]
        self.assertIn("../../orgModel/01%20-%20Order%20Process/01-OrderHandlingBoundary/main.md → "
                      "../../orgModel/01/01/main.md", links)
        self.assertIn("<../../orgModel/01 - Order Process/main.md> → <../../orgModel/01/main.md>", links)
        report = conv.report(applied=False)
        self.assertIn("preview (nothing was written)", report)
        with self.subTest("command line"):
            from contextlib import redirect_stdout
            import io
            with redirect_stdout(io.StringIO()):
                self.assertEqual(main([str(self.org), "--fix-links-in", str(self.projects)]), 0)
            self.assertEqual(snapshot(self.repo), before)

    def test_apply_gives_the_tree_hierarchy_management_builds(self):
        _, failures = self.convert()
        self.assertEqual(failures, [])
        got, want = snapshot(self.org), snapshot(self.ref_org)
        self.assertEqual(sorted(got), sorted(want))
        for rel in want:
            with self.subTest(file=rel):
                self.assertEqual(normalised(rel, got[rel]), normalised(rel, want[rel]))

    def test_no_information_is_lost(self):
        names_before = {"01": "Order Process", "01/01": "Order Handling Boundary", "01/01/01": "Pricing Engine Boundary"}
        _, failures = self.convert()
        self.assertEqual(failures, [])
        for path, name in names_before.items():
            self.assertEqual(bm.heading_name(self.org / path / "main.md"), name)
        meta = json.loads((self.org / "01" / bm.METADATA_FILE).read_text(encoding="utf-8"))
        self.assertEqual(meta["root_process"]["name"], "Order Process")
        self.assertEqual({k: n["folder"] for k, n in meta["nodes"].items() if n.get("folder")},
                         {"Orders": "01", "Pricing": "01/01"})
        # every relative link in the converted repository resolves, except the one that was broken before (links to the
        # Model navigation pages resolve once edps-model-navigation has built them)
        broken = []
        for md in self.repo.rglob("*.md"):
            for m in LINK.finditer(md.read_text(encoding="utf-8")):
                target = m.group(3).strip("<>").partition("#")[0]
                if target and not re.match(r"^[a-z]+:", target) and "Model%20navigation/" not in target:
                    from urllib.parse import unquote
                    if not (md.parent / unquote(target)).exists():
                        broken.append(f"{md.relative_to(self.repo)}: {target}")
        self.assertEqual(broken, ["OrgDocument/orgModel/01/main.md: appendix.md"])
        project = self.projects / "05 - Order Project"
        self.assertEqual(json.loads((project / "project-metadata.json").read_text())["linked_orgmodel"],
                         "OrgDocument/orgModel/01")
        # records of finished work keep their wording; only the target changes
        self.assertIn("[01-OrderHandlingBoundary](../../orgModel/01/01/main.md)", (project / "notes.md").read_text())
        self.assertIn("[UC-001-place-order.md](../../orgModel/01/01/use-case-scripts/UC-001.md)",
                      (project / "notes.md").read_text())

    def test_apply_twice_changes_nothing(self):
        self.convert()
        before = snapshot(self.repo)
        again = Converter(self.org, [self.projects]).plan()
        self.assertEqual((again.change_count, again.problems), (0, []))
        self.assertEqual(again.apply(), [])
        self.assertEqual(snapshot(self.repo), before)

    def test_single_process_folder_can_be_converted(self):
        conv = Converter(self.org / OLD_NAMES["01"], [self.projects]).plan()
        self.assertEqual(conv.problems, [])
        self.assertEqual(conv.apply(), [])
        self.assertTrue((self.org / "01" / "01" / "01" / "main.md").is_file())
        index = json.loads((self.org / bm.INDEX_FILE).read_text(encoding="utf-8"))
        self.assertEqual(index["processes"][0]["folder"], "01")

    def test_clash_blocks_the_run(self):
        (self.org / "01 - Second Process").mkdir()
        (self.org / "01 - Second Process" / "collaboration.md").write_text("x\n", encoding="utf-8")
        before = snapshot(self.repo)
        conv = Converter(self.org).plan()
        self.assertTrue(any(p.startswith("clash:") for p in conv.problems))
        from contextlib import redirect_stdout
        import io
        with redirect_stdout(io.StringIO()):
            self.assertEqual(main([str(self.org), "--apply"]), 1)
        self.assertEqual(snapshot(self.repo), before)

    def test_two_scripts_with_one_number_block_the_run(self):
        scripts = self.org / OLD_NAMES["01"] / OLD_NAMES["01/01"] / "use-case-scripts"
        (scripts / "UC-001-cancel-order.md").write_text("# Cancel\n", encoding="utf-8")
        conv = Converter(self.org).plan()
        self.assertEqual(len(conv.problems), 1)
        self.assertIn("UC-001-cancel-order.md", conv.problems[0])
        self.assertIn("would all become UC-001.md", conv.problems[0])

    def test_scripts_in_an_index_only_tree_are_renamed(self):
        self.convert()
        scripts = self.org / "01" / "01" / "use-case-scripts"
        (scripts / "UC-001.md").rename(scripts / "UC-001-place-order.md")
        conv = Converter(self.org).plan()
        self.assertEqual(conv.problems, [])
        self.assertEqual([c[0] for c in conv.changes if c[0] != "warning"].count("script rename"), 1)
        self.assertEqual(conv.apply(), [])
        self.assertEqual(sorted(p.name for p in scripts.iterdir()), ["UC-001.md", "main.md"])

    def test_sub_model_without_a_participant_blocks_the_run(self):
        child = self.org / OLD_NAMES["01"] / OLD_NAMES["01/01"]
        (child / "folder-creation.log").unlink()
        meta = self.org / OLD_NAMES["01"] / bm.METADATA_FILE
        doc = json.loads(meta.read_text(encoding="utf-8"))
        doc["nodes"]["Pricing"]["folder"] = None
        meta.write_text(json.dumps(doc), encoding="utf-8")
        conv = Converter(self.org).plan()
        self.assertEqual(len(conv.problems), 1)
        self.assertIn("cannot link", conv.problems[0])
        self.assertIn("01-PricingEngineBoundary", conv.problems[0])

    def test_name_from_folder_when_there_is_no_heading_or_metadata(self):
        grandchild = self.org / OLD_NAMES["01"] / OLD_NAMES["01/01"] / OLD_NAMES["01/01/01"]
        (grandchild / "main.md").write_text("Some text without a heading.\n", encoding="utf-8")
        meta = self.org / OLD_NAMES["01"] / bm.METADATA_FILE
        doc = json.loads(meta.read_text(encoding="utf-8"))
        doc["nodes"]["Pricing"]["label"] = ""
        meta.write_text(json.dumps(doc), encoding="utf-8")
        conv, failures = self.convert()
        self.assertEqual(failures, [])
        self.assertTrue((self.org / "01/01/01/main.md").read_text().startswith("# 01 - Pricing Engine Boundary\n"))


if __name__ == "__main__":
    unittest.main()
