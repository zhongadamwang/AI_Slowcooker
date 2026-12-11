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


TREE_JS = """
const S = require(process.argv[1]);
const data = JSON.parse(require("fs").readFileSync(0, "utf8"));
const collapsed = data.models.find(m => m.parent && m.children.length);
const open = new Set(data.models.map(m => m.id).filter(id => id !== collapsed.id));
process.stdout.write(JSON.stringify({ all: S.treeRows(data, null), closed: S.treeRows(data, open), collapsed: collapsed.id,
  ancestors: S.ancestors(data, data.models.filter(m => m.level === Math.max(...data.models.map(x => x.level)))[0].id) }));
"""


@unittest.skipUnless(NODE, "Node.js is not installed")
class TreeTest(unittest.TestCase):
    """T09 criterion 1: the tree shows every model from the data file under its level."""

    def run_tree(self, doc):
        res = subprocess.run([NODE, "-e", TREE_JS, str(ASSETS / "map-scene.js")], input=json.dumps(doc),
                             capture_output=True, text=True, check=True)
        return json.loads(res.stdout)

    def check(self, doc):
        out = self.run_tree(doc)
        M = {m["id"]: m for m in doc["models"]}
        rows = out["all"]
        self.assertEqual(sorted(r["model"] for r in rows), sorted(M))  # every model, once
        self.assertEqual(rows[0]["model"], "organisation")
        pos = {r["model"]: i for i, r in enumerate(rows)}
        for r in rows:
            m = M[r["model"]]
            self.assertEqual(r["level"], m["level"])
            self.assertEqual(r["depth"], m["level"], f"{r['model']} is not indented to its level")
            self.assertEqual(r["entities"], len(m["entities"]))
            if m["parent"]:
                self.assertLess(pos[m["parent"]], pos[r["model"]])
        # collapsing a row hides exactly its descendants
        def desc(mid):
            return [c for k in M[mid]["children"] for c in [k, *desc(k)]]
        hidden = set(desc(out["collapsed"]))
        self.assertTrue(hidden)
        self.assertEqual({r["model"] for r in out["closed"]}, set(M) - hidden)
        anc = out["ancestors"]
        self.assertEqual(anc[-1], "organisation")
        self.assertEqual(len(anc), M[anc[0]]["level"] + 1)

    def test_sample_tree(self):
        if not SAMPLE.is_file():
            self.skipTest("PRJ-08 sample data not present")
        self.check(json.loads(SAMPLE.read_text(encoding="utf-8")))

    def test_fixture_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            doc, _ = build(make_orgmodel(tmp), now="x")
        self.check(doc)


FOCUS_JS = """
const S = require(process.argv[1]);
const data = JSON.parse(require("fs").readFileSync(0, "utf8"));
const ix = S.index(data);
const out = {};
for (const m of data.models) out[m.id] = S.focusScene(ix, m.id, 1000, 700);
process.stdout.write(JSON.stringify(out));
"""


def focus_scenes(doc):
    res = subprocess.run([NODE, "-e", FOCUS_JS, str(ASSETS / "map-scene.js")], input=json.dumps(doc),
                         capture_output=True, text=True, check=True)
    return json.loads(res.stdout)


def chain(M, mid):
    out = []
    while mid:
        out.append(mid)
        mid = M[mid]["parent"]
    return out


def expected_rings(doc, f):
    """DD-011, computed independently of map-scene.js: {model: role}."""
    M = {m["id"]: m for m in doc["models"]}
    E = {e["id"]: e for e in doc["entities"]}
    rings = {}
    if M[f]["parent"]:
        rings[M[f]["parent"]] = "parent"
        for s in M[M[f]["parent"]]["children"]:
            if s != f:
                rings.setdefault(s, "sibling")
    cf = chain(M, f)
    for r in doc["relationships"]:
        ends = [r["source_entity"], r["target_entity"]]
        if None in ends:
            continue
        mine = [E[x]["model"] == f for x in ends]
        if mine[0] == mine[1]:
            continue
        other = E[ends[1] if mine[0] else ends[0]]["model"]
        cx = chain(M, other)
        lca = next(m for m in cx if m in cf)
        if lca == f:
            continue  # drawn inside, as a submodel
        if lca == other:
            rings.setdefault(other, "ancestor")
        else:
            rings.setdefault(cx[cx.index(lca) - 1], "branch")
    return rings


