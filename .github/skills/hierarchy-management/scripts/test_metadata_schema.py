"""Tests for metadata_schema.validate and the schema reference's example document."""
import copy
import json
import re
import unittest
from pathlib import Path

from metadata_schema import validate

SCHEMA_DOC = Path(__file__).resolve().parent.parent / "references" / "hierarchy-metadata-schema.md"


def example_document():
    text = SCHEMA_DOC.read_text(encoding="utf-8")
    section = text.split("## Example Document", 1)[1]
    return json.loads(re.search(r"```json\n(.*?)\n```", section, re.S).group(1))


def as_version_1_2(doc):
    """Strip every 1.3 addition, giving the document a 1.2 writer would produce."""
    old = copy.deepcopy(doc)
    old["schema_version"] = "1.2"
    old.pop("box_boundaries", None)
    old["hierarchy_statistics"].pop("box_boundary_count", None)
    for node in old["nodes"].values():
        node.pop("box_boundary", None)
        node.pop("domain_class", None)
    return old


class ExampleDocumentTest(unittest.TestCase):
    def setUp(self):
        self.doc = example_document()

    def test_example_is_version_1_3_and_valid(self):
        self.assertEqual(self.doc["schema_version"], "1.3")
        self.assertEqual(validate(self.doc), [])

    def test_example_uses_every_1_3_field(self):
        nodes = self.doc["nodes"].values()
        self.assertTrue(all("box_boundary" in n for n in nodes))
        self.assertTrue(any(n["box_boundary"] is None for n in nodes))
        self.assertTrue(any(n.get("domain_class") for n in nodes if n["type"] == "entity"))
        self.assertIn("box_boundaries", self.doc)
        self.assertIn("box_boundary_count", self.doc["hierarchy_statistics"])

    def test_example_statistics_match_nodes(self):
        nodes = list(self.doc["nodes"].values())
        stats = self.doc["hierarchy_statistics"]
        self.assertEqual(stats["total_nodes"], len(nodes))
        self.assertEqual(stats["max_depth"], max(n["level"] for n in nodes))
        self.assertEqual(stats["leaf_count"], sum(1 for n in nodes if not n["children"]))
        self.assertEqual(stats["decomposed_count"], sum(1 for n in nodes if n["status"] == "decomposed"))
        self.assertEqual(stats["available_count"], sum(1 for n in nodes if n["status"] == "available"))
        self.assertEqual(stats["boundary_count"], sum(1 for n in nodes if n["type"] == "boundary"))
        by_level = {}
        for n in nodes:
            by_level[str(n["level"])] = by_level.get(str(n["level"]), 0) + 1
        self.assertEqual(stats["nodes_by_level"], by_level)

    def test_boundary_count_differs_from_box_boundary_count(self):
        stats = self.doc["hierarchy_statistics"]
        self.assertNotEqual(stats["boundary_count"], stats["box_boundary_count"])


class CompatibilityTest(unittest.TestCase):
    def test_version_1_2_document_is_valid(self):
        self.assertEqual(validate(as_version_1_2(example_document())), [])

    def test_1_2_content_labelled_1_3_is_valid(self):
        doc = as_version_1_2(example_document())
        doc["schema_version"] = "1.3"
        self.assertEqual(validate(doc), [])

    def test_unknown_version_is_rejected(self):
        doc = example_document()
        doc["schema_version"] = "2.0"
        self.assertTrue(any("schema_version" in e for e in validate(doc)))


class InvalidDocumentTest(unittest.TestCase):
    def setUp(self):
        self.doc = example_document()

    def test_domain_class_only_on_entities(self):
        self.doc["nodes"]["CartService"]["domain_class"] = "Cart"
        self.assertTrue(any("only allowed on entity" in e for e in validate(self.doc)))

    def test_box_boundary_must_name_a_box_in_its_diagram(self):
        self.doc["nodes"]["WebFrontend"]["box_boundary"] = "Nowhere"
        self.assertTrue(any("'Nowhere' is not a box" in e for e in validate(self.doc)))

    def test_box_participants_agree_with_nodes(self):
        self.doc["nodes"]["CartService"]["box_boundary"] = "Storefront"
        self.assertTrue(any("'CartService' has box_boundary" in e for e in validate(self.doc)))

    def test_box_boundary_count_must_match(self):
        self.doc["hierarchy_statistics"]["box_boundary_count"] = 4
        self.assertTrue(any("box_boundary_count" in e for e in validate(self.doc)))

    def test_children_must_point_back_to_parent(self):
        self.doc["nodes"]["OrderAPI"]["parent_id"] = "ECommercePlatform"
        self.assertTrue(any("child 'OrderAPI'" in e for e in validate(self.doc)))


if __name__ == "__main__":
    unittest.main()
