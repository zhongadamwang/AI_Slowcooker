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
from test_build_map_data import make_orgmodel, make_owned_orgmodel  # noqa: E402

NODE = shutil.which("node")
REAL = REPO_ROOT / "OrgDocument/orgModel"  # this repository's orgModel; tests that read it skip when it is absent
HAS_REAL = (REAL / "hierarchy-index.json").is_file()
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


OWNED_FOCUS_JS = """
const S = require(process.argv[1]);
const [data, focus] = JSON.parse(require("fs").readFileSync(0, "utf8"));
const ix = S.index(data);
const sc = S.focusScene(ix, focus, 1000, 700);
const cards = (data.placeholders || []).map(p => S.placeholderCard(ix, p.id));
const ecards = data.entities.map(e => S.entityCard(ix, e.id));
process.stdout.write(JSON.stringify({scene: sc, cards, ecards}));
"""


@unittest.skipUnless(NODE, "Node.js is not installed")
class OwnershipSceneTest(SceneChecks, unittest.TestCase):
    """PRJ-11 T10: a planned control is drawn as a placeholder, owned entities beneath their owner."""

    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.doc, _ = build(make_owned_orgmodel(tmp.name), now="x")
        cls.E = {e["id"]: e for e in cls.doc["entities"]}

    def focus(self, mid):
        res = subprocess.run([NODE, "-e", OWNED_FOCUS_JS, str(ASSETS / "map-scene.js")], input=json.dumps([self.doc, mid]),
                             capture_output=True, text=True, check=True)
        return json.loads(res.stdout)

    def test_levels_still_hold(self):
        for level, scene in scenes(self.doc).items():
            self.check_level(self.doc, level, scene)
            self.assertEqual(sorted(p["id"] for p in scene["placeholders"]),
                             sorted(p["id"] for p in self.doc["placeholders"]
                                    if any(b["model"] == p["model"] for b in scene["bubbles"])))

    def test_placeholder_with_its_owned_entity_beneath(self):
        [ph] = self.doc["placeholders"]
        out = self.focus(ph["model"])
        [p] = out["scene"]["placeholders"]
        self.assertEqual(p["id"], ph["id"])
        rules = next(e for e in out["scene"]["entities"] if self.E[e["id"]]["placed_under"] == ph["id"])
        self.assertEqual(rules["under"], ph["id"])
        self.assertGreater(rules["y"] - rules["h"] / 2, p["y"] + p["r"], "the owned entity is not beneath its owner")
        self.assertLess(abs(rules["x"] - p["x"]), 1)
        self.assertIn({"entity": rules["id"], "owner": ph["id"]},
                      [{"entity": o["entity"], "owner": o["owner"]} for o in out["scene"]["owned"]])
        [card] = out["cards"]
        self.assertEqual((card["title"], card["rationale"], card["owned"]),
                         ("Calculator", "Pricing rules change next quarter", ["Rule Set"]))

    def test_entity_under_its_submodel(self):
        out = self.focus("order-process")
        sub = next(s for s in out["scene"]["submodels"] if s["model"] == "order-process/Orders")
        cat = next(e for e in out["scene"]["entities"] if e["id"] == "order-process/Catalog")
        self.assertEqual(cat["under"], "order-process/Orders")
        self.assertGreater(cat["y"] - cat["h"] / 2, sub["y"] + sub["r"])
        inv = next(e for e in out["scene"]["entities"] if e["id"] == "order-process/Invoice")
        self.assertIsNone(inv["under"])
        card = next(c for c in out["ecards"] if c["title"] == "Product Catalog")
        self.assertEqual(card["owner"], "Order Handling Boundary")

    def test_format_2_0_data_draws(self):
        doc = json.loads(json.dumps(self.doc))
        doc["format_version"] = "2.0"
        doc.pop("placeholders")
        for m in doc["models"]:
            m.pop("placeholders")
        for e in doc["entities"]:
            e.pop("owner"), e.pop("placed_under")
        for level, scene in scenes(doc).items():
            self.check_level(doc, level, scene)
            self.assertEqual(scene["placeholders"], [])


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
    """Real orgModel: every process draws its entity participants and nothing else."""

    @unittest.skipUnless(HAS_REAL, "no orgModel in this repository")
    def test_only_business_entities_are_drawn(self):
        org = REAL
        doc, _ = build(org)
        all_scenes = scenes(doc)
        for level, scene in all_scenes.items():
            with self.subTest(level=level):
                self.check_level(doc, level, scene)
        # Every process in the index, so the test does not depend on which processes this orgModel has.
        index = json.loads((org / "hierarchy-index.json").read_text(encoding="utf-8"))
        drawn = {e["id"] for s in all_scenes.values() for e in s["entities"]}
        if not index["processes"]:
            self.skipTest("no process in this orgModel")
        for process in index["processes"]:
            meta = json.loads((org / process["metadata"]).read_text(encoding="utf-8"))
            pid = meta["root_process"]["id"]
            entity_nodes = {f"{pid}/{k}" for k, n in meta["nodes"].items() if n["type"] == "entity"}
            others = {f"{pid}/{k}" for k, n in meta["nodes"].items() if n["type"] != "entity"}
            with self.subTest(process=process["folder"]):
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
const [data, w, h] = JSON.parse(require("fs").readFileSync(0, "utf8"));
const ix = S.index(data);
const out = {};
for (const m of data.models) out[m.id] = S.focusScene(ix, m.id, w, h);
process.stdout.write(JSON.stringify(out));
"""


def focus_scenes(doc, width=1000, height=700):
    res = subprocess.run([NODE, "-e", FOCUS_JS, str(ASSETS / "map-scene.js")], input=json.dumps([doc, width, height]),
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
                # the focused model's boxes are drawn; a ring holds only its name
                self.assertEqual({x["id"] for x in scene["boxes"]}, set(M[f]["boundaries"]))
                focus = big[0]
                for b in scene["bubbles"]:
                    if b["role"] != "focus":  # rings stay outside the focused model's outline
                        self.assertTrue(abs(b["x"] - focus["x"]) >= (b["w"] + focus["w"]) / 2 or
                                        abs(b["y"] - focus["y"]) >= (b["h"] + focus["h"]) / 2, b["model"])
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
        if HAS_REAL:
            real, _ = build(REAL)
            self.check_focus(real, focus_scenes(real))


def overlap(p, q, pad=0):
    return (p["x"] < q["x"] + q["w"] + pad and p["x"] + p["w"] + pad > q["x"]
            and p["y"] < q["y"] + q["h"] + pad and p["y"] + p["h"] + pad > q["y"])


class GhostChecks:
    """T13: ghost chips (I-7), names in words, and submodel names kept inside their cell."""

    def check_ghosts(self, doc, scenes, width=1000, height=700):
        E = {e["id"]: e for e in doc["entities"]}
        for f, scene in scenes.items():
            with self.subTest(focus=f):
                pills = {e["id"]: e for e in scene["entities"] if e["model"] == f and not e["dot"]}
                want = {}
                for r in doc["relationships"]:
                    if bool(r["source_entity"]) == bool(r["target_entity"]):
                        continue
                    eid = r["source_entity"] or r["target_entity"]
                    cls = r["target_class"] if r["source_entity"] else r["source_class"]
                    if eid in pills and cls:
                        want.setdefault(f"{eid}|{cls}", []).append(r["id"])
                ghosts = scene["ghosts"]
                self.assertEqual({g["key"]: sorted(g["relationships"]) for g in ghosts},
                                 {k: sorted(v) for k, v in want.items()})
                rects = [{"x": g["x"] - g["w"] / 2, "y": g["y"] - g["h"] / 2, "w": g["w"], "h": g["h"]} for g in ghosts]
                boxes = scene["boxes"]
                pill_rects = [{"x": e["x"] - e["w"] / 2, "y": e["y"] - e["h"] / 2, "w": e["w"], "h": e["h"]} for e in pills.values()]
                for g, rect in zip(ghosts, rects):
                    self.assertNotRegex(g["name"], r"[a-z][A-Z]")  # in words, not a raw class name (R-019)
                    self.assertGreaterEqual(rect["x"], 0)
                    self.assertLessEqual(rect["x"] + rect["w"], width)
                    self.assertGreaterEqual(rect["y"], 0)
                    self.assertLessEqual(rect["y"] + rect["h"], height)
                    own = E[g["entity"]]["boundary"]
                    for b in boxes:
                        if b["id"] == own:
                            self.assertFalse(overlap(rect, b), f"{g['key']} covers its own boundary")
                for i, p in enumerate(rects):
                    for q in rects[i + 1:]:
                        self.assertFalse(overlap(p, q), "two ghost chips overlap")
                    for q in pill_rects:
                        self.assertFalse(overlap(p, q), "a ghost chip covers an entity")
                for sm in scene["submodels"]:
                    if sm["labelled"] and sm["parent"] == f:
                        box = next((b for b in boxes if b["id"] == M_boundary(doc, sm["model"])), None)
                        if box:  # the icon, its name inside it, stays inside the box
                            self.assertLessEqual(sm["y"] + sm["h"] / 2, box["y"] + box["h"], sm["model"])
                            self.assertGreaterEqual(sm["y"] - sm["h"] / 2, box["y"], sm["model"])


def M_boundary(doc, mid):
    return next(m["boundary"] for m in doc["models"] if m["id"] == mid)


WORDS_JS = """
const S = require(process.argv[1]);
const names = JSON.parse(require("fs").readFileSync(0, "utf8"));
process.stdout.write(JSON.stringify([names.map(S.words), ["ProcessNode[]", "List~Step~", "String", "AssessmentType", null].map(S.typeWords)]));
"""


@unittest.skipUnless(NODE, "Node.js is not installed")
class GhostTest(GhostChecks, unittest.TestCase):
    def test_words(self):
        names = ["PackageReview", "SCMControlSystem", "EServiceExpress", "HTTPRequest", "order_line", "Ledger"]
        res = subprocess.run([NODE, "-e", WORDS_JS, str(ASSETS / "map-scene.js")], input=json.dumps(names),
                             capture_output=True, text=True, check=True)
        got_words, got_types = json.loads(res.stdout)
        self.assertEqual(got_words, ["Package Review", "SCM Control System", "EService Express",
                                     "HTTP Request", "order line", "Ledger"])
        self.assertEqual(got_types, ["list of Process Node", "list of Step", "String", "Assessment Type", ""])

    def test_chip_of_a_defined_class_names_its_home(self):
        with tempfile.TemporaryDirectory() as tmp:
            doc, _ = build(make_owned_orgmodel(tmp), now="x")
        doc["class_homes"] = sorted(doc["class_homes"] + [{"class": "RushOrder", "process": "order-process",
                                                           "model": "order-process"}], key=lambda h: (h["process"], h["class"]))
        chips = [g for s in focus_scenes(doc).values() for g in s["ghosts"]]
        self.assertEqual({g["cls"]: g["home"] for g in chips if g["cls"] in ("RushOrder", "Customer")},
                         {"RushOrder": next(m["name"] for m in doc["models"] if m["id"] == "order-process"), "Customer": None})

    def test_sample_fixture_and_real(self):
        docs = []
        if SAMPLE.is_file():
            docs.append(json.loads(SAMPLE.read_text(encoding="utf-8")))
        with tempfile.TemporaryDirectory() as tmp:
            docs.append(build(make_orgmodel(tmp), now="x")[0])
        if HAS_REAL:
            docs.append(build(REAL)[0])
        test_tree = REPO_ROOT / "OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel"
        if (test_tree / "hierarchy-index.json").is_file():
            docs.append(build(test_tree, repo_root=REPO_ROOT)[0])
        total = 0
        for doc in docs:
            scenes = focus_scenes(doc)
            self.check_ghosts(doc, scenes)
            total += sum(len(s["ghosts"]) for s in scenes.values())
        self.assertGreater(total, 0)  # the real and test models have one-ended relationships

    @unittest.skipUnless(HAS_REAL, "no orgModel in this repository")
    def test_cards_use_words(self):
        doc = build(REAL)[0]
        out = picks(doc)
        for card in out["cards"].values():
            for rel in card["relationships"]:
                for side in ("source", "target"):
                    # a raw class name is one unbroken PascalCase word; "GitHub Issue" is in words
                    self.assertNotRegex(rel[side], r"^[A-Z][a-z]+[A-Z][A-Za-z]*$", rel)


PICK_JS = """
const S = require(process.argv[1]);
const data = JSON.parse(require("fs").readFileSync(0, "utf8"));
const ix = S.index(data);
const cards = {};
for (const e of data.entities) cards[e.id] = S.entityCard(ix, e.id);
const lines = [];
const scenes = data.models.map(m => S.focusScene(ix, m.id, 1000, 700))
  .concat(data.levels.map(l => S.levelScene(ix, l.level, 1000, 700)));
