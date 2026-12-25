"""Tests for build_metadata: build/refresh of hierarchy-metadata.json from orgModel folders."""
import json
import tempfile
import unittest
from pathlib import Path

from build_metadata import OldNamingError, build, main, parse_diagram, refresh, split_box
from metadata_schema import validate

REPO_ROOT = Path(__file__).resolve().parents[4]

ROOT_DIAGRAM = """# Collaboration

```mermaid
sequenceDiagram
    %% Stereotypes: Customer=actor | Web=boundary, Orders=control, Catalog=entity
    participant Customer as "Customer"
    %% Decomposition: Orders → 01/collaboration.md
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


CREATION_LOG = """[2026-12-10T00:00:00Z] CREATED  01/
  Decomposed: Pricing
"""


def make_process(root):
    """A process folder 01 with sub-model 01 (matched by the Decomposition comment) and
    sub-model 01/01 (matched by folder-creation.log), all named by number only."""
    proc = Path(root) / "01"
    child = proc / "01"
    grandchild = child / "01"
    grandchild.mkdir(parents=True)
    (proc / "test-cases").mkdir()  # a non-model folder: never read as a sub-model
    (proc / "main.md").write_text("<!-- Identifier: I-99 -->\n\n# 01 - Order Process\n", encoding="utf-8")
    (child / "main.md").write_text("# 01 - Order Handling Boundary\n", encoding="utf-8")
    (proc / "collaboration.md").write_text(ROOT_DIAGRAM, encoding="utf-8")
    (child / "collaboration.md").write_text(CHILD_DIAGRAM, encoding="utf-8")
    (child / "folder-creation.log").write_text(CREATION_LOG, encoding="utf-8")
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
        self.assertEqual((n["Orders"]["status"], n["Orders"]["folder"]), ("decomposed", "01"))
        self.assertEqual(n["Orders"]["children"], ["OrderApi", "Pricing", "OrderRecord", "Payments"])
        self.assertEqual((n["Pricing"]["status"], n["Pricing"]["parent_id"], n["Pricing"]["level"]), ("decomposed", "Orders", 1))
        self.assertEqual(n["Pricing"]["decomposition_link"], "01/01/collaboration.md")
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
        child = self.proc / "01" / "collaboration.md"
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

    def test_unmatched_sub_model_folder_is_reported(self):
        stray = self.proc / "02"
        stray.mkdir()
        (stray / "collaboration.md").write_text(CHILD_DIAGRAM, encoding="utf-8")
        doc, warnings = build(self.proc)
        self.assertTrue(any(w.startswith(str(stray)) and "no participant" in w and "%% Decomposition" in w for w in warnings))
        self.assertFalse(any(n["folder"] == "02" for n in doc["nodes"].values()))

    def test_folder_name_is_never_used_to_match_a_participant(self):
        # Without the comment, the log and stored metadata, a folder cannot be matched, even if
        # its main.md names the participant.
        (self.proc / "01" / "folder-creation.log").unlink()
        doc, warnings = build(self.proc)
        self.assertEqual(doc["nodes"]["Pricing"]["status"], "available")
        self.assertTrue(any("01/01" in w and "no participant" in w for w in warnings))

    def test_stored_folder_still_matches_after_the_log_is_gone(self):
        refresh(self.proc, now="2026-12-10T00:00:00Z")
        (self.proc / "01" / "folder-creation.log").unlink()
        self.assertEqual(refresh(self.proc, now="2026-12-11T00:00:00Z")[0], "unchanged")

    def test_process_name_comes_from_main_md_heading(self):
        (self.proc / "main.md").write_text("# 01 - Renamed Process\n", encoding="utf-8")
        doc, _ = build(self.proc)
        self.assertEqual((doc["root_process"]["name"], doc["root_process"]["id"], doc["root_process"]["folder"]),
                         ("Renamed Process", "renamed-process", "01"))

    def test_stored_process_name_is_kept(self):
        refresh(self.proc, now="2026-12-10T00:00:00Z")
        (self.proc / "main.md").write_text("# 01 - Renamed Process\n", encoding="utf-8")
        self.assertEqual(build(self.proc, self.read())[0]["root_process"]["name"], "Order Process")

    def test_process_without_name_source_is_invalid(self):
        (self.proc / "main.md").unlink()
        status, _, errors = refresh(self.proc)
        self.assertEqual(status, "invalid")
        self.assertIn("heading", errors[0])
        self.assertFalse((self.proc / "hierarchy-metadata.json").exists())

    def test_no_depth_limit(self):
        # R-018: a sub-model can sit at any depth. Extend the tree to 12 sub-model levels.
        folder = self.proc / "01" / "01"
        grand = folder / "collaboration.md"
        grand.write_text(GRANDCHILD_DIAGRAM.replace(
            "    box rgb(1,2,3) Price Rules", "    %% Decomposition: Calc → 01/collaboration.md\n    box rgb(1,2,3) Price Rules"),
            encoding="utf-8")
        for n in range(3, 13):
            folder = folder / "01"
            folder.mkdir()
            comment = f"    %% Decomposition: C{n} → 01/collaboration.md\n" if n < 12 else ""
            (folder / "collaboration.md").write_text(
                "```mermaid\nsequenceDiagram\n" + comment +
                f'    participant C{n}@{{ "type": "control", "label": "Step {n}" }}\n'
                f'    participant E{n}@{{ "type": "entity", "label": "Record {n}" }}\n'
                f"    C{n}->>E{n}: Save\n```\n", encoding="utf-8")
        status, warnings, errors = refresh(self.proc, now="2026-12-10T00:00:00Z")
        self.assertEqual((status, errors), ("created", []))
        doc = self.read()
        self.assertEqual(doc["hierarchy_statistics"]["max_depth"], 12)
        self.assertEqual(doc["nodes"]["C11"]["folder"], "/".join(["01"] * 12))
        self.assertFalse(any("depth" in w.lower() for w in warnings))


ROOT_DOMAIN = """# Domain Model

