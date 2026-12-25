"""Tests for shared_files.py: the shared/ folder of Model navigation.

Builds the two-process orgModel of edps-org-model-map's tests in a temporary folder; nothing depends on this
repository's orgModel. The browser test loads the shared scripts from file:// in a headless Chrome or Chromium and
skips when none is found (NAVIGATOR_BROWSER chooses one).
"""
import contextlib
import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
from html import unescape
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import shared_files as sf  # noqa: E402

sys.path.insert(0, str(sf.MAP_SKILL / "scripts"))
sys.path.insert(0, str(sf.NAV_SKILL / "scripts"))
from build_map_data import build  # noqa: E402
from test_build_map_data import make_orgmodel  # noqa: E402
from test_navigator_browser import find_browser  # noqa: E402


class SharedFilesTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.org = make_orgmodel(self.tmp.name)
        with contextlib.redirect_stderr(io.StringIO()):
            self.doc, _ = build(self.org, now="-")
        self.nav = Path(self.tmp.name) / "OrgDocument" / "Model navigation"

    def tearDown(self):
        self.tmp.cleanup()

    def test_every_page_script_the_index_and_the_figure_set(self):
        files = sf.shared_files(self.org, self.doc)
        self.assertEqual(sorted(files), sorted(list(sf.PAGE_SCRIPTS) + [sf.FIGURE_SET_FILE, sf.INDEX_FILE]))
        self.assertEqual(files["map-scene.js"], (sf.MAP_SKILL / "assets" / "map-scene.js").read_text(encoding="utf-8"))

    def test_model_index_names_every_level_by_folder(self):
        index = sf.model_index(self.doc)
        rows = {m["folder"]: m for m in index["models"]}
        self.assertEqual([m["folder"] for m in index["models"]], ["", "01", "01/01", "01/01/01", "02"])
        self.assertEqual((rows[""]["name"], rows[""]["parent"], rows[""]["children"]), ("Organisation", None, ["01", "02"]))
        self.assertEqual((rows["01/01"]["name"], rows["01/01"]["parent"], rows["01/01"]["children"]),
                         ("Order Handling Boundary", "01", ["01/01/01"]))
        self.assertEqual(rows["01/01"]["id"], "order-process/Orders")
        text = sf.index_script(index)
        self.assertTrue(text.rstrip().endswith(";"))
        self.assertEqual(json.loads(text.split(".index = ", 1)[1].rstrip().rstrip(";")), index)

    def test_figure_set_is_the_organizations_else_the_neutral_set(self):
        self.assertEqual(sf.figure_set_source(self.org), sf.check_figures.DEFAULT_SET)
        own = self.org / sf.FIGURE_SET_FILE
        own.write_text("/* own */\n", encoding="utf-8")
        self.assertEqual(sf.shared_files(self.org, self.doc)[sf.FIGURE_SET_FILE], "/* own */\n")

    def test_written_once_then_only_when_changed(self):
        files = sf.shared_files(self.org, self.doc)
        written, removed = sf.write_shared(self.nav, files, self.org)
        self.assertEqual(len(written), len(files))
        self.assertEqual(sf.write_shared(self.nav, files, self.org), ([], []))  # nothing changed, nothing written
        files[sf.FIGURE_SET_FILE] += "/* changed */\n"
        self.assertEqual(sf.write_shared(self.nav, files, self.org)[0], ["shared/" + sf.FIGURE_SET_FILE])

    def test_files_no_longer_produced_are_removed(self):
        files = sf.shared_files(self.org, self.doc)
        sf.write_shared(self.nav, files, self.org)
        (self.nav / "shared" / "old-script.js").write_text("x", encoding="utf-8")
        self.assertEqual(sf.write_shared(self.nav, files, self.org), ([], ["shared/old-script.js"]))

    def test_never_writes_inside_the_orgmodel(self):
        before = sorted(p for p in self.org.rglob("*"))
        with self.assertRaises(ValueError):
            sf.write_shared(self.org / "pages", sf.shared_files(self.org, self.doc), self.org)
        sf.write_shared(self.nav, sf.shared_files(self.org, self.doc), self.org)
        self.assertEqual(sorted(p for p in self.org.rglob("*")), before)


BROWSER = find_browser()


@unittest.skipUnless(BROWSER, "no headless Chrome or Chromium found")
class SharedFilesInBrowserTest(unittest.TestCase):
    def test_a_page_opened_from_file_loads_the_shared_scripts(self):
        with tempfile.TemporaryDirectory() as tmp:
            org = make_orgmodel(tmp)
            with contextlib.redirect_stderr(io.StringIO()):
                doc, _ = build(org, now="-")
            nav = Path(tmp) / "OrgDocument" / "Model navigation"
            sf.write_shared(nav, sf.shared_files(org, doc), org)
            page = nav / "01" / "01" / "probe.html"
            page.parent.mkdir(parents=True)
            scripts = [n for n in ["model-index.js", "map-scene.js", "figure-core.js", "navigator-figure-set.js",
                                   "navigator-stage.js", "navigator-play.js", "navigator-docs.js", "navigator-page.js"]]
            tags = "".join(f'<script src="../../shared/{n}"></script>' for n in scripts)
            probe = ("<script>document.body.setAttribute('data-result', JSON.stringify({"
                     "index: ModelNavigation.index.models.length, map: typeof MapScene, figures: typeof FigureCore.load(NavigatorFigureSet),"
                     "stage: typeof NavigatorStage, play: typeof NavigatorPlay, docs: typeof NavigatorDocs, page: typeof NavigatorPage}));</script>")
            page.write_text(f"<!DOCTYPE html><html><body>{tags}{probe}</body></html>", encoding="utf-8")
            res = subprocess.run([BROWSER, "--headless=new", "--disable-gpu", "--no-first-run", "--virtual-time-budget=3000",
                                  "--dump-dom", page.as_uri()], capture_output=True, text=True, timeout=120)
        m = re.search(r'data-result="([^"]*)"', res.stdout)
        self.assertIsNotNone(m, res.stderr[-2000:])
        got = json.loads(unescape(m.group(1)))
        self.assertEqual(got, {"index": 5, "map": "object", "figures": "object", "stage": "object", "play": "object",
                               "docs": "object", "page": "object"})


if __name__ == "__main__":
    unittest.main()
