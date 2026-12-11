"""Tests for the Org Model Map page: build_map_page.py and the scene layout in assets/map-scene.js.

Scene tests run map-scene.js under Node.js and skip when `node` is not installed.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[3]
ASSETS = HERE.parent / "assets"
sys.path.insert(0, str(HERE))

from build_map_data import build  # noqa: E402
from build_map_page import main as page_main, render_page  # noqa: E402
from test_build_map_data import make_orgmodel  # noqa: E402

NODE = shutil.which("node")
SAMPLE = REPO_ROOT / "OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/sample-map-data.json"
SCENES_JS = """
const S = require(process.argv[1]);
const data = JSON.parse(require("fs").readFileSync(0, "utf8"));
const ix = S.index(data);
const out = {};
for (const l of data.levels) out[l.level] = S.levelScene(ix, l.level, 1000, 700);
process.stdout.write(JSON.stringify(out));
"""


def scenes(doc):
    """Scene of every level, computed by map-scene.js."""
    res = subprocess.run([NODE, "-e", SCENES_JS, str(ASSETS / "map-scene.js")], input=json.dumps(doc),
                         capture_output=True, text=True, check=True)
    return {int(k): v for k, v in json.loads(res.stdout).items()}


class SceneChecks:
    """Checks shared by every data set (T10 criteria 1 and 2)."""

    def check_level(self, doc, level, scene):
        M = {m["id"]: m for m in doc["models"]}
        E = {e["id"]: e for e in doc["entities"]}
        models = next(lv["models"] for lv in doc["levels"] if lv["level"] == level)
        self.assertEqual(sorted(b["model"] for b in scene["bubbles"]), sorted(models))
        self.assertEqual(sorted(b["id"] for b in scene["boxes"]), sorted(x for m in models for x in M[m]["boundaries"]))
        self.assertEqual(sorted(e["id"] for e in scene["entities"]), sorted(x for m in models for x in M[m]["entities"]))
        self.assertEqual(sorted(s["model"] for s in scene["submodels"]), sorted(c for m in models for c in M[m]["children"]))
        drawn = {e["id"] for e in scene["entities"]}
        in_lines = {r for ln in scene["lines"] for r in ln["relationships"]}
        for r in doc["relationships"]:
            if r["source_entity"] in drawn and r["target_entity"] in drawn and r["source_entity"] != r["target_entity"]:
                self.assertIn(r["id"], in_lines, f"level {level}: no line for {r['id']}")
        for ln in scene["lines"]:
            self.assertTrue("entity" in (ln["a"]["kind"], ln["b"]["kind"]), ln["key"])
            for end in (ln["a"], ln["b"]):
                if end["kind"] == "entity":
                    self.assertIn(end["key"], drawn)
            for rid in ln["relationships"]:
                r = next(x for x in doc["relationships"] if x["id"] == rid)
                self.assertTrue(r["source_entity"] in drawn or r["target_entity"] in drawn)
        # each relationship is in at most one line
        self.assertEqual(len(in_lines), sum(len(ln["relationships"]) for ln in scene["lines"]))
        for e in scene["entities"]:
            if e["boundary"]:
                box = next(b for b in scene["boxes"] if b["id"] == e["boundary"])
                self.assertTrue(box["x"] <= e["x"] <= box["x"] + box["w"] and box["y"] <= e["y"] <= box["y"] + box["h"],
                                f"{e['id']} is drawn outside its boundary")
            self.assertEqual(e["boundary"], E[e["id"]]["boundary"])


@unittest.skipUnless(NODE, "Node.js is not installed")
class SampleSceneTest(SceneChecks, unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not SAMPLE.is_file():
            raise unittest.SkipTest("PRJ-08 sample data not present")
        cls.doc = json.loads(SAMPLE.read_text(encoding="utf-8"))
        cls.scenes = scenes(cls.doc)

    def test_every_level(self):
        for level, scene in self.scenes.items():
            with self.subTest(level=level):
                self.check_level(self.doc, level, scene)

    def test_cross_boundary_and_submodel_lines(self):
        lines = {ln["key"]: ln for ln in self.scenes[1]["lines"]}
        # Order Store -> Shipment crosses boundaries inside Order Fulfilment
        self.assertIn("entity:order-fulfilment/OrderStore|entity:order-fulfilment/Shipment", lines)
        # Order Store -> Price Rules (two levels down) points at the Order Handling submodel icon
        self.assertIn("entity:order-fulfilment/OrderStore|model:order-fulfilment/Orders", lines)
        # level 2: Check Result -> Stock Item joins the two sibling bubbles
        keys = {ln["key"] for ln in self.scenes[2]["lines"]}
        self.assertIn("entity:order-fulfilment/CheckResult|entity:order-fulfilment/StockItem", keys)

    def test_level_zero_is_the_organisation(self):
        scene = self.scenes[0]
        self.assertEqual([b["model"] for b in scene["bubbles"]], ["organisation"])
        self.assertEqual(len(scene["submodels"]), 3)
        self.assertEqual(scene["entities"], [])


@unittest.skipUnless(NODE, "Node.js is not installed")
class RealSceneTest(SceneChecks, unittest.TestCase):
    """Real orgModel: process 01's diagram has actor, boundary, control and entity participants."""

    def test_only_business_entities_are_drawn(self):
        org = REPO_ROOT / "OrgDocument/orgModel"
        doc, _ = build(org)
        all_scenes = scenes(doc)
        for level, scene in all_scenes.items():
            with self.subTest(level=level):
                self.check_level(doc, level, scene)
        meta = json.loads((org / "01 - Skill Development Process/hierarchy-metadata.json").read_text(encoding="utf-8"))
        types = {n["type"] for n in meta["nodes"].values()}
        self.assertTrue({"actor", "boundary", "control", "entity"} <= types)
        drawn = {e["id"] for s in all_scenes.values() for e in s["entities"]}
        entity_nodes = {f"skill-development-process/{k}" for k, n in meta["nodes"].items() if n["type"] == "entity"}
        others = {f"skill-development-process/{k}" for k, n in meta["nodes"].items() if n["type"] != "entity"}
        self.assertEqual(drawn & (entity_nodes | others), entity_nodes)


