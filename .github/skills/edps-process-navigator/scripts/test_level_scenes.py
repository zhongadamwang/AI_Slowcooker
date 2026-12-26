"""Tests for level_scenes.py and scene_format.validate_level (level scene data, format 2.0).

Each test builds the small orgModel of test_scene_data; nothing depends on this repository's orgModel.
"""
import contextlib
import copy
import io
import json
import unittest

import level_scenes
import scene_format
from test_scene_data import SUB, OrgModel

MASTER = "# Organization\n\n## Entities\n\n| Class | Owner |\n|---|---|\n| OrderBook | Organization |\n| Ledger | Organization |\n"


class LevelScenesTest(OrgModel, unittest.TestCase):
    def levels(self):
        return level_scenes.levels(self.orgmodel)

    def test_one_level_per_scene_plus_the_organization_and_all_valid(self):
        L = self.levels()
        self.assertEqual(sorted(L), ["", "01", "01/01"])
        for folder, data in L.items():
            self.assertEqual(scene_format.validate_level(data), [], folder)

    def test_level_holds_its_own_scene_only(self):
        data = self.levels()["01"]
        self.assertEqual(data["scene"]["id"], "01")
        self.assertNotIn("Check the order", json.dumps(data))  # the sub-scene's steps are on its own level
        intake = next(p for p in data["scene"]["participants"] if p["id"] == "Intake")
        self.assertEqual(intake["sub_scene"], "01/01")  # the child level it opens

    def test_child_level_names_its_parent_level(self):
        sub = self.levels()["01/01"]["scene"]
        self.assertEqual(sub["parent"], {"scene": "01", "participant": "Intake"})
        self.assertEqual(next(p for p in sub["participants"] if p["id"] == "Intake")["figure"], "team")

    def test_organization_level_lists_the_processes(self):
        self.write("02/collaboration.md", SUB)
        self.index([{"folder": "01", "name": "Order Handling", "models": [{"path": "01/01", "level": 2, "name": "Intake"}]},
                    {"folder": "02", "name": "Returns", "models": []}])
        root = self.levels()[""]
        self.assertIsNone(root["scene"])
        self.assertEqual(root["processes"], [{"id": "01", "name": "Order Handling"}, {"id": "02", "name": "Returns"}])

    def test_shared_lists_only_master_data_this_scene_uses(self):
        self.write("domain-model.md", MASTER)
        L = self.levels()
        self.assertEqual(L["01"]["shared"], ["OrderBook"])  # Ledger is master data, but not in this scene
        self.assertEqual(L["01/01"]["shared"], [])

    def test_output_is_deterministic_and_a_child_change_leaves_the_parent_unchanged(self):
        before = self.levels()
        self.assertEqual({f: json.dumps(d) for f, d in self.levels().items()}, {f: json.dumps(d) for f, d in before.items()})
        self.write("01/01/collaboration.md", SUB.replace("Check the order", "Check the whole order"))
        after = self.levels()
        self.assertEqual(sorted(f for f in before if json.dumps(before[f]) != json.dumps(after[f])), ["01/01"])

    def test_cli_prints_one_level(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            self.assertEqual(level_scenes.main(["01/01", "--orgmodel", str(self.orgmodel)]), 0)
            self.assertEqual(level_scenes.main(["09", "--orgmodel", str(self.orgmodel)]), 1)
        self.assertEqual(json.loads(out.getvalue().split("\n}\n")[0] + "\n}")["folder"], "01/01")
        self.assertIn("no scene in folder '09'", err.getvalue())


class LevelFormatCheckerTest(OrgModel, unittest.TestCase):
    def broken(self, folder, change):
        doc = copy.deepcopy(level_scenes.levels(self.orgmodel)[folder])
        change(doc)
        return scene_format.validate_level(doc)

    def test_detects_problems(self):
        cases = [
            ("01", lambda d: d.update(format_version="1.3"), "format_version must be '2.0'"),
            ("01", lambda d: d["scene"].update(id="01/09"), "scene id must be the level's folder"),
            ("01", lambda d: d.update(shared=["Nowhere"]), "shared may only name classes"),
            ("01", lambda d: d["scene"]["steps"][0].update(to="Ghost"), "is not a participant"),
            ("01", lambda d: d.update(processes=[{"id": "01", "name": "x"}]), "only the organization level lists processes"),
            ("", lambda d: d.update(scene={}), "the organization level has no scene"),
            ("01", lambda d: d.pop("shared"), "missing top-level 'shared'"),
        ]
        for folder, change, expected in cases:
            problems = self.broken(folder, change)
            self.assertTrue(any(expected in p for p in problems), (expected, problems))

    def test_links_to_other_levels_are_not_followed(self):
        # the whole format would reject a sub-scene that is not in the document; a level does not hold it
        self.assertEqual(self.broken("01", lambda d: None), [])
        whole = level_scenes.build(self.orgmodel)
        alone = dict(whole, scenes=[s for s in whole["scenes"] if s["id"] == "01"])
        self.assertTrue(any("opens scene '01/01', which does not exist" in p for p in scene_format.validate(alone)))


class LevelShellTest(unittest.TestCase):
    """build_navigator_page.level_shell: a level's navigator page in a Model navigation folder."""

    def test_shell_loads_scripts_and_figures_from_shared_and_data_beside_it(self):
        import build_navigator_page as page
        html = page.level_shell("01/05", {"repo_base": "../../../.."})
        self.assertEqual(page.LEVEL_PAGE, "process-navigator.html")
        self.assertIn('<body data-folder="01/05">', html)
        for name in ("model-index.js", "model-navigation.js", "figure-core.js", "navigator-figure-set.js", "navigator-page.js"):
            self.assertIn(f'<script src="../../shared/{name}"></script>', html)
        self.assertIn('<script src="level-data.js"></script>', html)
        self.assertIn('NavigatorPage.startLevel(window.ModelNavigation, FigureCore.load(NavigatorFigureSet), document, {"repo_base": "../../../.."});', html)
        self.assertNotIn("__SCENE_DATA__", html)
        self.assertNotIn("navigator-scene-data", html)

    def test_organization_level_shell(self):
        import build_navigator_page as page
        html = page.level_shell("")
        self.assertIn('<body data-folder="">', html)
        self.assertIn('<script src="shared/navigator-page.js"></script>', html)


if __name__ == "__main__":
    unittest.main()
