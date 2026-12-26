"""Tests for build_navigator_page.py and the pure parts of assets/navigator-page.js.

Each test builds a small orgModel in a temporary folder; nothing depends on this repository's orgModel.
The navigator-page.js tests run under Node.js and skip when `node` is not installed.
"""
import contextlib
import io
import json
import re
import shutil
import subprocess
import unittest

import build_navigator_page as page
import check_figures
from test_scene_data import OrgModel

NODE = shutil.which("node")


def embedded_data(html):
    m = re.search(r'<script type="application/json" id="navigator-scene-data">(.*?)</script>', html, re.S)
    return json.loads(m.group(1).replace("<\\/", "</"))


def run(argv):
    with contextlib.redirect_stderr(io.StringIO()) as err:
        code = page.main(argv)
    return code, err.getvalue()


class PageTest(OrgModel, unittest.TestCase):
    def html(self, figures=None):
        doc = self.build()
        return page.render_page(doc, page.figure_set_for(self.orgmodel, figures)), doc

    def test_page_embeds_data_core_set_and_script(self):
        html, doc = self.html()
        self.assertNotIn("__SCENE_DATA__", html)
        self.assertNotIn("/*__", html)
        self.assertEqual(embedded_data(html)["scenes"], doc["scenes"])
        for name in ("FigureCore", "NavigatorFigureSet", "NavigatorPage.start", 'id="play"', 'id="speed"', "prefers-reduced-motion"):
            self.assertIn(name, html)

    def test_page_makes_no_network_request(self):
        html, _ = self.html()
        self.assertNotRegex(html, r"<script[^>]+\bsrc=")
        self.assertNotRegex(html, r"<link\b")
        self.assertNotRegex(html, r"@import|url\((?!data:|#)")  # url(#id) points inside the page
        self.assertNotRegex(html, r"\bfetch\(|XMLHttpRequest|\bimport\(")
        self.assertNotRegex(html, r'\b(?:src|href)="(?:https?:)?//')

    def test_caption_cannot_end_a_script_element(self):
        self.write("01/01/collaboration.md", (self.orgmodel / "01/01/collaboration.md").read_text(encoding="utf-8")
                   .replace("Check the order", "Check </script><b>the order"))
        html, _ = self.html()
        self.assertEqual(html.count("</script>"), html.count("<script"))
        self.assertIn("Check </script><b>the order",
                      [s["text"] for sc in embedded_data(html)["scenes"] for s in sc["steps"]])

    def test_figure_set_is_the_organizations_when_it_has_one(self):
        self.assertEqual(page.figure_set_for(self.orgmodel), check_figures.DEFAULT_SET)
        own = self.orgmodel / page.FIGURE_SET_FILE
        shutil.copy(check_figures.DEFAULT_SET, own)
        self.assertEqual(page.figure_set_for(self.orgmodel), own)
        self.assertEqual(page.figure_set_for(self.orgmodel, "elsewhere.js").name, "elsewhere.js")

    def test_output_must_be_named_and_never_defaults_into_the_orgmodel(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            page.main(["--orgmodel", str(self.orgmodel)])
        self.assertFalse((self.orgmodel / page.PAGE_FILE).exists())

    def test_page_finds_model_files_from_its_own_folder(self):
        out = self.tmp / "OrgDocument" / "pages" / page.PAGE_FILE  # the repository root is two folders up
        code, err = run(["--orgmodel", str(self.orgmodel), "--out", str(out)])
        self.assertEqual(code, 0, err)
        html = out.read_text(encoding="utf-8")
        self.assertEqual(json.loads(re.search(r'id="navigator-config">(.*?)</script>', html).group(1))["repo_base"], "../..")

    def test_map_link_only_when_the_map_is_beside_the_page(self):
        out = self.tmp / "pages" / page.PAGE_FILE
        config = lambda: re.search(r'id="navigator-config">(.*?)</script>', out.read_text(encoding="utf-8")).group(1)
        self.assertEqual(run(["--orgmodel", str(self.orgmodel), "--out", str(out)])[0], 0)
        self.assertIsNone(json.loads(config())["map"])
        (out.parent / page.MAP_PAGE).write_text("<!doctype html>", encoding="utf-8")
        self.assertEqual(run(["--orgmodel", str(self.orgmodel), "--out", str(out)])[0], 0)
        self.assertEqual(json.loads(config())["map"], "org-model-map.html")
        self.assertEqual(run(["--orgmodel", str(self.orgmodel), "--out", str(out), "--no-map"])[0], 0)
        self.assertIsNone(json.loads(config())["map"])

    def test_invalid_data_is_refused(self):
        bad = self.tmp / "bad.json"
        doc = self.build()
        doc["scenes"][0]["steps"][0]["to"] = "Nobody"
        bad.write_text(json.dumps(doc), encoding="utf-8")
        code, err = run(["--data", str(bad), "--out", str(self.tmp / "p.html")])
        self.assertEqual(code, 1)
        self.assertIn("INVALID", err)
        self.assertFalse((self.tmp / "p.html").exists())

    @unittest.skipUnless(NODE, "node is not installed")
    def test_broken_figure_set_is_refused(self):
        broken = self.tmp / "broken.js"
        broken.write_text(check_figures.DEFAULT_SET.read_text(encoding="utf-8").replace("    team(h) {", "    teem(h) {"),
                          encoding="utf-8")
        code, err = run(["--orgmodel", str(self.orgmodel), "--figures", str(broken), "--out", str(self.tmp / "p.html")])
        self.assertEqual(code, 1)
        self.assertIn("figures.team is missing", err)

    def test_refresh_cannot_be_combined_with_data(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            page.main(["--refresh", "--data", "x.json"])


@unittest.skipUnless(NODE, "node is not installed")
class PageScriptTest(OrgModel, unittest.TestCase):
    PATH_JS = r"""
    const P = require(process.argv[1]);
    const data = JSON.parse(require("fs").readFileSync(0, "utf8"));
    const scenes = P.sceneIndex(data);
    console.log(JSON.stringify(Object.keys(scenes).map(id => P.pathTo(scenes, id).map(s => s.id))));
    """

    REACH_JS = r"""
    const P = require(process.argv[1]);
    console.log(JSON.stringify(P.reachable(JSON.parse(require("fs").readFileSync(0, "utf8")))));
    """

    def test_every_scene_is_reached_by_stepping_in_from_the_processes(self):
        res = subprocess.run([NODE, "-e", self.REACH_JS, str(page.ASSETS / "navigator-page.js")], input=json.dumps(self.build()),
                             capture_output=True, text=True, timeout=60, check=True)
        self.assertEqual(json.loads(res.stdout), ["01", "01/01"])

    def test_path_follows_parents_to_the_process(self):
        res = subprocess.run([NODE, "-e", self.PATH_JS, str(page.ASSETS / "navigator-page.js")], input=json.dumps(self.build()),
                             capture_output=True, text=True, timeout=60, check=True)
        self.assertEqual(json.loads(res.stdout), [["01"], ["01", "01/01"]])


if __name__ == "__main__":
    unittest.main()
