"""Tests for the level pages of a built Model navigation folder, and for assets/model-navigation.js.

The folder is built from the two-process orgModel of edps-org-model-map's level tests; nothing depends on this
repository's orgModel. Browser tests open the pages from file:// in a headless Chrome or Chromium and skip when none
is found (NAVIGATOR_BROWSER chooses one); model-navigation.js tests skip without Node.js.
"""
import contextlib
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from html import unescape
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_navigation as bn  # noqa: E402
from test_level_data import make_level_orgmodel  # noqa: E402
from test_navigator_browser import find_browser  # noqa: E402

NODE = shutil.which("node")
BROWSER = find_browser()
HELPER = HERE.parent / "assets" / "model-navigation.js"


@unittest.skipUnless(NODE, "Node.js is not installed")
class HelperTest(unittest.TestCase):
    def js(self, expr):
        res = subprocess.run([NODE, "-e", f"const M = require({json.dumps(str(HELPER))}); process.stdout.write(JSON.stringify({expr}));"],
                             capture_output=True, text=True, check=True)
        return json.loads(res.stdout)

    def test_href_between_levels(self):
        self.assertEqual(self.js('M.href("01/05", "01", "org-model-map.html")'), "../../01/org-model-map.html")
        self.assertEqual(self.js('M.href("01/05", "", "org-model-map.html")'), "../../org-model-map.html")
        self.assertEqual(self.js('M.href("", "01/05", "process-navigator.html")'), "01/05/process-navigator.html")
        self.assertEqual(self.js('M.href("01", "01", "process-navigator.html")'), "../01/process-navigator.html")

    def test_trail_from_the_organization(self):
        index = {"models": [{"folder": "", "id": "o", "name": "Org", "level": 0, "parent": None, "children": ["01"]},
                            {"folder": "01", "id": "p", "name": "Proc", "level": 1, "parent": "", "children": ["01/02"]},
                            {"folder": "01/02", "id": "p/x", "name": "Sub", "level": 2, "parent": "01", "children": []}]}
        self.assertEqual(self.js(f"M.trail({json.dumps(index)}, '01/02').map(m => m.name)"), ["Org", "Proc", "Sub"])
        self.assertEqual(self.js(f"M.trail({json.dumps(index)}, '').map(m => m.name)"), ["Org"])


PRELUDE = r"""
const out = {};
const done = () => document.body.setAttribute("data-result", JSON.stringify(out));
const click = sel => document.querySelector(sel).dispatchEvent(new MouseEvent("click", { bubbles: true }));
"""


@unittest.skipUnless(BROWSER, "no headless Chrome or Chromium found")
class MapLevelPageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        org = make_level_orgmodel(cls.tmp.name)
        cls.nav = Path(cls.tmp.name) / "OrgDocument" / "Model navigation"
        with contextlib.redirect_stderr(io.StringIO()):
            report = bn.build(org, cls.nav, log=lambda line: None)
        assert not report["problems"], report["problems"]

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def open(self, folder, script, page="org-model-map.html", budget=4000):
        """Open the level's page with `script` added, and return what it put in `out` (or the dumped page)."""
        src = self.nav / folder / page if folder else self.nav / page
        probe = src.with_name("probe.html")
        probe.write_text(src.read_text(encoding="utf-8").replace("</body>", f"<script>{PRELUDE}\n{script}</script></body>", 1),
                         encoding="utf-8")
        res = subprocess.run([BROWSER, "--headless=new", "--disable-gpu", "--no-first-run", f"--virtual-time-budget={budget}",
                              "--force-prefers-reduced-motion", "--window-size=1280,860", "--dump-dom", probe.as_uri()], capture_output=True, text=True, timeout=120)
        probe.unlink()
        m = re.search(r'data-result="([^"]*)"', res.stdout)
        return json.loads(unescape(m.group(1))) if m else res.stdout

    def test_level_page_draws_its_level_with_links_up_and_across(self):
        got = self.open("01/01", r"""
            const M = window.__orgModelMap;
            out.selected = M.state.selected;
            out.title = document.title;
            out.crumbs = document.getElementById("crumbs").textContent;
            out.crumbLinks = [...document.querySelectorAll("#crumbs a")].map(a => a.getAttribute("href"));
            out.up = document.getElementById("uplink").getAttribute("href");
            out.navigator = document.getElementById("navlink").getAttribute("href");
            out.levelsShown = getComputedStyle(document.getElementById("levels")).display !== "none";
            out.dashed = [...document.querySelectorAll("[data-entity]")].filter(g => g.querySelector("[data-elsewhere]")).map(g => g.dataset.entity);
            out.tree = [...document.querySelectorAll("#tree .row")].map(r => r.dataset.model);
            done();""")
        self.assertEqual(got["selected"], "order-process/Orders")
        self.assertEqual(got["title"], "Org Model Map · Order Handling Boundary")
        self.assertEqual(got["crumbs"], "Organisation›Order Process›Order Handling Boundary")
        self.assertEqual(got["crumbLinks"], ["../../org-model-map.html", "../../01/org-model-map.html"])
        self.assertEqual(got["up"], "../../01/org-model-map.html")
        self.assertEqual(got["navigator"], "process-navigator.html")
        self.assertFalse(got["levelsShown"])
        self.assertEqual(got["dashed"], ["order-process/Catalog"])  # defined at level 01
        # the tree shows the path down to this level, not the whole hierarchy
        self.assertIn("order-process/Pricing", got["tree"])
        self.assertIn("billing-process", got["tree"])

    def test_card_of_an_entity_defined_elsewhere_loads_its_properties_from_its_home(self):
        got = self.open("01/01", r"""
            window.__orgModelMap.pickEntity("order-process/Catalog");
            out.first = document.getElementById("cardBody").textContent;
            setTimeout(() => { out.later = document.getElementById("cardBody").textContent;
                               out.home = document.querySelector("#cardBody a").getAttribute("href"); done(); }, 800);""")
        self.assertIn("Defined at", got["later"])
        self.assertIn("Order Process", got["later"])
        self.assertIn("catalog_id", got["later"])  # loaded from 01/level-data.js
        self.assertEqual(got["home"], "../../01/org-model-map.html")

    def test_a_ring_opens_that_levels_map(self):
        page = self.open("01/01", r"""click('[data-role="parent"]');""")
        self.assertIn("<title>Org Model Map · Order Process</title>", page)  # the parent level's page, after the click

    def test_a_sub_model_icon_opens_its_map(self):
        page = self.open("01/01", r"""click('[data-submodel="order-process/Pricing"]');""")
        self.assertIn("<title>Org Model Map · Pricing Engine</title>", page)

    def test_organization_level_page(self):
        got = self.open("", r"""
            out.title = document.title; out.up = document.getElementById("uplink").hidden;
            out.subs = [...document.querySelectorAll("[data-submodel]")].map(g => g.dataset.submodel); done();""")
        self.assertEqual(got["title"], "Org Model Map · Organisation")
        self.assertTrue(got["up"])
        self.assertEqual(got["subs"], ["order-process", "billing-process"])


if __name__ == "__main__":
    unittest.main()
