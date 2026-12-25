"""Tests for assets/navigator-stage.js (layout) and navigator-page.js's stageMarkup (drawing a scene).

They run under Node.js and skip when `node` is not installed. Scenes come from small orgModels the tests write,
or are made up; nothing depends on this repository's orgModel.
"""
import json
import shutil
import subprocess
import unittest
import xml.etree.ElementTree as ET

import check_figures
from build_navigator_page import ASSETS
from test_scene_data import OrgModel

NODE = shutil.which("node")
STAGE = ASSETS / "navigator-stage.js"

LAYOUT_JS = r"""
const S = require(process.argv[1]);
const scenes = JSON.parse(require("fs").readFileSync(0, "utf8"));
console.log(JSON.stringify({ figure: S.FIGURE_WIDTH, view: S.VIEW_WIDTH, layouts: scenes.map(S.layout) }));
"""

MARKUP_JS = r"""
const [core, set, stage, page] = process.argv.slice(1);
const F = require(core).load(require(set));
const P = require(page);
const data = JSON.parse(require("fs").readFileSync(0, "utf8"));
const shared = new Set(data.organization.classes);
console.log(JSON.stringify(data.scenes.map(s => P.stageMarkup(s, F, require(stage), shared).svg)));
"""


def node(script, args, payload):
    res = subprocess.run([NODE, "-e", script, *map(str, args)], input=json.dumps(payload),
                         capture_output=True, text=True, timeout=60)
    if res.returncode != 0:
        raise AssertionError(res.stderr)
    return json.loads(res.stdout)


def made_up(pattern):
    """A scene from a pattern such as 'oo|bbbb|bb': o is outside every box, each run of b's between bars is a room."""
    parts, room = [], 0
    for ch in pattern:
        if ch == "|":
            room += 1
            continue
        parts.append({"id": f"P{len(parts)}", "label": f"Participant {len(parts)}", "type": "control",
                      "figure": "control", "class": None, "box": None if ch == "o" else f"Room {room}", "sub_scene": None})
    return {"participants": parts}


@unittest.skipUnless(NODE, "node is not installed")
class LayoutTest(unittest.TestCase):
    PATTERNS = ["o", "oo|bb", "oo|bbbbbbbbb", "ooo|bbbbbbbbbbbb", "ooo|bbbbbbbbbb|bb", "oo|bbbbbbbbbbbbbbb",
                "ooo|bbbbbbbbbbbbbb", "o|bbbbbbbbbbbbbbbbbbbbbbbbbbbbbb", "bbbb|bbbb|bbbb", "oobbbboo"]

    @classmethod
    def setUpClass(cls):
        cls.out = node(LAYOUT_JS, [STAGE], [made_up(p) for p in cls.PATTERNS])

    def each(self):
        for pattern, lay in zip(self.PATTERNS, self.out["layouts"]):
            with self.subTest(pattern):
                yield pattern, lay

    def test_no_two_figures_overlap(self):
        for pattern, lay in self.each():
            xs = [l["x"] for l in lay["lanes"]]
            self.assertEqual(xs, sorted(xs))
            figure = self.out["figure"] * lay["scale"]
            for a, b in zip(xs, xs[1:]):
                self.assertGreaterEqual(b - a, figure, (a, b, figure))

    def test_figures_stay_on_the_stage(self):
        for pattern, lay in self.each():
            half = self.out["figure"] * lay["scale"] / 2
            self.assertGreaterEqual(lay["lanes"][0]["x"] - half, 0)
            self.assertLessEqual(lay["lanes"][-1]["x"] + half, lay["width"])

    def test_rooms_hold_their_lanes_and_do_not_overlap(self):
        for pattern, lay in self.each():
            rooms = lay["rooms"]
            self.assertEqual(len(rooms), len([g for g in pattern.split("|") if "b" in g]) if "|" in pattern else
                             (1 if "b" in pattern else 0))
            for a, b in zip(rooms, rooms[1:]):
                self.assertLess(a["x"] + a["width"], b["x"])

    def test_scale_follows_the_lane_and_the_stage_scrolls_when_crowded(self):
        layouts = dict(self.each())
        self.assertEqual(layouts["oo|bb"]["scale"], 1)
        self.assertFalse(layouts["oo|bbbbbbbbbbbbbbb"]["scrolls"])          # 17 participants fit
        self.assertGreaterEqual(layouts["oo|bbbbbbbbbbbbbbb"]["scale"], 0.6)
        crowded = layouts["o|bbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"]             # 31 participants scroll
        self.assertTrue(crowded["scrolls"])
        self.assertGreater(crowded["width"], self.out["view"])
        self.assertAlmostEqual(crowded["scale"], 0.6)

    def test_crowded_lanes_stagger_their_names(self):
        layouts = dict(self.each())
        rows = [l["row"] for l in layouts["oo|bbbbbbbbbbbbbbb"]["lanes"]]
        self.assertEqual(rows[:4], [0, 1, 0, 1])
        self.assertEqual({l["row"] for l in layouts["oo|bb"]["lanes"]}, {0})


