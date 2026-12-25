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
from test_level_data import MASTER, build_metadata, make_level_orgmodel  # noqa: E402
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


class BuiltFolder(unittest.TestCase):
    """A Model navigation folder built once for the class; `open` loads one of its pages with a probe script."""
    PAGE = "org-model-map.html"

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

    def open(self, folder, script, address=""):
        """Open the level's page with `script` added, and return what it put in `out` (or the dumped page)."""
        src = self.nav / folder / self.PAGE if folder else self.nav / self.PAGE
        probe = src.with_name("probe.html")
        probe.write_text(src.read_text(encoding="utf-8").replace("</body>", f"<script>{PRELUDE}\n{script}</script></body>", 1),
                         encoding="utf-8")
        res = subprocess.run([BROWSER, "--headless=new", "--disable-gpu", "--no-first-run", "--virtual-time-budget=4000",
                              "--force-prefers-reduced-motion", "--window-size=1280,860", "--dump-dom", probe.as_uri() + address],
                             capture_output=True, text=True, timeout=120)
        probe.unlink()
        m = re.search(r'data-result="([^"]*)"', res.stdout)
        return json.loads(unescape(m.group(1))) if m else res.stdout


@unittest.skipUnless(BROWSER, "no headless Chrome or Chromium found")
class MapLevelPageTest(BuiltFolder):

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


@unittest.skipUnless(BROWSER, "no headless Chrome or Chromium found")
class NavigatorLevelPageTest(BuiltFolder):
    PAGE = "process-navigator.html"

    SAY = 'document.getElementById("stepno").textContent + " | " + document.getElementById("say").textContent'

    def test_level_page_plays_its_own_scene_with_the_path_and_links(self):
        got = self.open("01/01", f"""
            out.title = document.title; out.say = {self.SAY};
            out.crumbs = document.getElementById("crumbs").textContent;
            out.crumbLinks = [...document.querySelectorAll("#crumbs button")].length;
            out.up = document.getElementById("up").disabled;
            out.map = document.getElementById("maplink").getAttribute("href");
            out.picker = getComputedStyle(document.querySelector("label.picker")).display;
            done();""")
        self.assertEqual(got["title"], "Process Navigator · Order Handling Boundary")
        self.assertEqual(got["say"], "Step 1 of 4 | Submit")
        self.assertEqual(got["crumbs"], "Organisation›Order Process›Order Handling Boundary")
        self.assertEqual(got["crumbLinks"], 2)
        self.assertFalse(got["up"])
        self.assertEqual(got["map"], "org-model-map.html")
        self.assertEqual(got["picker"], "none")

    def test_address_restores_the_step_left(self):
        got = self.open("01/01", f"out.say = {self.SAY}; done();", address="#at=2")
        self.assertEqual(got["say"], "Step 3 of 4 | Save")

    def test_stepping_inside_opens_the_childs_page(self):
        page = self.open("01", """document.querySelector('#stage .inside[data-sub="01/01"]').dispatchEvent(new MouseEvent("click"));""")
        self.assertIn("<title>Process Navigator · Order Handling Boundary</title>", page)

    def test_sub_processes_tab_links_to_the_child_level(self):
        got = self.open("01", """
            document.querySelector('#tabs button[data-tab="subs"]').click();
            out.subs = [...document.querySelectorAll("#docs ul.subs a")].map(a => a.dataset.scene + ":" + a.textContent); done();""")
        self.assertEqual(got["subs"], ["01/01:▶ Order Handling"])

    def test_organization_level_offers_the_processes(self):
        got = self.open("", """
            out.cards = [...document.querySelectorAll("#scenepane a.card")].map(a => a.getAttribute("href"));
            out.up = document.getElementById("up").disabled; done();""")
        self.assertEqual(got["cards"], ["01/process-navigator.html", "02/process-navigator.html"])
        self.assertTrue(got["up"])


