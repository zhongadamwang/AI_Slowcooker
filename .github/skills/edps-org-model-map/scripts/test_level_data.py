"""Tests for level_data and map_format.validate_level (level data, format 3.0).

Uses the two-process fixture of test_build_map_data, with class owners, and with the child model's diagram also
using the root's Catalog entity, which is declared in the root's diagram: an entity declared at another level.
"""
import contextlib
import copy
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build_map_data import build  # noqa: E402
from level_data import level_data, levels, main, model_folders  # noqa: E402
from map_format import validate_level  # noqa: E402
from test_build_map_data import build_metadata, make_owned_orgmodel  # noqa: E402

MASTER = ("```mermaid\nclassDiagram\n    class Invoice {\n        +total: Decimal\n    }\n    class Ledgerbook {\n"
          "        +book_id: String\n    }\n    Invoice --> Ledgerbook : recorded in\n```\n\n## Entities\n\n"
          "| Class | Owner |\n|---|---|\n| Invoice | Organization |\n| Ledgerbook | Organization |\n")


def make_level_orgmodel(tmp):
    org = make_owned_orgmodel(tmp)
    child = org / "01" / "01" / "collaboration.md"
    text = child.read_text(encoding="utf-8")
    text = text.replace("OrderRecord=entity", "OrderRecord=entity, Catalog=entity")
    text = text.replace('        participant OrderRecord as "Order Record"\n',
                        '        participant OrderRecord as "Order Record"\n        participant Catalog as "Product Catalog"\n')
    text = text.replace("    Pricing->>OrderRecord: Save\n", "    Pricing->>OrderRecord: Save\n    Pricing->>Catalog: Read prices\n")
    child.write_text(text, encoding="utf-8")
    with contextlib.redirect_stdout(io.StringIO()):
        build_metadata.refresh(org / "01")
        build_metadata.write_index(org)
    return org


def all_levels(org):
    with contextlib.redirect_stderr(io.StringIO()):
        return levels(org)[0]


class LevelDataTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.org = make_level_orgmodel(cls.tmp.name)
        cls.L = all_levels(cls.org)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def entity(self, folder, participant):
        return next(e for e in self.L[folder]["entities"] if e["participant"] == participant)

    def test_one_level_per_model_folder_and_all_valid(self):
        self.assertEqual(sorted(self.L), ["", "01", "01/01", "01/01/01", "02"])
        for folder, data in self.L.items():
            self.assertEqual(validate_level(data), [], folder)
            self.assertEqual(data["folder"], folder)

    def test_level_holds_only_its_own_model(self):
        child = self.L["01/01"]
        self.assertEqual(child["model"]["id"], "order-process/Orders")
        self.assertEqual([b["label"] for b in child["boundaries"]], ["Order Intake"])
        self.assertEqual(child["model"]["children"], ["order-process/Pricing"])
        self.assertEqual(child["model"]["child_boundaries"], {"order-process/Pricing": "order-process/Orders#Order Intake"})
        self.assertNotIn("Ledger", json.dumps(child))  # nothing of the other process

    def test_entity_declared_at_another_level_is_drawn_here_with_its_home(self):
        cat = self.entity("01/01", "Catalog")
        self.assertEqual(cat["model"], "order-process/Orders")
        self.assertEqual(cat["boundary"], "order-process/Orders#Order Intake")
        self.assertEqual(cat["home"], "01")
        self.assertEqual((cat["properties"], cat["operations"]), ([], []))
        self.assertIn(cat["id"], self.L["01/01"]["boundaries"][0]["entities"])
        # at its home it has its properties, and the home lists the class
        home = self.entity("01", "Catalog")
        self.assertIsNone(home["home"])
        self.assertEqual([p["name"] for p in home["properties"]], ["catalog_id", "notes"])
        self.assertIn("Catalog", [c["class"] for c in self.L["01"]["classes"]])

    def test_every_relationship_of_a_drawn_entity_is_kept(self):
        child = self.L["01/01"]
        # Catalog is declared elsewhere: its relationship to Invoice, which is not on this level, is kept as well
        lists = next(r for r in child["relationships"] if r["label"] == "lists")
        self.assertTrue(lists["cross_model"] and lists["cross_boundary"])
        # an entity declared here keeps a relationship to another level; the far end is listed for its ring
        applies = next(r for r in child["relationships"] if r["label"] == "applies_to")
        self.assertTrue(applies["cross_model"])
        # Order Record bills from the root's Invoice and is applied to by the grandchild's Rule Set
        self.assertEqual(sorted(f["model"] for f in child["far_entities"]), ["order-process", "order-process/Pricing"])
        self.assertEqual(child["model"]["linked_models"], ["01", "01/01/01"])

    def test_class_defined_at_a_level_is_listed_there_only(self):
        self.assertEqual([c["class"] for c in self.L["01/01/01"]["classes"]], ["RuleSet"])
        self.assertEqual(self.L["01/01/01"]["classes"][0]["properties"][0]["name"], "rule_id")
        self.assertNotIn("RuleSet", [c["class"] for c in self.L["01/01"]["classes"]])

    def test_output_is_deterministic(self):
        again = all_levels(self.org)
        for folder in self.L:
            self.assertEqual(json.dumps(again[folder]), json.dumps(self.L[folder]), folder)

    def test_cli_prints_one_level(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            self.assertEqual(main(["01/01", "--orgmodel", str(self.org)]), 0)
            self.assertEqual(main(["09", "--orgmodel", str(self.org)]), 1)
        self.assertEqual(json.loads(out.getvalue().split("\n}\n")[0] + "\n}")["folder"], "01/01")
        self.assertIn("no model in folder '09'", err.getvalue())


class ChangeTest(unittest.TestCase):
    """A change to a class's home rewrites the home's level data, not the levels that use the class (R-027)."""

    def test_change_at_a_home_leaves_other_levels_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            org = make_level_orgmodel(tmp)
            before = all_levels(org)
            dm = org / "01" / "domain-model.md"  # Catalog's home
            dm.write_text(dm.read_text(encoding="utf-8").replace("-notes: String", "-notes: String\n        +currency: String"),
                          encoding="utf-8")
            after = all_levels(org)
        changed = sorted(f for f in before if json.dumps(before[f]) != json.dumps(after[f]))
        self.assertEqual(changed, ["01"])


class OrganizationLevelTest(unittest.TestCase):
    def test_master_data_is_drawn_at_the_organization_level(self):
        with tempfile.TemporaryDirectory() as tmp:
            org = make_level_orgmodel(tmp)
            (org / "domain-model.md").write_text(MASTER, encoding="utf-8")
            dm = org / "01" / "domain-model.md"
            dm.write_text(dm.read_text(encoding="utf-8").replace("| Invoice | A bill | Invoice |\n", ""), encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()):
                build_metadata.refresh(org / "01")
            L = all_levels(org)
        root = L[""]
        self.assertEqual(validate_level(root), [])
        self.assertEqual(root["model"]["children"], ["order-process", "billing-process"])
        self.assertEqual([b["label"] for b in root["boundaries"]], ["Organization master data"])
        inv = next(e for e in root["entities"] if e["class"] == "Invoice")
        self.assertEqual((inv["id"], inv["home"], inv["owner"]), ("organisation/Invoice", None, "Organization"))
        self.assertEqual([p["name"] for p in inv["properties"]], ["total"])
        self.assertEqual([c["class"] for c in root["classes"]], ["Invoice", "Ledgerbook"])
        [rel] = root["relationships"]  # drawn once, though it holds in every process
        self.assertEqual((rel["source_entity"], rel["target_entity"]), ("organisation/Invoice", "organisation/Ledgerbook"))
        # in the process, Invoice is master data: its home is the organization level
        proc_inv = next(e for e in L["01"]["entities"] if e["participant"] == "Invoice")
        self.assertEqual((proc_inv["home"], proc_inv["properties"]), ("", []))


class LevelFormatCheckerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.L = all_levels(make_level_orgmodel(cls.tmp.name))

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def broken(self, change):
        doc = copy.deepcopy(self.L["01/01"])
        change(doc)
        return validate_level(doc)

    def test_detects_problems(self):
        def props_elsewhere(d):
            next(e for e in d["entities"] if e["home"])["properties"] = [{"name": "x", "type": None, "visibility": "public", "description": None}]
        cases = [
            (props_elsewhere, "carries no properties"),
            (lambda d: d["far_entities"].clear(), "neither an entity nor a far entity"),
            (lambda d: d["model"]["entities"].reverse(), "model.entities must list"),
            (lambda d: d["relationships"].reverse() if len(d["relationships"]) > 1 else d["relationships"].append(d["relationships"][0]), "relationships must be sorted"),
            (lambda d: d.update(format_version="2.2"), "format_version must be '3.0'"),
            (lambda d: d.pop("classes"), "missing top-level 'classes'"),
            (lambda d: d["entities"][0].update(model="other"), "every entity is drawn on this level"),
        ]
        for change, expected in cases:
            problems = self.broken(change)
            self.assertTrue(any(expected in p for p in problems), (expected, problems))


class RealOrgModelTest(unittest.TestCase):
    def test_repository_orgmodel_levels_are_valid(self):
        org = HERE.parents[3] / "OrgDocument" / "orgModel"
        if not (org / "hierarchy-index.json").is_file():
            self.skipTest("no orgModel in this repository")
        with contextlib.redirect_stderr(io.StringIO()):
            doc, _ = build(org, now="-")
        for folder in sorted(model_folders(doc).values()):
            self.assertEqual(validate_level(level_data(doc, folder, org)), [], folder)


if __name__ == "__main__":
    unittest.main()
