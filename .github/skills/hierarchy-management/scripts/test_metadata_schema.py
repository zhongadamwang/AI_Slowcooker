"""Tests for metadata_schema.validate and the schema reference's example document."""
import copy
import json
import re
import unittest
from pathlib import Path

from metadata_schema import DISPOSITIONS, disposition_counts, validate

SCHEMA_DOC = Path(__file__).resolve().parent.parent / "references" / "hierarchy-metadata-schema.md"


def example_document():
    text = SCHEMA_DOC.read_text(encoding="utf-8")
    section = text.split("## Example Document", 1)[1]
    return json.loads(re.search(r"```json\n(.*?)\n```", section, re.S).group(1))


def as_version_1_3(doc):
    """Strip every 1.4 addition, giving the document a 1.3 writer would produce."""
    old = copy.deepcopy(doc)
    old["schema_version"] = "1.3"
    old.pop("domain_classes", None)
    old["hierarchy_statistics"].pop("disposition_counts", None)
    for node in old["nodes"].values():
        for field in ("disposition", "disposition_rationale", "carry_down_exclusions"):
            node.pop(field, None)
        if node["type"] == "control" and node["status"] == "leaf":
            node["status"] = "available"  # a 1.3 writer has no leaf-by-decision
    old["hierarchy_statistics"]["available_count"] = sum(1 for n in old["nodes"].values() if n["status"] == "available")
    return old


def as_version_1_2(doc):
    """Strip every 1.3 and 1.4 addition, giving the document a 1.2 writer would produce."""
    old = as_version_1_3(doc)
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

    def test_example_is_version_1_4_and_valid(self):
        self.assertEqual(self.doc["schema_version"], "1.4")
        self.assertEqual(validate(self.doc), [])

    def test_example_uses_every_1_4_field(self):
        controls = [n for n in self.doc["nodes"].values() if n["type"] == "control"]
        self.assertTrue(all("disposition" in n for n in controls))
        self.assertTrue(any(n.get("disposition_rationale") for n in controls))
        self.assertTrue(any(n.get("carry_down_exclusions") for n in controls))
        self.assertIn("domain_classes", self.doc)
        self.assertIn("disposition_counts", self.doc["hierarchy_statistics"])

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
    def test_version_1_3_document_is_valid(self):
        self.assertEqual(validate(as_version_1_3(example_document())), [])

    def test_1_3_content_labelled_1_4_is_valid(self):
        doc = as_version_1_3(example_document())
        doc["schema_version"] = "1.4"
        self.assertEqual(validate(doc), [])

    def test_missing_disposition_reads_as_not_recorded(self):
        counts = disposition_counts(as_version_1_3(example_document())["nodes"])
        self.assertEqual(counts["decomposed"], 2)
        self.assertEqual(counts["not-recorded"], 2)
        self.assertEqual(counts["planned"], 0)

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


class DispositionTest(unittest.TestCase):
    def setUp(self):
        self.doc = example_document()
        self.nodes = self.doc["nodes"]

    def errors(self):
        return validate(self.doc)

    def test_every_disposition_value_is_accepted(self):
        status = {"decomposed": "decomposed", "planned": "available", "leaf-by-decision": "leaf", "out-of-scope": "leaf"}
        for value in DISPOSITIONS:
            node = self.nodes["CartService"]
            node["disposition"], node["status"] = value, status[value]
            self.doc["hierarchy_statistics"].pop("disposition_counts", None)
            self.assertEqual(self.errors(), [], value)

    def test_unknown_disposition_is_rejected(self):
        self.nodes["CartService"]["disposition"] = "maybe"
        self.assertTrue(any("'maybe' is not one of" in e for e in self.errors()))

    def test_non_decomposed_disposition_needs_a_rationale(self):
        for empty in (None, "", "   "):
            self.nodes["CartService"]["disposition_rationale"] = empty
            if empty is None:
                del self.nodes["CartService"]["disposition_rationale"]
            self.assertTrue(any("needs a disposition_rationale" in e for e in self.errors()), repr(empty))

    def test_decomposed_needs_no_rationale(self):
        self.assertNotIn("disposition_rationale", self.nodes["OrderService"])
        self.assertEqual(self.errors(), [])

    def test_disposition_must_match_status(self):
        self.nodes["CartService"]["status"] = "leaf"
        self.assertTrue(any("needs status 'available'" in e for e in self.errors()))

    def test_disposition_only_on_controls(self):
        self.nodes["OrderAPI"]["disposition"] = "leaf-by-decision"
        self.nodes["OrderAPI"]["disposition_rationale"] = "x"
        self.assertTrue(any("only allowed on control" in e for e in self.errors()))

    def test_rationale_without_disposition_is_rejected(self):
        del self.nodes["CartService"]["disposition"]
        self.assertTrue(any("without a disposition" in e for e in self.errors()))

    def test_carry_down_exclusion_needs_a_reason(self):
        self.nodes["OrderService"]["carry_down_exclusions"] = [{"class": "Payment", "reason": " "}]
        self.assertTrue(any("needs a class and a reason" in e for e in self.errors()))

    def test_carry_down_exclusions_only_on_decomposed_nodes(self):
        self.nodes["CartService"]["carry_down_exclusions"] = [{"class": "Cart", "reason": "x"}]
        self.assertTrue(any("only allowed on decomposed" in e for e in self.errors()))

    def test_disposition_counts_must_match(self):
        self.doc["hierarchy_statistics"]["disposition_counts"]["planned"] = 3
        self.assertTrue(any("disposition_counts" in e for e in self.errors()))