@unittest.skipUnless(NODE, "Node.js is not installed")
class FixtureSceneTest(SceneChecks, unittest.TestCase):
    def test_fixture_levels(self):
        with tempfile.TemporaryDirectory() as tmp:
            doc, _ = build(make_orgmodel(tmp), now="x")
        for level, scene in scenes(doc).items():
            with self.subTest(level=level):
                self.check_level(doc, level, scene)


class PageTest(unittest.TestCase):
    def test_page_embeds_data_and_scripts(self):
        with tempfile.TemporaryDirectory() as tmp:
            doc, _ = build(make_orgmodel(tmp), now="x")
            doc["models"][0]["name"] = "Tricky </script> name"
            html = render_page(doc)
        m = re.search(r'<script type="application/json" id="org-model-map-data">(.*?)</script>', html, re.S)
        self.assertIsNotNone(m)
        self.assertEqual(json.loads(m.group(1)), doc)
        self.assertNotIn("__MAP_", html)
        self.assertIn("levelScene", html)
        self.assertIn("showLevel", html)
        self.assertNotRegex(html, r'<(script|link)[^>]+(src|href)=')  # self-contained

    def test_cli_rejects_invalid_data(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.json"
            bad.write_text(json.dumps({"format": "org-model-map"}))
            import contextlib
            import io
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(page_main(["--data", str(bad), "--out", str(Path(tmp) / "p.html")]), 1)
            self.assertFalse((Path(tmp) / "p.html").exists())


if __name__ == "__main__":
    unittest.main()
