"""Tests for build_metadata: build/refresh of hierarchy-metadata.json from orgModel folders."""
import json
import tempfile
import unittest
from pathlib import Path

from build_metadata import build, main, parse_diagram, refresh, split_box
from metadata_schema import validate

REPO_ROOT = Path(__file__).resolve().parents[4]

ROOT_DIAGRAM = """# Collaboration

```mermaid
sequenceDiagram
    %% Stereotypes: Customer=actor | Web=boundary, Orders=control, Catalog=entity
    participant Customer as "Customer"
    %% Decomposition: Orders → 01-OrderHandlingBoundary/collaboration.md
    box rgb(235, 245, 255) "Online Store"
        participant Web as "Web Shop"
        participant Orders as "Order Handling"
        participant Catalog as "Product Catalog"
    end
    Customer->>Web: Browse
    Web->>Orders: Place order
    loop each item
        Orders->>Catalog: Reserve item
    end
    Orders-->>Web: Confirmation
```

```mermaid
flowchart LR
    A --> B
```
"""

CHILD_DIAGRAM = """```mermaid
sequenceDiagram
    %% Stereotypes: Web=actor | OrderApi=boundary, Pricing=control, OrderRecord=entity | Payments=control
    participant Web as "Web Shop"
    box "Order Intake"
        participant OrderApi as "Order API"
        participant Pricing as "Pricing Engine"
        participant OrderRecord as "Order Record"
    end
    box Aqua Payment Services
        participant Payments as "Payment Service"
    end
    Web->>OrderApi: Submit
    OrderApi->>Pricing: Price
    Pricing->>OrderRecord: Save
    OrderApi->>Payments: Charge
```
"""

GRANDCHILD_DIAGRAM = """```mermaid
sequenceDiagram
    participant OrderApi@{ "type": "actor", "label": "Order API" }
    box rgb(1,2,3) Price Rules
        participant RuleSet@{ "type": "entity", "label": "Rule Set" }
        participant Calc@{ "type": "control", "label": "Calculator" }
    end
    OrderApi->>Calc: Calculate
    Calc->>RuleSet: Read rules
```
"""


def make_process(root):
    proc = Path(root) / "01 - Order Process"
    child = proc / "01-OrderHandlingBoundary"
    grandchild = child / "01-PricingBoundary"  # matched by folder name, no Decomposition comment
    grandchild.mkdir(parents=True)
    (proc / "collaboration.md").write_text(ROOT_DIAGRAM, encoding="utf-8")
    (child / "collaboration.md").write_text(CHILD_DIAGRAM, encoding="utf-8")
    (grandchild / "collaboration.md").write_text(GRANDCHILD_DIAGRAM, encoding="utf-8")
    return proc


class ParsingTest(unittest.TestCase):
    def test_box_label_and_colour_forms(self):
        self.assertEqual(split_box('rgb(235, 245, 255) "Online Store"'), ("rgb(235, 245, 255)", "Online Store"))
        self.assertEqual(split_box("rgb(1,2,3) Price Rules"), ("rgb(1,2,3)", "Price Rules"))
        self.assertEqual(split_box("Aqua Payment Services"), ("Aqua", "Payment Services"))
        self.assertEqual(split_box('"Order Intake"'), (None, "Order Intake"))
        self.assertEqual(split_box("Orders"), (None, "Orders"))
        self.assertEqual(split_box("#ffeeaa Billing"), ("#ffeeaa", "Billing"))

    def test_loop_end_does_not_close_box(self):
        parts, boxes, messages = parse_diagram("""sequenceDiagram
    box Shop
        participant A as "A"
        loop retry
            A->>A: again
        end
        participant B as "B"
    end
    participant C as "C"
""")
        self.assertEqual([(p["id"], p["box"]) for p in parts], [("A", "Shop"), ("B", "Shop"), ("C", None)])
        self.assertEqual(len(messages), 1)


class BuildTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.proc = make_process(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def read(self):
        return json.loads((self.proc / "hierarchy-metadata.json").read_text(encoding="utf-8"))

    def test_new_file_lists_every_participant(self):
        status, warnings, errors = refresh(self.proc, now="2026-12-10T00:00:00Z")
        self.assertEqual((status, errors), ("created", []))
        doc = self.read()
        self.assertEqual(doc["schema_version"], "1.3")
        self.assertEqual(validate(doc), [])
        self.assertEqual(doc["root_process"]["name"], "Order Process")
        n = doc["nodes"]
        self.assertEqual((n["Customer"]["type"], n["Customer"]["level"], n["Customer"]["parent_id"], n["Customer"]["box_boundary"]),
                         ("actor", 0, None, None))
        self.assertEqual((n["Catalog"]["type"], n["Catalog"]["box_boundary"]), ("entity", "Online Store"))
        self.assertEqual(doc["box_boundaries"]["collaboration.md"][0]["color"], "rgb(235, 245, 255)")

    def test_tree_matches_folders(self):
        refresh(self.proc, now="2026-12-10T00:00:00Z")
        n = self.read()["nodes"]
        self.assertEqual((n["Orders"]["status"], n["Orders"]["folder"]), ("decomposed", "01-OrderHandlingBoundary"))
        self.assertEqual(n["Orders"]["children"], ["OrderApi", "Pricing", "OrderRecord", "Payments"])
        self.assertEqual((n["Pricing"]["status"], n["Pricing"]["parent_id"], n["Pricing"]["level"]), ("decomposed", "Orders", 1))
        self.assertEqual(n["Pricing"]["decomposition_link"], "01-OrderHandlingBoundary/01-PricingBoundary/collaboration.md")
        self.assertEqual((n["Calc"]["level"], n["Calc"]["parent_id"], n["Calc"]["box_boundary"]), (2, "Pricing", "Price Rules"))
        self.assertEqual(n["Payments"]["box_boundary"], "Payment Services")
        # participants declared again from the level above are not duplicated
        self.assertEqual(n["Web"]["level"], 0)
        self.assertEqual(n["OrderApi"]["level"], 1)
        self.assertNotIn("Orders.Web", n)

    def test_rerun_without_change_is_byte_identical(self):
        refresh(self.proc, now="2026-12-10T00:00:00Z")
        first = (self.proc / "hierarchy-metadata.json").read_bytes()
        status, _, _ = refresh(self.proc, now="2026-12-11T00:00:00Z")
        self.assertEqual(status, "unchanged")
        self.assertEqual((self.proc / "hierarchy-metadata.json").read_bytes(), first)
        self.assertEqual(main(["--check", str(self.proc)]), 0)

    def test_added_entity_appears_after_refresh(self):
        refresh(self.proc, now="2026-12-10T00:00:00Z")
        child = self.proc / "01-OrderHandlingBoundary" / "collaboration.md"
        child.write_text(CHILD_DIAGRAM.replace(
            '        participant OrderRecord as "Order Record"\n',
            '        participant OrderRecord as "Order Record"\n        participant Invoice as "Invoice"\n').replace(
            "OrderRecord=entity", "OrderRecord=entity, Invoice=entity"), encoding="utf-8")
        self.assertEqual(main(["--check", str(self.proc)]), 1)
        status, _, errors = refresh(self.proc, now="2026-12-11T00:00:00Z")
        self.assertEqual((status, errors), ("updated", []))
        doc = self.read()
        inv = doc["nodes"]["Invoice"]
        self.assertEqual((inv["type"], inv["box_boundary"], inv["parent_id"], inv["level"]), ("entity", "Order Intake", "Orders", 1))
        self.assertIn("Invoice", doc["nodes"]["Orders"]["children"])
        self.assertEqual(doc["last_updated"], "2026-12-11T00:00:00Z")
        self.assertEqual(doc["generated_at"], "2026-12-10T00:00:00Z")

    def test_refresh_keeps_manual_fields(self):
        refresh(self.proc, now="2026-12-10T00:00:00Z")
        doc = self.read()
        doc["nodes"]["OrderRecord"]["domain_class"] = "Order"
        doc["performance_baseline"] = {"last_benchmarked": "2026-03-15"}
        doc["complexity_thresholds"]["level_0_max_interactions"] = 3
        (self.proc / "hierarchy-metadata.json").write_text(json.dumps(doc), encoding="utf-8")
        refresh(self.proc, now="2026-12-11T00:00:00Z")
        doc = self.read()
        self.assertEqual(doc["nodes"]["OrderRecord"]["domain_class"], "Order")
        self.assertEqual(doc["performance_baseline"], {"last_benchmarked": "2026-03-15"})
        self.assertEqual(doc["complexity_thresholds"]["level_0_max_interactions"], 3)

    def test_statistics(self):
        doc, _ = build(self.proc)
        s = doc["hierarchy_statistics"]
        self.assertEqual(s["total_nodes"], len(doc["nodes"]))
        self.assertEqual(s["decomposed_count"], 2)
        self.assertEqual(s["box_boundary_count"], 4)
        self.assertEqual(s["max_depth"], 2)
        self.assertEqual(s["scale_management"]["total_interactions_by_level"], {"0": 4, "1": 4, "2": 2})

    def test_unmatched_boundary_folder_is_reported(self):
        stray = self.proc / "02-UnknownBoundary"
        stray.mkdir()
        (stray / "collaboration.md").write_text(CHILD_DIAGRAM, encoding="utf-8")
        doc, warnings = build(self.proc)
        self.assertTrue(any("02-UnknownBoundary" in w and "no participant" in w for w in warnings))
        self.assertFalse(any(n["folder"] == "02-UnknownBoundary" for n in doc["nodes"].values()))


class IndexTest(unittest.TestCase):
    def test_index_lists_processes_and_skips_folders_without_diagram(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_process(tmp)
            (Path(tmp) / "02 - Empty Process").mkdir()
            (Path(tmp) / "02 - Empty Process" / "main.md").write_text("# Empty\n", encoding="utf-8")
            (Path(tmp) / "03 - Bare Folder").mkdir()  # completely empty: not listed at all
            self.assertEqual(main(["--index", tmp]), 0)
            index = json.loads((Path(tmp) / "hierarchy-index.json").read_text(encoding="utf-8"))
            self.assertEqual([p["folder"] for p in index["processes"]], ["01 - Order Process"])
            self.assertTrue((Path(tmp) / index["processes"][0]["metadata"]).exists())
            self.assertEqual(index["skipped"], [{"folder": "02 - Empty Process", "reason": "no collaboration.md"}])
            self.assertEqual(main(["--check", "--index", tmp]), 0)


class RealOrgModelTest(unittest.TestCase):
    def test_every_orgmodel_process_builds_a_valid_document(self):
        org = REPO_ROOT / "OrgDocument" / "orgModel"
        if not org.is_dir():
            self.skipTest("orgModel not present")
        built = 0
        for proc in sorted(p for p in org.iterdir() if (p / "collaboration.md").exists()):
            doc, _ = build(proc)
            self.assertEqual(validate(doc), [], proc.name)
            built += 1
        self.assertGreater(built, 0)


if __name__ == "__main__":
    unittest.main()