for (const sc of scenes) for (const ln of sc.lines)
  lines.push({ focus: sc.focus, line: ln, hl: S.highlightFor(ix, ln), card: S.lineCard(ix, ln, sc.focus),
               boxes: sc.boxes.map(b => b.id), bubbles: sc.bubbles.map(b => b.model) });
process.stdout.write(JSON.stringify({ cards, lines }));
"""


def picks(doc):
    res = subprocess.run([NODE, "-e", PICK_JS, str(ASSETS / "map-scene.js")], input=json.dumps(doc),
                         capture_output=True, text=True, check=True)
    return json.loads(res.stdout)


class PickChecks:
    """T12: entity properties (criterion 1) and cross-boundary highlighting (criteria 3 and 4)."""

    def check_picks(self, doc):
        from build_map_data import parse_class_diagrams
        out = picks(doc)
        E = {e["id"]: e for e in doc["entities"]}
        R = {r["id"]: r for r in doc["relationships"]}
        M = {m["id"]: m for m in doc["models"]}
        from_file = 0
        for eid, card in out["cards"].items():
            e = E[eid]
            self.assertEqual([{k: p[k] for k in ("name", "type")} for p in card["properties"]],
                             [{"name": p["name"], "type": p["type"] or ""} for p in e["properties"]])
            src = REPO_ROOT / e["class_source"] if e["class_source"] else None
            if src and src.is_file():  # independent of the builder: read the class from the domain model
                classes, _, _ = parse_class_diagrams(src.read_text(encoding="utf-8"))
                self.assertEqual([p["name"] for p in card["properties"]], [p["name"] for p in classes[e["class"]]["properties"]])
                from_file += 1
            elif not e["class"]:
                self.assertEqual(card["properties"], [])
        for item in out["lines"]:
            ln, hl = item["line"], item["hl"]
            rels = [R[x] for x in ln["relationships"]]
            crossing = [r for r in rels if r["cross_boundary"]]
            want = {E[x]["boundary"] for r in crossing for x in (r["source_entity"], r["target_entity"]) if E[x]["boundary"]}
            self.assertEqual(set(hl["boxes"]), want, ln["key"])
            if not crossing:
                self.assertEqual(hl, {"boxes": [], "models": []})
                self.assertIsNotNone(item["card"]["sameBoundary"])
            else:
                self.assertTrue(item["card"]["crossing"])
                ends = {e["key"] for e in (ln["a"], ln["b"]) if e["kind"] == "model"}
                self.assertEqual(set(hl["models"]), ends)
                for b in hl["boxes"]:  # a highlighted box is drawn, or the ring holding it is highlighted
                    self.assertTrue(b in item["boxes"] or hl["models"], b)
            # the card says each relationship once, even when several domain models state it
            texts = {json.dumps(t, sort_keys=True) for t in item["card"]["relationships"]}
            self.assertEqual(len(texts), len(item["card"]["relationships"]))
            self.assertLessEqual(len(texts), len(rels))
            # green (inside) exactly when both ends are drawn in the same bubble
            bubble = lambda end: (E[end["key"]]["model"] if end["kind"] == "entity"
                                  else end["key"] if end["key"] in item["bubbles"] else M[end["key"]]["parent"])
            self.assertEqual(ln["inside"], bubble(ln["a"]) == bubble(ln["b"]), ln["key"])
        return out, from_file


@unittest.skipUnless(NODE, "Node.js is not installed")
class PickTest(PickChecks, unittest.TestCase):
    def test_sample(self):
        if not SAMPLE.is_file():
            self.skipTest("PRJ-08 sample data not present")
        out, _ = self.check_picks(json.loads(SAMPLE.read_text(encoding="utf-8")))
        card = out["cards"]["order-fulfilment/Discount"]
        self.assertEqual([(p["name"], p["typeLabel"]) for p in card["properties"]], [("percent", "Decimal"), ("valid_until", "Date")])
        pricing = {i["line"]["key"]: i["hl"] for i in out["lines"] if i["focus"] == "order-fulfilment/Pricing"}
        self.assertEqual(sorted(pricing["entity:order-fulfilment/Discount|model:order-fulfilment/Warehouse"]["boxes"]),
                         ["order-fulfilment/Pricing#Price Rules", "order-fulfilment/Warehouse#Dispatch"])
        self.assertEqual(pricing["entity:order-fulfilment/Discount|entity:order-fulfilment/Rules"]["boxes"], [])

    def test_fixture_and_real(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_orgmodel(tmp)
            doc, _ = build(root, repo_root=tmp, now="x")
            global REPO_ROOT
            saved, REPO_ROOT = REPO_ROOT, Path(tmp)
            try:
                _, n_fixture = self.check_picks(doc)
            finally:
                REPO_ROOT = saved
        if HAS_REAL:
            real, _ = build(REAL, repo_root=REPO_ROOT)
            _, n_real = self.check_picks(real)
            self.assertGreaterEqual(n_real, 2)  # Hierarchy Metadata and Assessment Report


def hub_doc():
    """A model with one box of four entities, one of them (Hub) related to the other three, which relate to each other
    in a row, and a second box whose entity relates to one of them: in one column, every line would run down the
    middle through the entities between its ends."""
    names = ["Hub", "Alpha", "Beta", "Gamma"]
    ents = [{"id": f"p/{n}", "name": n, "model": "p/M", "boundary": "p/M#Work", "participant": n, "class": n, "class_source": None,
             "properties": [], "operations": [], "owner": None, "placed_under": None} for n in names]
    ents.append(dict(ents[0], id="p/Remote", name="Remote", boundary="p/M#Other", participant="Remote", **{"class": "Remote"}))
    pairs = [("Hub", "Alpha"), ("Hub", "Beta"), ("Hub", "Gamma"), ("Alpha", "Beta"), ("Beta", "Gamma"), ("Gamma", "Remote")]
    rels = [{"id": f"r{i}", "model": "p/M", "kind": "association", "label": "uses", "source_class": a, "target_class": b,
             "source_cardinality": None, "target_cardinality": None, "source_entity": f"p/{a}", "target_entity": f"p/{b}",
             "cross_boundary": b == "Remote", "cross_model": False} for i, (a, b) in enumerate(pairs)]
    model = lambda mid, name, level, parent, children, **kw: dict({"id": mid, "name": name, "process": "p", "level": level, "parent": parent,  # noqa: E731
                                                                   "children": children, "boundary": None, "diagram": None, "domain_model": None,
                                                                   "boundaries": [], "entities": [], "placeholders": [], "linked_models": []}, **kw)
    return {"format": "org-model-map", "format_version": "2.2", "generated_at": "", "sources": [],
            "models": [model("org", "Organisation", 0, None, ["p"], process=None), model("p", "Process", 1, "org", ["p/M"]),
                       model("p/M", "Work Boundary", 2, "p", [], boundaries=["p/M#Work", "p/M#Other"], entities=[e["id"] for e in ents])],
            "levels": [{"level": 0, "models": ["org"]}, {"level": 1, "models": ["p"]}, {"level": 2, "models": ["p/M"]}],
            "boundaries": [{"id": "p/M#Work", "model": "p/M", "label": "Work", "color": None, "entities": [e["id"] for e in ents[:4]]},
                           {"id": "p/M#Other", "model": "p/M", "label": "Other", "color": None, "entities": ["p/Remote"]}],
            "entities": ents, "relationships": rels, "placeholders": [], "class_homes": [], "warnings": []}


def passes_through(a, b, o):
    """Does the straight segment a-b cross the inside of rectangle o (centre x, y, size w, h)?"""
    for i in range(2, 98):
        x, y = a["x"] + (b["x"] - a["x"]) * i / 100, a["y"] + (b["y"] - a["y"]) * i / 100
        if abs(x - o["x"]) < o["w"] / 2 and abs(y - o["y"]) < o["h"] / 2:
            return True
    return False


@unittest.skipUnless(NODE, "Node.js is not installed")
class LayoutTest(unittest.TestCase):
    """Models are rounded rectangles; entities in a box are placed so that lines between them stay clear."""

    def check_clear(self, scene):
        pills = [e for e in scene["entities"] if not e["dot"]]
        for ln in scene["lines"]:
            ends = {ln["a"]["key"], ln["b"]["key"]}
            for o in pills:
                if o["id"] not in ends:
                    self.assertFalse(passes_through(ln["from"], ln["to"], o), f"{ln['key']} runs through {o['id']}")
            for end, p in ((ln["a"], ln["from"]), (ln["b"], ln["to"])):  # a line starts at its entity's edge
                if end["kind"] == "entity":
                    e = next(x for x in pills if x["id"] == end["key"])
                    on_side = abs(abs(p["x"] - e["x"]) - e["w"] / 2) < 0.5 or abs(abs(p["y"] - e["y"]) - e["h"] / 2) < 0.5
                    self.assertTrue(on_side, f"{ln['key']} does not start at the edge of {e['id']}")

    def test_linked_entities_are_not_stacked_in_one_column(self):
        doc = hub_doc()
        for width, height in ((958, 796), (1300, 900), (760, 640)):
            with self.subTest(size=(width, height)):
                scene = focus_scenes(doc, width, height)["p/M"]
                work = [e for e in scene["entities"] if e["boundary"] == "p/M#Work"]
                self.assertGreater(len({round(e["x"]) for e in work}), 1, "all in one column")
                self.check_clear(scene)
                focus = next(b for b in scene["bubbles"] if b["role"] == "focus")
                for e in scene["entities"]:  # inside the focused model's outline
                    self.assertLessEqual(abs(e["x"] - focus["x"]) + e["w"] / 2, focus["w"] / 2)
                    self.assertLessEqual(abs(e["y"] - focus["y"]) + e["h"] / 2, focus["h"] / 2)

    def test_real_levels_keep_lines_between_entities_clear(self):
        if not HAS_REAL:
            self.skipTest("this repository's orgModel is not present")
        real, _ = build(REAL)
        for f, scene in focus_scenes(real).items():
            with self.subTest(focus=f):
                scene["lines"] = [ln for ln in scene["lines"] if ln["a"]["kind"] == ln["b"]["kind"] == "entity"]
                self.check_clear(scene)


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
        self.assertIn("highlightFor", html)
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


def embedded(html_path):
    """The map data embedded in a written page."""
    html = Path(html_path).read_text(encoding="utf-8")
    m = re.search(r'<script type="application/json" id="org-model-map-data">(.*?)</script>', html, re.S)
    return json.loads(m.group(1).replace("<\\/", "</"))


class NavigatorLinkTest(unittest.TestCase):
    """The map and the Process Navigator name a model by its folder relative to the orgModel ("01", "01/03")."""

    FOLDERS_JS = r"""
    const S = require(process.argv[1]);
    const data = JSON.parse(require("fs").readFileSync(0, "utf8"));
    const folders = S.modelFolders(data);
    console.log(JSON.stringify({ folders, back: Object.values(folders).map(f => S.modelForFolder(data, f)),
                                 none: S.modelForFolder(data, "99") }));
    """

    @unittest.skipUnless(NODE, "node is not installed")
    def test_models_and_folders_map_both_ways(self):
        with tempfile.TemporaryDirectory() as tmp:
            doc, _ = build(make_orgmodel(tmp), now="x")
        res = subprocess.run([NODE, "-e", self.FOLDERS_JS, str(ASSETS / "map-scene.js")], input=json.dumps(doc),
                             capture_output=True, text=True, check=True)
        got = json.loads(res.stdout)
        with_diagram = {m["id"]: m["diagram"] for m in doc["models"] if m.get("diagram")}
        self.assertEqual(set(got["folders"]), set(with_diagram))
        for mid, folder in got["folders"].items():
            self.assertTrue(with_diagram[mid].endswith(f"/{folder}/collaboration.md"))
            self.assertRegex(folder, r"^\d{2}(/\d{2})*$")
        self.assertEqual(got["back"], list(got["folders"]))
        self.assertIsNone(got["none"])

    def test_navigator_address_is_embedded(self):
        with tempfile.TemporaryDirectory() as tmp:
            doc, _ = build(make_orgmodel(tmp), now="x")
        self.assertIn('id="org-model-map-config">{"navigator": "process-navigator.html"}', render_page(doc, "process-navigator.html"))
        self.assertIn('id="org-model-map-config">{"navigator": null}', render_page(doc))

    def test_link_only_when_the_navigator_is_beside_the_map(self):
        import contextlib
        import io
        with tempfile.TemporaryDirectory() as tmp:
            orgmodel = make_orgmodel(tmp)
            out = Path(tmp) / "pages" / "org-model-map.html"
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(page_main(["--orgmodel", str(orgmodel), "--out", str(out)]), 0)
                self.assertIn('{"navigator": null}', out.read_text(encoding="utf-8"))
                (out.parent / "process-navigator.html").write_text("<!doctype html>", encoding="utf-8")
                self.assertEqual(page_main(["--orgmodel", str(orgmodel), "--out", str(out)]), 0)
                self.assertIn('{"navigator": "process-navigator.html"}', out.read_text(encoding="utf-8"))
                self.assertEqual(page_main(["--orgmodel", str(orgmodel), "--out", str(out), "--no-navigator"]), 0)
                self.assertIn('{"navigator": null}', out.read_text(encoding="utf-8"))


class UpdateStepTest(unittest.TestCase):
    """T14: after an entity participant is added to a collaboration.md, one command puts it on the page."""

    def run_page(self, *args):
        import contextlib
        import io
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code = page_main(list(args))
        return code, err.getvalue()

    def test_new_entity_reaches_the_page(self):
        with tempfile.TemporaryDirectory() as tmp:
            orgmodel = make_orgmodel(tmp)  # a fixture, so the test runs without this repository's orgModel
            collab = orgmodel / "01" / "collaboration.md"
            text = collab.read_text(encoding="utf-8")
            collab.write_text(text.replace("AuditLog=entity", "AuditLog=entity, SkillLedger=entity", 1).replace(
                '    participant AuditLog as "Audit Log"\n',
                '    participant AuditLog as "Audit Log"\n    participant SkillLedger as "Skill Ledger"\n', 1), encoding="utf-8")
            self.assertIn("SkillLedger", collab.read_text(encoding="utf-8"))
            page = Path(tmp) / "out" / "org-model-map.html"

            # without the refresh the stale metadata leaves the entity out
            code, _ = self.run_page("--orgmodel", str(orgmodel), "--out", str(page))
            self.assertEqual(code, 0)
            self.assertNotIn("Skill Ledger", [e["name"] for e in embedded(page)["entities"]])

            code, err = self.run_page("--orgmodel", str(orgmodel), "--refresh", "--out", str(page))
            self.assertEqual(code, 0, err)
            names = [e["name"] for e in embedded(page)["entities"]]
            self.assertIn("Skill Ledger", names)
            self.assertIn("Skill Ledger", (orgmodel / "01" / "hierarchy-metadata.json").read_text(encoding="utf-8"))

    def test_refresh_failure_writes_no_page(self):
        with tempfile.TemporaryDirectory() as tmp:
            orgmodel = make_orgmodel(tmp)
            (orgmodel / "01").rename(orgmodel / "01 - Old Name")  # old naming: the refresh refuses it
            page = Path(tmp) / "p.html"
            code, err = self.run_page("--orgmodel", str(orgmodel), "--refresh", "--out", str(page))
            self.assertEqual(code, 1)
            self.assertIn("REFRESH FAILED", err)
            self.assertFalse(page.exists())

    def test_refresh_with_data_is_refused(self):
        import contextlib
        import io
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            page_main(["--data", "x.json", "--refresh", "--out", "p.html"])


if __name__ == "__main__":
    unittest.main()
