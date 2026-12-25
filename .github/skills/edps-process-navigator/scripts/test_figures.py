"""Tests for the figure core, the neutral default set, check_figures.py and build_figure_sheet.py.

Figure sets run under Node.js; these tests skip when `node` is not installed. They use the skill's default set
and small sets written by the tests, never an organization's own set.
"""
import io
import json
import shutil
import subprocess
import tempfile
import textwrap
import unittest
from contextlib import redirect_stdout
from pathlib import Path

import build_figure_sheet
import check_figures

NODE = shutil.which("node")

# A minimal valid set; tests write variants of it with one thing broken.
SET_TEMPLATE = """
module.exports = {
  format: "navigator-figure-set", version: "1.0", name: "Test set",
  figures: {
    person: h => h.rect(-10, -100, 20, 100, 3, h.C.actor),
    team: h => h.rect(-30, -90, 60, 90, 3, h.C.team),
    boundary: h => h.rect(-40, -40, 80, 40, 3, h.C.desk),
    control: h => %(control)s,
    entity: (h, icon) => h.rect(-25, -70, 50, 70, 3, h.C.entity) + h.group("translate(0 -84)", icon),
  },
  icons: {
    box: h => h.rect(-10, -10, 20, 20, 2, h.C.paper),
    dot: h => h.circle(0, 0, 8, h.C.paper),
  },
  defaultIcon: "box",
  entityIcons: %(entityIcons)s,
  iconRules: [["dot", "\\\\bspot\\\\b"]],
};
"""
GOOD = {"control": 'h.rect(-30, -110, 60, 110, 3, h.C.worker)', "entityIcons": '{ "Order Book": "dot" }'}

CHOICE_JS = r"""
const C = require(process.argv[1]);
const F = C.load(require(process.argv[2]));
const names = JSON.parse(require("fs").readFileSync(0, "utf8"));
console.log(JSON.stringify(names.map(F.iconChoice)));
"""

THROWS_JS = r"""
const C = require(process.argv[1]);
const F = C.load(require(process.argv[2]));
const calls = [() => F.figure("dragon"), () => F.itemBadge("box", "sideways"), () => C.messageToken("shout"),
               () => C.load({ format: "something else" })];
console.log(JSON.stringify(calls.map(c => { try { c(); return false; } catch (e) { return true; } })));
"""


def node(script, set_file, stdin=""):
    res = subprocess.run([NODE, "-e", script, str(check_figures.CORE), str(set_file)], input=stdin,
                         capture_output=True, text=True, timeout=60)
    if res.returncode != 0:
        raise AssertionError(res.stderr)
    return json.loads(res.stdout)


class SetFiles:
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write_set(self, name="set.js", **change):
        fields = dict(GOOD, **change)
        path = self.tmp / name
        path.write_text(SET_TEMPLATE % fields, encoding="utf-8")
        return path


@unittest.skipUnless(NODE, "node is not installed")
class DefaultSetTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = check_figures.draw(check_figures.DEFAULT_SET)

    def test_default_set_meets_the_contract(self):
        self.assertEqual(check_figures.check(self.doc), [])

    def test_five_figures_one_per_stereotype_and_role(self):
        self.assertEqual(list(self.doc["figures"]), ["person", "team", "boundary", "control", "entity"])

    def test_input_and_deliverable_differ_in_shape_not_only_colour(self):
        for kind in self.doc["icons"]:
            with self.subTest(kind):
                shapes = {r: check_figures.parse(self.doc["badges"][f"{kind}/{r}"]) for r in ("in", "out", "carry")}
                self.assertEqual(shapes["in"][0].tag.split("}")[1], "circle")
                self.assertEqual(shapes["out"][0].tag.split("}")[1], "rect")
                self.assertIn("stroke-dasharray", shapes["carry"][0].attrib)
                self.assertNotIn("stroke-dasharray", shapes["out"][0].attrib)
                self.assertGreater(len(shapes["out"]), len(shapes["in"]))  # the "+" tab

    def test_entity_shows_its_own_icon(self):
        for kind, icon in self.doc["icons"].items():
            with self.subTest(kind):
                self.assertIn(icon, self.doc["entities"][kind])


