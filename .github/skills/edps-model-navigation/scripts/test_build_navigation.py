"""Tests for build_navigation.py: what a change rewrites in the Model navigation folder.

Builds the two-process orgModel of edps-org-model-map's level tests in a temporary folder; nothing depends on this
repository's orgModel.
"""
import contextlib
import io
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_navigation as bn  # noqa: E402
from test_level_data import build_metadata, make_level_orgmodel  # noqa: E402


class BuildTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.org = make_level_orgmodel(self.tmp.name)
        self.nav = Path(self.tmp.name) / "OrgDocument" / "Model navigation"

    def tearDown(self):
        self.tmp.cleanup()

    def run_build(self, **kw):
        with contextlib.redirect_stderr(io.StringIO()):
            report = bn.build(self.org, self.nav, log=lambda line: None, **kw)
        self.assertEqual(report["problems"], [])
        return report

    def edit(self, rel, old, new):
        path = self.org / rel
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new), encoding="utf-8")

    def refresh(self):
        with contextlib.redirect_stdout(io.StringIO()):
            build_metadata.refresh(self.org / "01")
            build_metadata.write_index(self.org)

    def level(self, folder):
        text = (self.nav / folder / bn.LEVEL_FILE if folder else self.nav / bn.LEVEL_FILE).read_text(encoding="utf-8")
        return json.loads(text.split("] = ", 1)[1].rstrip().rstrip(";"))

    def test_first_build_writes_every_level_and_the_shared_files(self):
        report = self.run_build()
        levels = sorted(w.rsplit("/", 1)[0] if "/" in w else "" for w in report["written"] if w.endswith(bn.LEVEL_FILE))
        self.assertEqual(levels, ["", "01", "01/01", "01/01/01", "02"])
        self.assertIn("shared/model-index.js", report["written"])
        self.assertIn(bn.STATE_FILE, report["written"])
        self.assertEqual(self.level("01/01")["map"]["folder"], "01/01")
        self.assertEqual(self.level("01/01")["scene"]["scene"]["id"], "01/01")
        self.assertIsNone(self.level("")["scene"]["scene"])

    def test_second_build_reads_and_writes_nothing(self):
        self.run_build()
        report = self.run_build()
        self.assertEqual((report["written"], report["removed"], report["read"]), ([], [], []))
        self.assertEqual(report["skipped"], ["01", "02"])

    def test_change_in_a_leaf_model_rewrites_only_that_level(self):
        self.run_build()
        self.edit("01/01/01/collaboration.md", "OrderApi->>Calc: Calculate", "OrderApi->>Calc: Calculate the price")
        report = self.run_build()
        self.assertEqual(sorted(report["written"]), ["01/01/01/level-data.js", bn.STATE_FILE])
        self.assertEqual(report["read"], ["01"])  # the other process is not read
        self.assertEqual(report["skipped"], ["02"])

    def test_incremental_build_ends_as_a_full_build_would(self):
        self.run_build()
        # master data with entities in both processes: Invoice (01) is recorded in a Ledger (02)
        (self.org / "domain-model.md").write_text("# Organization\n\n```mermaid\nclassDiagram\n    class Invoice\n    class Ledger\n"
                                                  "    Invoice --> Ledger : recorded in\n```\n\n## Entities\n\n| Class | Owner |\n|---|---|\n"
                                                  "| Invoice | Organization |\n| Ledger | Organization |\n", encoding="utf-8")
        self.run_build()
        self.edit("01/01/01/collaboration.md", "OrderApi->>Calc: Calculate", "OrderApi->>Calc: Calculate the price")
        self.run_build()  # reads process 01 only
        fresh = Path(self.tmp.name) / "OrgDocument" / "fresh"  # same depth, so the pages' path to the repository is the same
        with contextlib.redirect_stderr(io.StringIO()):
            bn.build(self.org, fresh, log=lambda line: None)
        files = lambda d: {p.relative_to(d).as_posix(): p.read_text(encoding="utf-8") for p in d.rglob("*") if p.is_file()}  # noqa: E731
        mine, full = files(self.nav), files(fresh)
        self.assertEqual(sorted(mine), sorted(full))
        self.assertEqual([f for f in mine if mine[f] != full[f]], [])

    def test_change_at_a_class_home_rewrites_only_the_home(self):
        self.run_build()
        self.edit("01/domain-model.md", "-notes: String", "-notes: String\n        +currency: String")
        self.refresh()
        report = self.run_build()
        self.assertEqual(sorted(w for w in report["written"] if w.endswith(bn.LEVEL_FILE)), ["01/level-data.js"])

    def test_rename_rewrites_the_index_and_that_level_not_the_levels_below(self):
        self.run_build()
        self.edit("01/01/main.md", "Order Handling Boundary", "Order Intake Boundary")
        self.refresh()
        report = self.run_build()
        self.assertEqual(sorted(report["written"]), ["01/01/level-data.js", bn.STATE_FILE, "shared/model-index.js"])
        self.assertEqual(self.level("01/01")["map"]["model"]["name"], "Order Intake Boundary")

    def test_removed_model_loses_its_level(self):
        self.run_build()
        shutil.rmtree(self.org / "01" / "01" / "01")
        (self.org / "01" / "01" / "folder-creation.log").unlink()  # the fixture's record of that decomposition
        self.refresh()
        report = self.run_build()
        self.assertIn("01/01/01/level-data.js", report["removed"])  # and its page files
        self.assertTrue(all(r.startswith("01/01/01/") for r in report["removed"]), report["removed"])
        self.assertFalse((self.nav / "01" / "01" / "01").exists())
        self.assertIn("01/01/level-data.js", report["written"])  # its sub-model box is gone

    def test_named_folder_is_rebuilt_whatever_its_inputs(self):
        self.run_build()
        report = self.run_build(force=["01/01"])  # every file of that level, and nothing else
        self.assertIn("01/01/level-data.js", report["written"])
        self.assertTrue(all(w.startswith("01/01/") and w.count("/") == 2 for w in report["written"]), report["written"])
        root = self.run_build(force=["."])["written"]
        self.assertIn("level-data.js", root)
        self.assertTrue(all("/" not in w for w in root), root)

    def test_change_to_the_organization_reads_everything_but_writes_only_what_changed(self):
        self.run_build()
        (self.org / "domain-model.md").write_text("# Organization\n\n## Entities\n\n| Class | Owner |\n|---|---|\n"
                                                  "| Ledger | Organization |\n", encoding="utf-8")
        report = self.run_build()
        self.assertEqual(report["read"], ["01", "02"])
        written = sorted(w for w in report["written"] if w.endswith(bn.LEVEL_FILE))
        self.assertIn("level-data.js", written)  # the organization level shows the master data
        self.assertNotIn("01/01/01/level-data.js", written)  # nothing at that level uses Ledger

    def test_a_new_figure_set_reaches_the_shared_folder(self):
        self.run_build()
        (self.org / "navigator-figure-set.js").write_text("/* the organization's own set */\n", encoding="utf-8")
        report = self.run_build()
        self.assertIn("shared/navigator-figure-set.js", report["written"])
        self.assertFalse([w for w in report["written"] if w.endswith(bn.LEVEL_FILE)])  # no level changed

    def test_every_page_loads_only_files_inside_the_folder_that_exist(self):
        self.run_build()
        pages = sorted(self.nav.rglob("*.html"))
        self.assertEqual(len(pages), 10)  # two pages for each of the five levels
        for page in pages:
            srcs = re.findall(r'<script src="([^"]+)"', page.read_text(encoding="utf-8"))
            self.assertTrue(srcs, page)
            for src in srcs:
                target = (page.parent / unquote(src)).resolve()
                self.assertTrue(target.is_file(), f"{page}: {src}")
                self.assertIn(self.nav.resolve(), target.parents, f"{page}: {src} is outside the folder")

    def test_never_writes_inside_the_orgmodel(self):
        before = sorted(p for p in self.org.rglob("*"))
        with self.assertRaises(ValueError):
            bn.build(self.org, self.org / "pages", log=lambda line: None)
        self.run_build()
        self.assertEqual(sorted(p for p in self.org.rglob("*")), before)

    def test_command_reports_what_it_did(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(bn.main(["--orgmodel", str(self.org), "--out", str(self.nav)]), 0)
            self.assertEqual(bn.main(["--orgmodel", str(self.org), "--out", str(self.nav), "--quiet"]), 0)
        lines = out.getvalue().splitlines()
        self.assertIn("WROTE shared/model-index.js", lines)
        self.assertEqual(lines[-1], "0 files written, 0 removed; 0 levels built from 0 processes read, 2 unchanged")


if __name__ == "__main__":
    unittest.main()
