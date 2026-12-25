"""Browser tests for the built navigator page: the flows a viewer goes through, in a headless Chrome or Chromium.

The page is built from a small orgModel the tests write; nothing depends on this repository's orgModel. The tests
skip when no browser is found; set NAVIGATOR_BROWSER to the browser's executable to choose one.
"""
import json
import os
import re
import shutil
import subprocess
import unittest
from html import unescape
from pathlib import Path

import build_navigator_page as page
from test_scene_data import OrgModel


def find_browser():
    named = os.environ.get("NAVIGATOR_BROWSER")
    if named:
        return named if Path(named).exists() or shutil.which(named) else None
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome"):
        if shutil.which(name):
            return shutil.which(name)
    for path in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                 "/Applications/Chromium.app/Contents/MacOS/Chromium"):
        if Path(path).exists():
            return path
    return None


BROWSER = find_browser()

# Helpers every probe uses; a probe puts its findings in `out` and calls done().
PRELUDE = r"""
const out = {};
const $ = id => document.getElementById(id);
const key = k => document.dispatchEvent(new KeyboardEvent("keydown", { key: k }));
const cap = () => $("stepno").textContent + " | " + $("say").textContent;
const done = () => { document.body.setAttribute("data-result", JSON.stringify(out)); };
"""


@unittest.skipUnless(BROWSER, "no headless Chrome or Chromium found")
class BrowserTest(OrgModel, unittest.TestCase):
    def setUp(self):
        super().setUp()
        self.write("01/process.md", "# Order Handling — Process Flow\n\n1. Take the order\n\nSee [Intake](01/main.md).\n")
        self.html = self.tmp / "pages" / page.PAGE_FILE
        with open(os.devnull, "w") as null:
            import contextlib
            with contextlib.redirect_stderr(null):
                self.assertEqual(page.main(["--orgmodel", str(self.orgmodel), "--out", str(self.html)]), 0)

    def probe(self, script, address="", flags=(), budget=5000):
        text = self.html.read_text(encoding="utf-8")
        probe = self.html.with_name("probe.html")
        probe.write_text(text.replace("</body>", f"<script>{PRELUDE}\n{script}</script></body>", 1), encoding="utf-8")
        res = subprocess.run([BROWSER, "--headless=new", "--disable-gpu", "--no-first-run", f"--virtual-time-budget={budget}",
                              *flags, "--dump-dom", probe.as_uri() + address], capture_output=True, text=True, timeout=120)
        m = re.search(r'data-result="([^"]*)"', res.stdout)
        self.assertIsNotNone(m, res.stderr[-2000:])
        return json.loads(unescape(m.group(1)))

    def test_lists_every_process_and_plays_the_first_scene(self):
        got = self.probe(r"""
            out.options = [...$("process").options].map(o => o.textContent);
            out.first = cap();
            out.figures = document.querySelectorAll("#stage .fig").length;
            key("ArrowRight"); out.second = cap();
            key("ArrowLeft"); out.back = cap();
            done();""")
        self.assertEqual(got["options"], ["01 · Order Handling"])
        self.assertEqual(got["first"], "Step 1 of 5 | Hand in the order")
        self.assertEqual(got["figures"], 5)
        self.assertEqual(got["second"], "Step 2 of 5 | Take the order")
        self.assertEqual(got["back"], got["first"])

    def test_step_inside_and_back_returns_to_the_step_left(self):
        got = self.probe(r"""
            key("ArrowRight"); key("ArrowRight"); key("ArrowRight");
            out.before = cap();
            document.querySelector('#stage .inside[data-sub="01/01"]').dispatchEvent(new MouseEvent("click"));
            out.inside = $("crumbs").textContent + " :: " + cap();
            key("ArrowRight");
            $("up").click();
            out.after = cap();
            done();""")
        self.assertEqual(got["inside"], "Order Handling›Intake :: Step 1 of 2 | Check the order")
        self.assertEqual(got["after"], got["before"])

    def test_choice_card_changes_the_path(self):
        got = self.probe(r"""
            key("ArrowRight"); key("ArrowRight");
            out.question = $("say").textContent;
            out.cards = [...document.querySelectorAll("#choices .choice")].map(b => b.textContent);
            document.querySelector("#choices .choice").click();
            out.taken = cap();
            done();""")
        self.assertEqual(got["question"], "Which way does it go?")
        self.assertEqual(len(got["cards"]), 2)
        self.assertEqual(got["taken"], "Step 3 of 6 | Write the order")

    def test_play_runs_to_the_end(self):
        got = self.probe(r"""
            $("speed").value = "2"; $("speed").dispatchEvent(new Event("change"));
            $("play").click();
            setTimeout(() => { out.end = cap(); out.button = $("play").textContent; done(); }, 60000);""", budget=70000)
        self.assertEqual(got["end"], "Step 5 of 5 | Order taken")
        self.assertEqual(got["button"], "▶ Play")

    def test_items_travel_unless_motion_is_reduced(self):
        script = r"""
            for (let i = 0; i < 4; i++) key("ArrowRight");
            out.text = $("say").textContent;
            out.at = document.querySelector("#msg .moving").getAttribute("transform");
            done();"""
        moving, still = self.probe(script), self.probe(script, flags=("--force-prefers-reduced-motion",))
        self.assertEqual(moving["text"], "Read the line")
        self.assertNotEqual(moving["at"], still["at"])  # starts at the entity, not at rest on the arc

    def test_address_opens_a_scene_and_tabs_show_the_model(self):
        got = self.probe(r"""
            out.crumbs = $("crumbs").textContent;
            out.address = location.hash;
            $("process").value = "01"; $("process").dispatchEvent(new Event("change"));
            document.querySelector('#tabs button[data-tab="flow"]').click();
            out.flow = document.querySelector("#docs h2").textContent;
            document.querySelector('#docs a[data-scene="01/01"]').click();
            out.followed = $("crumbs").textContent + " :: " + location.hash;
            done();""", address="#scene=01/01")
        self.assertEqual(got["crumbs"], "Order Handling›Intake")
        self.assertEqual(got["address"], "#scene=01/01")
        self.assertEqual(got["flow"], "Order Handling — Process Flow")
        self.assertEqual(got["followed"], "Order Handling›Intake :: #scene=01/01")


if __name__ == "__main__":
    unittest.main()