@unittest.skipUnless(NODE, "node is not installed")
class ContractTest(SetFiles, unittest.TestCase):
    def test_valid_set_passes(self):
        self.assertEqual(check_figures.check(check_figures.draw(self.write_set())), [])

    def test_missing_figure_is_reported(self):
        path = self.tmp / "set.js"
        path.write_text((SET_TEMPLATE % GOOD).replace("    team:", "    teem:"), encoding="utf-8")
        self.assertIn("figures.team is missing", check_figures.check(check_figures.draw(path)))

    def test_colour_outside_the_tokens_is_reported(self):
        found = check_figures.check(check_figures.draw(self.write_set(control='h.rect(-30, -110, 60, 110, 3, "#FF0000")')))
        self.assertTrue(any("figure control" in p and "page token" in p for p in found), found)

    def test_figure_outside_its_box_is_reported(self):
        found = check_figures.check(check_figures.draw(self.write_set(control='h.rect(-30, -110, 60, 120, 3, h.C.worker)')))
        self.assertTrue(any(p.startswith("figure control: outside its box") for p in found), found)

    def test_entity_mapped_to_a_missing_icon_is_reported(self):
        found = check_figures.check(check_figures.draw(self.write_set(entityIcons='{ "Order Book": "star" }')))
        self.assertTrue(any('"Order Book"' in p and '"star"' in p for p in found), found)

    def test_icon_choice_listed_then_rule_then_default(self):
        got = node(CHOICE_JS, self.write_set(), json.dumps(["Order Book", "Blue Spot", "Invoice"]))
        self.assertEqual(got, [{"kind": "dot", "by": "listed"}, {"kind": "dot", "by": "rule"}, {"kind": "box", "by": "default"}])

    def test_unknown_kinds_and_bad_sets_are_refused(self):
        self.assertEqual(node(THROWS_JS, self.write_set()), [True, True, True, True])


@unittest.skipUnless(NODE, "node is not installed")
class ModelCoverageTest(SetFiles, unittest.TestCase):
    def make_orgmodel(self):
        model = self.tmp / "orgModel" / "01"
        model.mkdir(parents=True)
        (model / "collaboration.md").write_text(textwrap.dedent("""\
            ```mermaid
            sequenceDiagram
                participant Clerk@{ "type": "actor", "label": "Clerk" }
                participant OrderBook@{ "type": "entity", "label": "Order Book" }
                participant Invoice@{ "type": "entity" }
            ```
            """), encoding="utf-8")
        return model.parent

    def test_entities_are_read_from_every_diagram(self):
        self.assertEqual(check_figures.model_entities(self.make_orgmodel()), ["Invoice", "Order Book"])

    def test_strict_fails_on_an_entity_not_listed(self):
        orgmodel, path = self.make_orgmodel(), self.write_set()
        full = self.write_set("full.js", entityIcons='{ "Order Book": "dot", "Invoice": "box" }')
        with redirect_stdout(io.StringIO()) as out:
            self.assertEqual(check_figures.main([str(path), "--orgmodel", str(orgmodel)]), 0)
            self.assertEqual(check_figures.main([str(path), "--orgmodel", str(orgmodel), "--strict"]), 1)
            self.assertEqual(check_figures.main([str(full), "--orgmodel", str(orgmodel), "--strict"]), 0)
        self.assertIn("WARNING not listed in entityIcons, icon by default: Invoice (box)", out.getvalue())


@unittest.skipUnless(NODE, "node is not installed")
class FigureSheetTest(SetFiles, unittest.TestCase):
    def test_sheet_embeds_core_set_tokens_and_entities(self):
        html = build_figure_sheet.build(self.write_set(), ["Order Book"])
        self.assertNotIn("/*__", html)
        self.assertIn("FigureCore", html)
        self.assertIn('"Test set"', html)
        self.assertIn('["Order Book"]', html)
        self.assertIn('prefers-color-scheme: dark', html)

    def test_broken_set_is_refused(self):
        with self.assertRaises(ValueError):
            build_figure_sheet.build(self.write_set(entityIcons='{ "Order Book": "star" }'), [])


if __name__ == "__main__":
    unittest.main()