```mermaid
classDiagram
    class Order
```

## Entities

| Class | What it is | Owner |
|---|---|---|
| Order | A customer order | `Orders` |
| `Product` | An item for sale | [Catalog](collaboration.md) |
| Coupon | A discount | — |
"""

CHILD_DOMAIN = """# Child Domain Model

## Entities

| Class | Owner |
|---|---|
| Order | OrderRecord |
| Price | Pricing |

## Carry-Down Exclusions

| Class | Reason |
|---|---|
| Coupon | Applied at checkout, outside order handling |
"""


class CandidateTest(unittest.TestCase):
    """Every undecided control at Level 0 and 1 is a candidate; the message threshold applies from Level 2 down."""

    def test_level_0_and_1_controls_are_candidates_whatever_their_messages(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = make_process(tmp)
            doc, _ = build(proc)
            # Payments (Level 1) has 1 message, below the threshold of 5; Calc (Level 2) has 2
            self.assertEqual(doc["nodes"]["Orders"]["complexity_metrics"]["decomposition_candidates"], ["Payments"])
            self.assertEqual(doc["nodes"]["Pricing"]["complexity_metrics"]["decomposition_candidates"], [])
            self.assertEqual(doc["hierarchy_statistics"]["scale_management"]["decomposition_candidates"], ["Payments"])

    def test_threshold_applies_from_level_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = make_process(tmp)
            doc, _ = build(proc, {"complexity_thresholds": {"decomposition_candidate_min_interactions": 2}})
            self.assertEqual(doc["nodes"]["Pricing"]["complexity_metrics"]["decomposition_candidates"], ["Calc"])

    def test_root_level_controls_are_candidates(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = Path(tmp) / "01"
            proc.mkdir()
            (proc / "main.md").write_text("# 01 - Order Process\n", encoding="utf-8")
            (proc / "collaboration.md").write_text(ROOT_DIAGRAM.replace("    %% Decomposition: Orders → 01/collaboration.md\n", ""),
                                                   encoding="utf-8")
            doc, _ = build(proc)
            self.assertEqual(doc["hierarchy_statistics"]["scale_management"]["decomposition_candidates"], ["Orders"])

    def test_leaf_by_decision_is_not_a_candidate(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = make_process(tmp)
            (proc / "01" / "collaboration.md").write_text(CHILD_DIAGRAM.replace(
                "    Web->>OrderApi", "    %% Disposition: Payments → leaf-by-decision — Bank\n    Web->>OrderApi"), encoding="utf-8")
            doc, _ = build(proc)
            self.assertEqual(doc["hierarchy_statistics"]["scale_management"]["decomposition_candidates"], [])


class DispositionTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.proc = make_process(self.tmp.name)
        self.child = self.proc / "01" / "collaboration.md"

    def tearDown(self):
        self.tmp.cleanup()

    def read(self):
        return json.loads((self.proc / "hierarchy-metadata.json").read_text(encoding="utf-8"))

    def comment(self, text):
        self.child.write_text(CHILD_DIAGRAM.replace("    Web->>OrderApi: Submit", text + "\n    Web->>OrderApi: Submit"),
                              encoding="utf-8")

    def test_each_comment_form_sets_disposition_and_status(self):
        for value, sep, status in (("planned", "—", "available"), ("leaf-by-decision", "-", "leaf"),
                                   ("out-of-scope", "--", "leaf")):
            self.comment(f"    %% Disposition: Payments -> {value} {sep} Handled by the bank")
            doc, warnings = build(self.proc)
            node = doc["nodes"]["Payments"]
            self.assertEqual((node["disposition"], node["disposition_rationale"], node["status"]),
                             (value, "Handled by the bank", status), value)
            self.assertEqual(doc["schema_version"], "1.5")
            self.assertEqual(validate(doc), [])

    def test_decomposed_controls_need_no_comment(self):
        doc, _ = build(self.proc)
        self.assertEqual(doc["schema_version"], "1.3")  # nothing 1.4 or 1.5 in the sources: file stays 1.3
        self.assertNotIn("disposition", doc["nodes"]["Orders"])
        self.assertNotIn("disposition_counts", doc["hierarchy_statistics"])

    def test_disposition_counts(self):
        self.comment("    %% Disposition: Payments → planned — Next release")
        doc, _ = build(self.proc)
        self.assertEqual(doc["hierarchy_statistics"]["disposition_counts"],
                         {"decomposed": 2, "planned": 1, "leaf-by-decision": 0, "out-of-scope": 0, "not-recorded": 1})

    def test_comment_without_rationale_is_ignored_with_a_warning(self):
        self.comment("    %% Disposition: Payments → planned")
        doc, warnings = build(self.proc)
        self.assertNotIn("disposition", doc["nodes"]["Payments"])
        self.assertTrue(any("has no rationale" in w for w in warnings))

    def test_bad_comments_are_reported(self):
        self.comment("    %% Disposition: Payments → someday — x\n    %% Disposition: OrderRecord → planned — x\n"
                     "    %% Disposition: Ghost → planned — x")
        doc, warnings = build(self.proc)
        self.assertTrue(any("'someday'" in w for w in warnings))
        self.assertTrue(any("'OrderRecord', which is a entity" in w for w in warnings))
        self.assertTrue(any("'Ghost', which is not a participant" in w for w in warnings))
        self.assertEqual(validate(doc), [])

    def test_comment_on_a_decomposed_control_is_reported(self):
        text = ROOT_DIAGRAM.replace("    %% Decomposition: Orders", "    %% Disposition: Orders → planned — later\n    %% Decomposition: Orders")
        (self.proc / "collaboration.md").write_text(text, encoding="utf-8")
        doc, warnings = build(self.proc)
        self.assertEqual((doc["nodes"]["Orders"]["status"], doc["nodes"]["Orders"]["disposition"]), ("decomposed", "decomposed"))
        self.assertNotIn("disposition_rationale", doc["nodes"]["Orders"])
        self.assertTrue(any("out of date" in w for w in warnings))

    def test_disposition_survives_refresh_and_comment_change(self):
        self.comment("    %% Disposition: Payments → planned — Next release")
        refresh(self.proc, now="2026-12-10T00:00:00Z")
        self.assertEqual(refresh(self.proc, now="2026-12-11T00:00:00Z")[0], "unchanged")
        self.comment("    %% Disposition: Payments → leaf-by-decision — Bank does it")
        self.assertEqual(main(["--check", str(self.proc)]), 1)
        refresh(self.proc, now="2026-12-12T00:00:00Z")
        node = self.read()["nodes"]["Payments"]
        self.assertEqual((node["disposition"], node["status"]), ("leaf-by-decision", "leaf"))

    def test_metadata_only_disposition_is_kept_and_reported_stale(self):
        self.comment("    %% Disposition: Payments → planned — Next release")
        refresh(self.proc, now="2026-12-10T00:00:00Z")
        self.child.write_text(CHILD_DIAGRAM, encoding="utf-8")  # comment removed from the diagram
        status, warnings, _ = refresh(self.proc, check=True)
        self.assertEqual(status, "stale")
        self.assertTrue(any("no '%% Disposition:' comment" in w for w in warnings))
        self.assertEqual(main(["--check", str(self.proc)]), 1)
        refresh(self.proc, now="2026-12-11T00:00:00Z")
        self.assertEqual(self.read()["nodes"]["Payments"]["disposition"], "planned")  # kept, not dropped

    def test_decomposing_a_planned_control_makes_it_decomposed(self):
        self.comment("    %% Disposition: Payments → planned — Next release\n    %% Decomposition: Payments → 02/collaboration.md")
        sub = self.proc / "01" / "02"
        sub.mkdir()
        (sub / "collaboration.md").write_text(GRANDCHILD_DIAGRAM.replace("OrderApi", "Payments"), encoding="utf-8")
        doc, warnings = build(self.proc)
        node = doc["nodes"]["Payments"]
        self.assertEqual((node["status"], node["disposition"]), ("decomposed", "decomposed"))
        self.assertNotIn("disposition_rationale", node)


class OwnershipTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.proc = make_process(self.tmp.name)
        (self.proc / "domain-model.md").write_text(ROOT_DOMAIN, encoding="utf-8")
        (self.proc / "01" / "domain-model.md").write_text(CHILD_DOMAIN, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_owner_column_becomes_domain_classes(self):
        doc, warnings = build(self.proc)
        self.assertEqual(doc["schema_version"], "1.5")
        self.assertEqual(doc["domain_classes"]["domain-model.md"],
                         [{"name": "Order", "owner": "Orders"}, {"name": "Product", "owner": "Catalog"},
                          {"name": "Coupon", "owner": None}])
        self.assertEqual(doc["domain_classes"]["01/domain-model.md"],
                         [{"name": "Order", "owner": "OrderRecord"}, {"name": "Price", "owner": "Pricing"}])
        self.assertEqual(validate(doc), [])

    def test_carry_down_exclusions_are_no_longer_recorded(self):
        doc, warnings = build(self.proc)
        self.assertNotIn("carry_down_exclusions", doc["nodes"]["Orders"])
        self.assertTrue(any("Carry-Down Exclusions table is no longer used" in w for w in warnings))
        self.assertEqual(validate(doc), [])

    def test_exposed_table_becomes_domain_exposed(self):
        (self.proc / "domain-model.md").write_text(ROOT_DOMAIN + "\n## Exposed from Sub-Domains\n\n"
                                                   "| Class | Home | Exposed because |\n|---|---|---|\n"
                                                   "| Price | [01 - Order Handling](01/domain-model.md) | Relates to Order |\n",
                                                   encoding="utf-8")
        doc, _ = build(self.proc)
        self.assertEqual(doc["domain_exposed"], {"domain-model.md": [{"name": "Price", "home": "01", "reason": "Relates to Order"}]})
        self.assertEqual(validate(doc), [])

    def test_owner_from_another_model_or_of_wrong_type_is_reported(self):
        (self.proc / "domain-model.md").write_text(ROOT_DOMAIN.replace("`Orders`", "Pricing").replace(
            "[Catalog](collaboration.md)", "Web"), encoding="utf-8")
        doc, warnings = build(self.proc)
        owners = {e["name"]: e["owner"] for e in doc["domain_classes"]["domain-model.md"]}
        self.assertEqual((owners["Order"], owners["Product"]), (None, None))
        self.assertTrue(any("'Pricing' of 'Order' is not a participant of this model" in w for w in warnings))
        self.assertTrue(any("'Web' of 'Product' is a boundary" in w for w in warnings))
        self.assertEqual(validate(doc), [])

    def test_organization_owner_in_a_process_is_not_recorded(self):
        # organization master data is defined in the orgModel folder's domain-model.md, never in a process
        (self.proc / "domain-model.md").write_text(ROOT_DOMAIN.replace("| — |", "| Organization |"), encoding="utf-8")
        doc, warnings = build(self.proc)
        self.assertEqual(doc["domain_classes"]["domain-model.md"][2], {"name": "Coupon", "owner": None})
        self.assertTrue(any("organization master data is defined in the orgModel folder" in w for w in warnings))
        self.assertEqual(validate(doc), [])

    def test_organization_master_data_is_read_from_the_orgmodel_folder(self):
        from build_metadata import organization_master_data
        (self.proc.parent / "domain-model.md").write_text(
            "## Entities\n\n| Class | Owner |\n|---|---|\n| Catalog | Organization |\n| Draft | Someone |\n", encoding="utf-8")
        self.assertEqual(organization_master_data(self.proc.parent), ["Catalog"])

    def test_table_without_owner_column_is_not_recorded(self):
        (self.proc / "domain-model.md").write_text("## Entities\n\n| Class | What it is |\n|---|---|\n| Order | x |\n",
                                                   encoding="utf-8")
        doc, _ = build(self.proc)
        self.assertNotIn("domain-model.md", doc["domain_classes"])

    def test_refresh_is_stable(self):
        refresh(self.proc, now="2026-12-10T00:00:00Z")
        self.assertEqual(refresh(self.proc, now="2026-12-11T00:00:00Z")[0], "unchanged")
        self.assertEqual(main(["--check", str(self.proc)]), 0)


class IndexTest(unittest.TestCase):
    def test_process_index_shows_dispositions_and_pending_sub_models(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = make_process(tmp)
            child = proc / "01" / "collaboration.md"
            child.write_text(CHILD_DIAGRAM.replace("    Web->>OrderApi: Submit",
                                                   "    %% Disposition: Payments → planned — Next release\n    Web->>OrderApi: Submit"),
                             encoding="utf-8")
            refresh(proc, now="2026-12-10T00:00:00Z")
            text = (proc / "hierarchy-index.md").read_text(encoding="utf-8")
            self.assertIn("## Decomposition Dispositions", text)
            self.assertIn("| 01 - Order Process | 1 | 1 | 0 | 0 | 0 | 0 |", text)
            self.assertIn("| 01 - Order Handling Boundary | 2 | 1 | 1 | 0 | 0 | 0 |", text)
            self.assertIn("| 01/01 - Pricing Engine | 1 | 0 | 0 | 0 | 0 | 1 |", text)
            self.assertIn("| **All models** | 4 | 2 | 1 | 0 | 0 | 1 |", text)
            self.assertIn("- Payment Service (`Payments`) in 01 - Order Handling Boundary: Next release", text)

    def test_index_lists_processes_and_skips_folders_without_diagram(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_process(tmp)
            (Path(tmp) / "02").mkdir()
            (Path(tmp) / "02" / "main.md").write_text("# 02 - Empty\n", encoding="utf-8")
            (Path(tmp) / "03").mkdir()  # completely empty: not listed at all
            (Path(tmp) / "drafts").mkdir()
            (Path(tmp) / "drafts" / "notes.md").write_text("x\n", encoding="utf-8")
            self.assertEqual(main(["--index", tmp]), 0)
            index = json.loads((Path(tmp) / "hierarchy-index.json").read_text(encoding="utf-8"))
            self.assertEqual([(p["folder"], p["name"]) for p in index["processes"]], [("01", "Order Process")])
            self.assertTrue((Path(tmp) / index["processes"][0]["metadata"]).exists())
            self.assertEqual(index["skipped"], [{"folder": "02", "reason": "no collaboration.md"},
                                                {"folder": "drafts", "reason": "not a model folder (name is not two digits)"}])
            self.assertEqual(main(["--check", "--index", tmp]), 0)

    def test_whole_tree_index_lists_every_model_by_number_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_process(tmp)
            main(["--index", tmp])
            text = (Path(tmp) / "hierarchy-index.md").read_text(encoding="utf-8")
            self.assertIn("| [01](01/main.md) | 1 | Order Process |", text)
            self.assertIn("| [01/01](01/01/main.md) | 2 | Order Handling Boundary |", text)  # name from main.md heading
            self.assertIn("| [01/01/01](01/01/01/main.md) | 3 | Pricing Engine |", text)  # no main.md: participant label
            index = json.loads((Path(tmp) / "hierarchy-index.json").read_text(encoding="utf-8"))
            self.assertEqual(index["index_version"], "1.1")
            self.assertEqual(index["processes"][0]["models"],
                             [{"path": "01/01", "level": 2, "name": "Order Handling Boundary"},
                              {"path": "01/01/01", "level": 3, "name": "Pricing Engine"}])

    def test_process_index_names_each_model(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = make_process(tmp)
            refresh(proc, now="2026-12-10T00:00:00Z")
            text = (proc / "hierarchy-index.md").read_text(encoding="utf-8")
            self.assertIn("**Root Process**: 01 - Order Process", text)
            self.assertIn("| 0 | [01 - Order Process](main.md) | [diagram](collaboration.md) | — | — |", text)
            self.assertIn("| 1 | [01 - Order Handling Boundary](01/main.md) | [diagram](01/collaboration.md) | — | — |", text)
            self.assertIn("| 2 | 01/01 - Pricing Engine | [diagram](01/01/collaboration.md) | — | — |", text)
            self.assertIn("M1 --> M2", text)
            # a stale index is reported by --check and rewritten by refresh
            (proc / "hierarchy-index.md").write_text("old\n", encoding="utf-8")
            self.assertEqual(main(["--check", str(proc)]), 1)
            self.assertEqual(refresh(proc)[0], "updated")
            self.assertEqual(main(["--check", str(proc)]), 0)


class OldNamingTest(unittest.TestCase):
    def test_old_sub_model_folder_is_reported_and_nothing_written(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = make_process(tmp)
            (proc / "01").rename(proc / "01-OrderHandlingBoundary")
            with self.assertRaises(OldNamingError):
                build(proc)
            status, _, errors = refresh(proc)
            self.assertEqual(status, "old-naming")
            self.assertTrue(errors[0].endswith("01-OrderHandlingBoundary: " + errors[0].split(": ", 1)[1]))
            self.assertIn("edps-migration-tools", errors[0])
            self.assertFalse((proc / "hierarchy-metadata.json").exists())
            self.assertEqual(main([str(proc)]), 1)

    def test_old_process_folder_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = make_process(tmp)
            old = proc.rename(Path(tmp) / "01 - Order Process")
            self.assertEqual(refresh(old)[0], "old-naming")
            self.assertEqual(main(["--index", tmp]), 1)
            self.assertFalse((Path(tmp) / "hierarchy-index.json").exists())


class RealOrgModelTest(unittest.TestCase):
    def test_every_orgmodel_process_builds_or_is_reported_for_conversion(self):
        """Processes named by number build a valid document; any still using the old
        '[NN] - [Name]' folder name are reported for conversion (PRJ-09 T07), never built."""
        org = REPO_ROOT / "OrgDocument" / "orgModel"
        if not org.is_dir():
            self.skipTest("orgModel not present")
        seen = 0
        for proc in sorted(p for p in org.iterdir() if (p / "collaboration.md").exists()):
            seen += 1
            if proc.name[:2].isdigit() and len(proc.name) > 2:
                with self.assertRaises(OldNamingError):
                    build(proc)
                continue
            existing = json.loads((proc / "hierarchy-metadata.json").read_text(encoding="utf-8"))
            doc, _ = build(proc, existing)
            self.assertEqual(validate(doc), [], proc.name)
        self.assertGreater(seen, 0)

    def test_orgmodel_disposition_baseline(self):
        """PRJ-11 baseline: model 01 has 11 decomposed controls; 01 and 03 have 46 controls with no disposition
        until the remediation (T13) records them."""
        org = REPO_ROOT / "OrgDocument" / "orgModel"
        if not (org / "01" / "collaboration.md").exists():
            self.skipTest("orgModel not present")
        from metadata_schema import disposition_counts
        total = {}
        for proc in ("01", "02", "03"):
            existing = json.loads((org / proc / "hierarchy-metadata.json").read_text(encoding="utf-8"))
            doc, _ = build(org / proc, existing)
            for k, v in disposition_counts(doc["nodes"]).items():
                total[k] = total.get(k, 0) + v
        if total["not-recorded"] != 46:
            self.skipTest("orgModel dispositions have been recorded since the baseline")
        self.assertEqual((total["decomposed"], total["not-recorded"]), (11, 46))


if __name__ == "__main__":
    unittest.main()