@unittest.skipUnless(BROWSER, "no headless Chrome or Chromium found")
class OrganizationMasterDataTest(BuiltFolder):
    """The organization level's map draws the master data; a process level loads master-data properties from it."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        org = make_level_orgmodel(cls.tmp.name)
        (org / "domain-model.md").write_text(MASTER, encoding="utf-8")
        dm = org / "01" / "domain-model.md"
        dm.write_text(dm.read_text(encoding="utf-8").replace("| Invoice | A bill | Invoice |\n", ""), encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()):
            build_metadata.refresh(org / "01")
        cls.nav = Path(cls.tmp.name) / "OrgDocument" / "Model navigation"
        with contextlib.redirect_stderr(io.StringIO()):
            report = bn.build(org, cls.nav, log=lambda line: None)
        assert not report["problems"], report["problems"]

    def test_organization_map_draws_the_master_data_with_their_properties(self):
        got = self.open("", r"""
            out.box = [...document.querySelectorAll("[data-box]")].map(r => r.dataset.box);
            out.entities = [...document.querySelectorAll("[data-entity]")].map(g => g.dataset.entity);
            window.__orgModelMap.pickEntity("organisation/Invoice");
            out.card = document.getElementById("cardBody").textContent; done();""")
        self.assertEqual(got["box"], ["organisation#Organization master data"])
        self.assertEqual(sorted(got["entities"]), ["organisation/Invoice", "organisation/Ledgerbook"])
        self.assertIn("total", got["card"])
        self.assertIn("Organization master data", got["card"])

    def test_process_level_loads_master_data_from_the_organization_level(self):
        got = self.open("01", r"""
            window.__orgModelMap.pickEntity("order-process/Invoice");
            setTimeout(() => { out.card = document.getElementById("cardBody").textContent;
                               out.home = document.querySelector("#cardBody a").getAttribute("href"); done(); }, 800);""")
        self.assertIn("Defined at", got["card"])
        self.assertIn("Organisation", got["card"])
        self.assertIn("total", got["card"])
        self.assertEqual(got["home"], "../org-model-map.html")


CDP_DRIVER = r"""
const { spawn } = require("node:child_process");
const [chrome, profile, start] = process.argv.slice(1);  // node -e: no script path in argv
const proc = spawn(chrome, ["--headless=new", "--disable-gpu", "--no-first-run", "--force-prefers-reduced-motion",
  "--window-size=1280,860", "--remote-debugging-port=9334", `--user-data-dir=${profile}`, "about:blank"], { stdio: "ignore" });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ws, id = 0; const pending = {};
const send = (method, params = {}) => new Promise(res => { const i = ++id; pending[i] = res; ws.send(JSON.stringify({ id: i, method, params })); });
const ev = expr => send("Runtime.evaluate", { expression: expr, returnByValue: true }).then(r => r.result.result && r.result.result.value);
const say = `document.getElementById("stepno").textContent + " | " + document.getElementById("say").textContent`;
const back = async () => { const h = await send("Page.getNavigationHistory");
  await send("Page.navigateToHistoryEntry", { entryId: h.result.entries[h.result.currentIndex - 1].id }); await sleep(900); };
(async () => {
  const out = {};
  try {
    let targets;
    for (let k = 0; k < 50; k++) { try { targets = await (await fetch("http://127.0.0.1:9334/json")).json(); break; } catch { await sleep(200); } }
    ws = new WebSocket(targets.find(t => t.type === "page").webSocketDebuggerUrl);
    await new Promise(r => ws.onopen = r);
    ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id && pending[d.id]) { pending[d.id](d); delete pending[d.id]; } };
    await send("Page.enable");
    await send("Page.navigate", { url: start }); await sleep(900);
    await ev(`document.getElementById("next").click(); document.getElementById("next").click();`);
    out.before = await ev(say);
    await ev(`document.querySelector('#stage .inside[data-sub="01/01"]').dispatchEvent(new MouseEvent("click"))`); await sleep(900);
    out.child = await ev("document.title + ' ' + location.hash");
    await ev(`document.getElementById("next").click()`);
    await back();
    out.afterBrowserBack = await ev(say);
    await ev(`document.querySelector('#stage .inside[data-sub="01/01"]').dispatchEvent(new MouseEvent("click"))`); await sleep(900);
    await ev(`document.getElementById("up").click()`); await sleep(900);
    out.afterUp = await ev(say);
    await send("Page.navigate", { url: start.replace("/01/process-navigator.html", "/01/01/process-navigator.html") }); await sleep(900);
    await ev(`document.getElementById("up").click()`); await sleep(900);
    out.directUp = await ev("document.title");
  } finally { proc.kill(); process.stdout.write(JSON.stringify(out)); process.exit(0); }
})();
"""


@unittest.skipUnless(BROWSER and NODE, "needs a headless Chrome or Chromium and Node.js")
class StepInsideAndBackTest(unittest.TestCase):
    """Stepping inside and going back, with the browser's back button and the page's Up, driven over the DevTools
    protocol like a user."""

    def test_back_returns_to_the_step_left(self):
        with tempfile.TemporaryDirectory() as tmp:
            org = make_level_orgmodel(tmp)
            nav = Path(tmp) / "OrgDocument" / "Model navigation"
            with contextlib.redirect_stderr(io.StringIO()):
                bn.build(org, nav, log=lambda line: None)
            res = subprocess.run([NODE, "-e", CDP_DRIVER, BROWSER, str(Path(tmp) / "profile"),
                                  (nav / "01" / "process-navigator.html").as_uri()], capture_output=True, text=True, timeout=120)
        got = json.loads(res.stdout or "{}")
        self.assertEqual(got.get("before"), "Step 3 of 5 | Reserve item")
        self.assertTrue(got.get("child", "").startswith("Process Navigator · Order Handling Boundary #from=01%402"), got)
        self.assertEqual(got.get("afterBrowserBack"), got.get("before"))
        self.assertEqual(got.get("afterUp"), got.get("before"))
        self.assertEqual(got.get("directUp"), "Process Navigator · Order Process")


if __name__ == "__main__":
    unittest.main()
