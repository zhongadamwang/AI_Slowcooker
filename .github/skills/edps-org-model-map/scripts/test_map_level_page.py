"""Tests for the map page of one level: build_map_page.level_shell and MapScene.levelDocument.

levelDocument runs under Node.js and skips when `node` is not installed. The page itself is tested in a browser by
edps-model-navigation, which builds the Model navigation folder.
"""
import contextlib
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
sys.path.insert(0, str(HERE))
from build_map_data import build  # noqa: E402
from build_map_page import LEVEL_PAGE, level_shell, render_page  # noqa: E402
from level_data import level_data, model_folders  # noqa: E402
from test_level_data import make_level_orgmodel  # noqa: E402

NODE = shutil.which("node")
LEVEL_JS = """
const S = require(process.argv[1]);
const [level, index] = JSON.parse(require("fs").readFileSync(0, "utf8"));
const doc = S.levelDocument(level, index);
const scene = S.focusScene(doc, level.model.id, 1100, 760);
process.stdout.write(JSON.stringify({
  models: doc.models.length,
  entities: scene.entities.filter(e => e.model === level.model.id).map(e => e.name),
  submodels: scene.submodels.map(s => s.model),
  rings: scene.bubbles.filter(b => b.role !== "focus").map(b => [b.role, b.model]),
  lines: scene.lines.map(l => [l.a.key, l.b.key]),
}));
"""


def model_index(doc):
    """The model index (edps-model-navigation's format) for a map document."""
    folders = model_folders(doc)
    return {"models": [{"folder": folders[m["id"]], "id": m["id"], "name": m["name"], "level": m["level"],
                        "parent": folders.get(m["parent"]) if m["parent"] else None,
                        "children": [folders[c] for c in m["children"]]} for m in doc["models"] if m["id"] in folders]}


class LevelShellTest(unittest.TestCase):
    def test_shell_loads_scripts_from_shared_and_data_beside_it(self):
        page = level_shell("01/05")
        self.assertEqual(LEVEL_PAGE, "org-model-map.html")
        self.assertIn('<body data-folder="01/05">', page)
        for name in ("model-index.js", "model-navigation.js", "map-scene.js", "map-page.js"):
            self.assertIn(f'<script src="../../shared/{name}"></script>', page)
        self.assertIn('<script src="level-data.js"></script>', page)
        self.assertNotIn("__MAP_", page)
        self.assertNotIn("org-model-map-data", page)  # no embedded data
        self.assertLess(page.index("level-data.js"), page.index("shared/map-page.js"))

    def test_organization_level_shell_has_no_way_up(self):
        page = level_shell("")
        self.assertIn('<body data-folder="">', page)
        self.assertIn('<script src="shared/map-scene.js"></script>', page)

    def test_shell_depends_only_on_depth(self):
        self.assertEqual(level_shell("01/05"), level_shell("02/01").replace('data-folder="02/01"', 'data-folder="01/05"'))

    def test_single_page_is_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            with contextlib.redirect_stderr(io.StringIO()):
                doc, _ = build(make_level_orgmodel(tmp), now="x")
        page = render_page(doc)
        self.assertIn('id="org-model-map-data"', page)
        self.assertIn("<body>", page)  # names no level


@unittest.skipUnless(NODE, "Node.js is not installed")
class LevelDocumentTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.org = make_level_orgmodel(cls.tmp.name)
        with contextlib.redirect_stderr(io.StringIO()):
            cls.doc, _ = build(cls.org, now="x")
        cls.index = model_index(cls.doc)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def scene(self, folder):
        level = level_data(self.doc, folder, self.org)
        res = subprocess.run([NODE, "-e", LEVEL_JS, str(ASSETS / "map-scene.js")], input=json.dumps([level, self.index]),
                             capture_output=True, text=True, check=True)
        return json.loads(res.stdout)

    def test_level_draws_its_own_model_with_its_sub_models(self):
        got = self.scene("01/01")
        self.assertEqual(got["models"], 5)  # every model, as stubs, from the index
        self.assertEqual(sorted(got["entities"]), ["Order Record", "Product Catalog"])
        self.assertEqual(got["submodels"], ["order-process/Pricing"])

    def test_parent_and_far_levels_are_rings(self):
        rings = dict((model, role) for role, model in self.scene("01/01")["rings"])
        self.assertEqual(rings.get("order-process"), "parent")

    def test_line_to_another_level_ends_at_a_drawn_model(self):
        ends = {k for line in self.scene("01/01")["lines"] for k in line}
        self.assertIn("order-process/Pricing", ends)  # Rule Set (the grandchild's) is drawn as its sub-model icon

    def test_organization_level_draws_the_processes(self):
        got = self.scene("")
        self.assertEqual(got["submodels"], ["order-process", "billing-process"])


if __name__ == "__main__":
    unittest.main()