@unittest.skipUnless(NODE, "node is not installed")
class MarkupTest(OrgModel, unittest.TestCase):
    def markups(self, doc):
        return node(MARKUP_JS, [check_figures.CORE, check_figures.DEFAULT_SET, STAGE, ASSETS / "navigator-page.js"], doc)

    def test_every_participant_is_drawn_with_a_text_alternative_and_focus(self):
        doc = self.build()
        for scene, svg in zip(doc["scenes"], self.markups(doc)):
            root = ET.fromstring(f'<svg xmlns="http://www.w3.org/2000/svg">{svg}</svg>')
            figs = [g for g in root.iter("{http://www.w3.org/2000/svg}g") if g.get("class") == "fig"]
            self.assertEqual([g.get("data-id") for g in figs], [p["id"] for p in scene["participants"]])
            for g, p in zip(figs, scene["participants"]):
                self.assertEqual(g.get("tabindex"), "0")
                self.assertTrue(g.get("aria-label").startswith(p["label"]))
                self.assertEqual(g.find("{http://www.w3.org/2000/svg}title").text, g.get("aria-label"))

    def test_rooms_and_step_inside_signs(self):
        doc = self.build()
        top = self.markups(doc)[0]
        self.assertIn(">Office</text>", top)
        self.assertIn('data-sub="01/01"', top)
        self.assertIn("Step inside Intake", top)
        self.assertIn("the parent process", self.markups(doc)[1])

    def test_labels_are_escaped(self):
        self.write("01/01/collaboration.md", (self.orgmodel / "01/01/collaboration.md").read_text(encoding="utf-8")
                   .replace('"label": "Check"', '"label": "Check & <b>Mark</b>"'))
        svg = self.markups(self.build())[1]
        ET.fromstring(f'<svg xmlns="http://www.w3.org/2000/svg">{svg}</svg>')
        self.assertIn("Check &amp; &lt;b&gt;Mark&lt;/b&gt;", svg)

    def test_organization_master_data_is_marked_shared(self):
        self.write("domain-model.md", "# Organization\n\n## Entities\n\n| Class | What it is | Owner |\n|---|---|---|\n"
                                      "| OrderBook | Every order | Organization |\n")
        top = self.markups(self.build())[0]
        root = ET.fromstring(f'<svg xmlns="http://www.w3.org/2000/svg">{top}</svg>')
        marked = [g.get("data-id") for g in root.iter("{http://www.w3.org/2000/svg}g")
                  if g.get("class") == "fig" and any(x.get("class") == "shared" for x in g.iter())]
        self.assertEqual(marked, ["OrderBook"])
        self.assertIn("Order Book, entity, shared by the whole organization", top)

    def test_empty_scene_says_so(self):
        self.write("01/01/collaboration.md", "# 01 - Intake\n\nNo diagram yet.\n")
        self.assertIn("This model has no flow yet", self.markups(self.build())[1])


if __name__ == "__main__":
    unittest.main()