class DomainClassesTest(unittest.TestCase):
    def setUp(self):
        self.doc = example_document()
        self.classes = self.doc["domain_classes"]

    def test_owner_must_be_a_participant_of_the_same_model(self):
        self.classes["01/domain-model.md"][0]["owner"] = "OrderRepository"
        self.assertTrue(any("is a participant of '01/01/collaboration.md'" in e for e in validate(self.doc)))

    def test_owner_must_be_a_control_or_entity(self):
        self.classes["01/domain-model.md"][0]["owner"] = "WebFrontend"
        self.assertTrue(any("is a boundary, not a control or entity" in e for e in validate(self.doc)))

    def test_unknown_owner_is_rejected(self):
        self.classes["01/domain-model.md"][0]["owner"] = "Nobody"
        self.assertTrue(any("'Nobody' is not a node" in e for e in validate(self.doc)))

    def test_missing_owner_is_allowed(self):
        self.classes["01/domain-model.md"][0]["owner"] = None
        self.assertEqual(validate(self.doc), [])

    def test_master_data_is_at_the_root_with_no_owner(self):
        self.classes["domain-model.md"] = [{"name": "Catalog", "owner": None, "master_data": True}]
        self.assertEqual(validate(self.doc), [])
        self.classes["domain-model.md"][0]["owner"] = "WebFrontend"
        self.assertTrue(any("owner must be null" in e for e in validate(self.doc)))
        self.classes["01/domain-model.md"].append({"name": "Price", "owner": None, "master_data": True})
        self.assertTrue(any("defined only at the process root" in e for e in validate(self.doc)))

    def test_schema_1_5_has_exposed_classes_and_no_exclusions(self):
        self.doc["schema_version"] = "1.5"
        for node in self.doc["nodes"].values():
            node.pop("carry_down_exclusions", None)
        self.doc["domain_exposed"] = {"domain-model.md": [{"name": "Cart", "home": "01", "reason": "Relates to Order"}]}
        self.assertEqual(validate(self.doc), [])
        self.doc["domain_exposed"]["domain-model.md"].append({"name": "Cart"})
        self.assertTrue(any("needs a name, a home" in e for e in validate(self.doc)))
        self.doc["domain_exposed"]["domain-model.md"].pop()
        self.doc["nodes"]["OrderService"]["carry_down_exclusions"] = [{"class": "Payment", "reason": "x"}]
        self.assertTrue(any("carry_down_exclusions is a 1.4 field" in e for e in validate(self.doc)))

    def test_duplicate_class_names_are_rejected(self):
        self.classes["01/domain-model.md"].append({"name": "Cart", "owner": "CartService"})
        self.assertTrue(any("duplicate class names" in e for e in validate(self.doc)))

    def test_key_must_be_a_domain_model_path(self):
        self.classes["01/collaboration.md"] = []
        self.assertTrue(any("key must be a domain-model.md path" in e for e in validate(self.doc)))

    def test_domain_class_list_is_rejected(self):
        self.doc["nodes"]["OrderRepository"]["domain_class"] = ["Order", "Payment"]
        self.assertTrue(any("domain_class must be a string" in e for e in validate(self.doc)))


class OrgModelMetadataTest(unittest.TestCase):
    """Every hierarchy-metadata.json in the repository's orgModel stays valid."""

    def test_repository_metadata_is_valid(self):
        org = Path(__file__).resolve().parents[4] / "OrgDocument" / "orgModel"
        files = sorted(org.glob("[0-9][0-9]/hierarchy-metadata.json"))
        if not files:
            self.skipTest("no orgModel in this checkout")
        for path in files:
            with self.subTest(path=path.parent.name):
                self.assertEqual(validate(json.loads(path.read_text(encoding="utf-8"))), [])


if __name__ == "__main__":
    unittest.main()