class FocusChecks:
    """T11 criteria 1 and 2 for every model of a data set."""

    def check_focus(self, doc, scenes):
        M = {m["id"]: m for m in doc["models"]}
        E = {e["id"]: e for e in doc["entities"]}
        for f, scene in scenes.items():
            with self.subTest(focus=f):
                big = [b for b in scene["bubbles"] if b["role"] == "focus"]
                self.assertEqual([b["model"] for b in big], [f])
                rings = {b["model"]: b["role"] for b in scene["bubbles"] if b["role"] != "focus"}
                self.assertEqual(rings, expected_rings(doc, f))  # and no other model (R-019)
                for b in scene["bubbles"]:
                    if b["role"] != "focus":
                        self.assertLess(b["r"], big[0]["r"] / 3)  # focused enlarged, related shrunk
                if M[f]["parent"]:
                    parent = next(b for b in scene["bubbles"] if b["role"] == "parent")
                    self.assertLess(parent["y"], big[0]["y"])  # parent ring at the top
                drawn_boxes = {x["id"] for x in scene["boxes"]}
                for shown in [f, *rings]:
                    self.assertLessEqual(set(M[shown]["boundaries"]), drawn_boxes)
                self.assertEqual({s["model"] for s in scene["submodels"] if s["parent"] == f}, set(M[f]["children"]))
                # every relationship of the focused model's entities is on exactly one line
                mine = set(M[f]["entities"])
                want = {r["id"] for r in doc["relationships"]
                        if r["source_entity"] and r["target_entity"] and r["source_entity"] != r["target_entity"]
                        and (r["source_entity"] in mine or r["target_entity"] in mine)}
                got = [rid for ln in scene["lines"] for rid in ln["relationships"]]
                self.assertEqual(sorted(got), sorted(want))
                inside = {s["model"] for s in scene["submodels"] if s["parent"] == f}
                for ln in scene["lines"]:
                    for end in (ln["a"], ln["b"]):
                        if end["kind"] == "entity":
                            self.assertEqual(E[end["key"]]["model"], f)
                        else:
                            self.assertIn(end["key"], set(rings) | inside)


@unittest.skipUnless(NODE, "Node.js is not installed")
class FocusTest(FocusChecks, unittest.TestCase):
    def test_sample_focus(self):
        if not SAMPLE.is_file():
            self.skipTest("PRJ-08 sample data not present")
        doc = json.loads(SAMPLE.read_text(encoding="utf-8"))
        scenes = focus_scenes(doc)
        self.check_focus(doc, scenes)
        roles = {b["model"]: b["role"] for b in scenes["order-fulfilment/Pricing"]["bubbles"]}
        self.assertEqual(roles, {"order-fulfilment/Pricing": "focus", "order-fulfilment/Orders": "parent",
                                 "order-fulfilment/Warehouse": "branch", "order-fulfilment": "ancestor"})
        draft = next(ln for ln in scenes["order-fulfilment/Orders"]["lines"]
                     if ln["key"] == "entity:order-fulfilment/OrderDraft|model:order-fulfilment")
        self.assertEqual(len(draft["relationships"]), 2)  # one line listing both relationships
        self.assertEqual([b["role"] for b in scenes["organisation"]["bubbles"]], ["focus"])

    def test_fixture_and_real_focus(self):
        with tempfile.TemporaryDirectory() as tmp:
            doc, _ = build(make_orgmodel(tmp), now="x")
        self.check_focus(doc, focus_scenes(doc))
        real, _ = build(REPO_ROOT / "OrgDocument/orgModel")
        self.check_focus(real, focus_scenes(real))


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
        self.assertIn("treeRows", html)
        self.assertIn("focusScene", html)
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
