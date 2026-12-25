"""Tests for assets/navigator-figures.js, the navigator's figure and icon set.

The figure set runs under Node.js; these tests skip when `node` is not installed.
"""
import json
import re
import shutil
import subprocess
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
FIGURES = ASSETS / "navigator-figures.js"
NODE = shutil.which("node")

# Prints every drawing as JSON: {"figures": {kind: svg}, "entities": {icon: svg}, "icons": ..., "badges": ..., ...}
DRAW_JS = r"""
const F = require(process.argv[1]);
const out = { kinds: F.FIGURE_KINDS, iconKinds: F.ICON_KINDS, figures: {}, entities: {}, icons: {}, badges: {}, tokens: {} };
for (const k of F.FIGURE_KINDS) out.figures[k] = F.figure(k);
for (const k of F.ICON_KINDS) {
  out.entities[k] = F.figure("entity", k);
  out.icons[k] = F.icon(k);
  for (const role of ["in", "out", "carry"]) out.badges[k + "/" + role] = F.itemBadge(k, role);
}
for (const k of ["request", "reply"]) out.tokens[k] = F.messageToken(k);
out.newBadge = F.newBadge();
out.stepInside = F.stepInsideSign();
console.log(JSON.stringify(out));
"""

KIND_JS = r"""
const F = require(process.argv[1]);
const names = JSON.parse(require("fs").readFileSync(0, "utf8"));
console.log(JSON.stringify(names.map(F.iconKind)));
"""

THROWS_JS = r"""
const F = require(process.argv[1]);
const calls = [() => F.figure("dragon"), () => F.itemBadge("document", "sideways"), () => F.messageToken("shout")];
console.log(JSON.stringify(calls.map(c => { try { c(); return false; } catch (e) { return true; } })));
"""


def node(script, stdin=""):
    res = subprocess.run([NODE, "-e", script, str(FIGURES)], input=stdin, capture_output=True, text=True, timeout=60)
    if res.returncode != 0:
        raise AssertionError(res.stderr)
    return json.loads(res.stdout)


def parse(markup):
    return ET.fromstring(f'<svg xmlns="http://www.w3.org/2000/svg">{markup}</svg>')


@unittest.skipUnless(NODE, "node is not installed")
class DrawingTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = node(DRAW_JS)

    def all_drawings(self):
        for section in ("figures", "entities", "icons", "badges", "tokens"):
            for key, svg in self.d[section].items():
                yield f"{section}/{key}", svg
        yield "newBadge", self.d["newBadge"]
        yield "stepInside", self.d["stepInside"]

    def test_five_figures_one_per_stereotype_and_role(self):
        self.assertEqual(self.d["kinds"], ["person", "team", "boundary", "control", "entity"])

    def test_every_drawing_is_well_formed_svg(self):
        for name, svg in self.all_drawings():
            with self.subTest(name):
                self.assertTrue(len(parse(svg)) > 0)

    def test_colours_come_from_page_tokens(self):
        # A hex colour may appear only as the fallback inside var(--token, #hex), so light and dark both apply.
        for name, svg in self.all_drawings():
            with self.subTest(name):
                bare = re.sub(r"var\(--[\w-]+, #[0-9A-Fa-f]{3,8}\)", "", svg)
                self.assertNotRegex(bare, r"#[0-9A-Fa-f]{3,8}\b")

    def test_figures_stand_on_the_floor(self):
        # Every figure is drawn upward from y = 0, within 96 units of width.
        for kind, svg in self.d["figures"].items():
            with self.subTest(kind):
                ys = [float(v) for v in re.findall(r'\by="(-?[\d.]+)"', svg)]
                heights = [float(v) for v in re.findall(r'\bheight="([\d.]+)"', svg)]
                self.assertTrue(all(y <= 0 for y in ys))
                self.assertTrue(max(y + h for y, h in zip(ys, heights)) <= 0.001)
                xs = [float(v) for v in re.findall(r'\bx="(-?[\d.]+)"', svg)]
                self.assertLessEqual(max(abs(x) for x in xs), 48)

    def test_entity_shows_its_own_icon(self):
        for kind in self.d["iconKinds"]:
            with self.subTest(kind):
                self.assertIn(self.d["icons"][kind], self.d["entities"][kind])

    def test_icons_differ(self):
        icons = self.d["icons"]
        self.assertEqual(len(set(icons.values())), len(icons))

    def test_input_and_deliverable_differ_in_shape_not_only_colour(self):
        for kind in self.d["iconKinds"]:
            with self.subTest(kind):
                shapes = {role: parse(self.d["badges"][f"{kind}/{role}"])[0] for role in ("in", "out", "carry")}
                self.assertEqual(shapes["in"].tag.split("}")[1], "circle")
                self.assertEqual(shapes["out"].tag.split("}")[1], "rect")
                self.assertEqual(shapes["carry"].tag.split("}")[1], "rect")
                self.assertIn("stroke-dasharray", shapes["carry"].attrib)
                self.assertNotIn("stroke-dasharray", shapes["out"].attrib)
                # The deliverable also carries a "+" tab the input does not.
                self.assertGreater(len(parse(self.d["badges"][f"{kind}/out"])), len(parse(self.d["badges"][f"{kind}/in"])))


@unittest.skipUnless(NODE, "node is not installed")
class IconKindTest(unittest.TestCase):
    CASES = {
        "Requirements Set": "list", "Task File": "list", "Project Schedule": "list", "Skill Registry": "list",
        "Status Report": "report", "W5H Analysis": "report",
        "Org Model": "diagram", "Collaboration Diagram": "diagram", "Domain Concepts": "diagram",
        "Org Model Map Page": "page", "Interactive Mockup": "page",
        "Project Record": "folder", "Hierarchy Metadata": "folder",
        "AI Agent Skill": "skill",
        "GitHub Issue": "ticket", "Change Record": "ticket", "Feedback Item": "ticket",
        "Process Merge Plan": "document", "Org Model Update Plan": "document", "Source Material": "document",
        "Invoice": "document", "": "document",
    }

    def test_names_choose_icons(self):
        names = list(self.CASES)
        self.assertEqual(dict(zip(names, node(KIND_JS, json.dumps(names)))), self.CASES)

    def test_unknown_kinds_are_refused(self):
        self.assertEqual(node(THROWS_JS), [True, True, True])


if __name__ == "__main__":
    unittest.main()
