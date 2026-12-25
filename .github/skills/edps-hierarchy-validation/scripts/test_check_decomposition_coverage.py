"""Tests for the HC and HE rules (check_decomposition_coverage.py)."""
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from check_decomposition_coverage import check, main, summary

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "edps-hierarchy-management" / "scripts"))
from test_build_metadata import CHILD_DIAGRAM, GRANDCHILD_DIAGRAM, ROOT_DIAGRAM, make_process  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[4]

# Fixture tree (from edps-hierarchy-management's tests):
#   01        Orders (control, decomposed → 01), Catalog (entity)
#   01/01     Pricing (control, decomposed → 01/01), Payments (control), OrderRecord (entity)
#   01/01/01  Calc (control), RuleSet (entity)
# Homes: Catalog 01; Order, OrderRecord 01/01; Price, RuleSet 01/01/01.
# Price relates to Order, so it is exposed one level above its home. RuleSet is internal. Catalog, a class of the
# process root, is shared with every sub-model: Order --> Catalog is stated in Order's home and exposes nothing.
ROOT_DOMAIN = """# Domain Model

```mermaid
classDiagram
    class Customer:::actor
    class Catalog:::entity {
        +Name: String
    }
```

## Entities

| Class | What it is | Owner |
|---|---|---|
| Catalog | Products for sale | Catalog |
"""

CHILD_DOMAIN = """# Domain Model

```mermaid
classDiagram
    class Order:::entity {
        +Number: String
    }
    class OrderRecord:::entity
    class Price:::entity
    class Catalog:::entity
    Price --> Order : is charged for
    Order "*" --> "1..*" Catalog : reserves
```

## Entities

| Class | Owner |
|---|---|
| OrderRecord | OrderRecord |
| Order | OrderRecord |

## Exposed from Sub-Domains

| Class | Home | Exposed because |
|---|---|---|
| Price | [01 - Pricing Engine](01/domain-model.md) | Relates to Order |
"""

GRANDCHILD_DOMAIN = """# Domain Model

```mermaid
classDiagram
    class Price:::entity {
        +Amount: Decimal
    }
    class RuleSet:::entity
    RuleSet --> Price : sets
```

## Entities

| Class | Owner |
|---|---|
| RuleSet | RuleSet |
| Price | Calc |
"""

ORG_DOMAIN = """# Organization — Domain Model

```mermaid
classDiagram
    class Catalog:::entity {
        +Name: String
    }
```

## Entities

| Class | What it is | Owner |
|---|---|---|
| Catalog | Products for sale | Organization |
"""

PAYMENTS = "    %% Disposition: Payments → leaf-by-decision — The bank charges the card\n"
CALC = "    %% Disposition: Calc → out-of-scope — Pricing rules are maintained by finance\n"


def rules(findings, severity=None):
    return sorted((f["rule"], f["severity"]) for f in findings if severity in (None, f["severity"]))


class CoverageTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.proc = make_process(self.tmp.name)
        self.child, self.grandchild = self.proc / "01", self.proc / "01" / "01"
        # a second user keeps Catalog and OrderRecord at home in their own models
        self.write(self.proc, "collaboration.md",
                   ROOT_DIAGRAM.replace("    Web->>Orders: Place", "    Web->>Catalog: Search\n    Web->>Orders: Place"))
        self.write(self.proc, "domain-model.md", ROOT_DOMAIN)
        self.write(self.child, "domain-model.md", CHILD_DOMAIN)
        self.write(self.grandchild, "domain-model.md", GRANDCHILD_DOMAIN)
        self.set_child(PAYMENTS)
        self.set_grandchild(CALC)

    def tearDown(self):
        self.tmp.cleanup()

    @staticmethod
    def write(folder, name, text):
        (folder / name).write_text(text, encoding="utf-8")

    def set_child(self, comments):
        self.write(self.child, "collaboration.md",
                   CHILD_DIAGRAM.replace("    Web->>OrderApi: Submit", comments + "    Web->>OrderApi: Submit\n    OrderApi->>OrderRecord: Read"))

    def set_grandchild(self, comments):
        self.write(self.grandchild, "collaboration.md",
                   GRANDCHILD_DIAGRAM.replace("    OrderApi->>Calc", comments + "    OrderApi->>Calc"))

    def test_complete_tree_passes(self):
        findings = check(self.proc)
        self.assertEqual(findings, [])
        self.assertTrue(all(r["status"] == "PASS" for r in summary(findings).values()))
        with redirect_stdout(io.StringIO()):
            self.assertEqual(main([str(self.proc)]), 0)

    # HC-1
    def test_control_without_disposition_is_an_error_in_strict_mode(self):
        self.set_child("")
        findings = check(self.proc)
        self.assertEqual(rules(findings), [("HC-1", "ERROR")])
        self.assertEqual(findings[0]["location"], "01/collaboration.md: Payments")
        with redirect_stdout(io.StringIO()):
            self.assertEqual(main([str(self.proc)]), 1)

    def test_relaxed_mode_makes_hc1_a_warning(self):
        self.set_child("")
        self.assertEqual(rules(check(self.proc, relaxed=True)), [("HC-1", "WARNING")])
        with redirect_stdout(io.StringIO()):
            self.assertEqual(main(["--relaxed", str(self.proc)]), 0)

    def test_decomposed_controls_need_no_comment(self):
        hc1 = [f["location"] for f in check(self.proc) if f["rule"] == "HC-1"]
        self.assertEqual(hc1, [])  # Orders and Pricing are decomposed, without comments

    # HC-2
    def test_comment_without_rationale(self):
        self.set_child("    %% Disposition: Payments → planned\n")
        self.assertEqual(rules(check(self.proc)), [("HC-1", "ERROR"), ("HC-2", "WARNING")])

    # HE-1
    def test_entity_with_no_class_is_an_error(self):
        self.write(self.child, "domain-model.md", CHILD_DOMAIN.replace("| OrderRecord | OrderRecord |\n", "")
                   .replace("    class OrderRecord:::entity\n", ""))
        findings = check(self.proc)
        self.assertEqual(rules(findings), [("HE-1", "ERROR")])
        self.assertIn("OrderRecord", findings[0]["location"])

    def test_domain_class_maps_an_entity_to_its_class(self):
        self.write(self.child, "domain-model.md", CHILD_DOMAIN.replace("| OrderRecord | OrderRecord |\n", "")
                   .replace("    class OrderRecord:::entity\n", ""))
        meta = self.proc / "hierarchy-metadata.json"
        from build_metadata import refresh
        refresh(self.proc, now="2026-12-15T00:00:00Z")
        doc = json.loads(meta.read_text(encoding="utf-8"))
        doc["nodes"]["OrderRecord"]["domain_class"] = "Order"
        meta.write_text(json.dumps(doc), encoding="utf-8")
        self.assertEqual(check(self.proc), [])

    def test_missing_domain_model_is_an_error_per_entity(self):
        (self.grandchild / "domain-model.md").unlink()
        findings = check(self.proc)
        self.assertIn(("HE-1", "ERROR"), rules(findings))
        self.assertTrue(any("01/01/domain-model.md does not exist" in f["message"] for f in findings))

    def test_class_diagram_class_resolves_an_entity(self):
        text = ROOT_DOMAIN.replace("| Catalog | Products for sale | Catalog |\n", "")
        self.write(self.proc, "domain-model.md", text)
        self.assertNotIn(("HE-1", "ERROR"), rules(check(self.proc)))  # Catalog is still in the class diagram

    # HE-2
    def test_table_without_owner_column_warns_per_class(self):
        self.write(self.proc, "domain-model.md", ROOT_DOMAIN.replace("| Class | What it is | Owner |\n|---|---|---|", "| Class | What it is |\n|---|---|")
                   .replace("sale | Catalog |", "sale |"))
        findings = check(self.proc)
        self.assertEqual(rules(findings), [("HE-2", "WARNING")])
        self.assertIn("add an Owner column", findings[0]["message"])

    def test_empty_owner_warns(self):
        self.write(self.child, "domain-model.md", CHILD_DOMAIN.replace("| Order | OrderRecord |", "| Order | — |"))
        findings = check(self.proc)
        self.assertEqual([(f["rule"], f["location"]) for f in findings], [("HE-2", "01/domain-model.md: Order")])

    def test_owner_from_another_model_warns(self):
        self.write(self.child, "domain-model.md", CHILD_DOMAIN.replace("| Order | OrderRecord |", "| Order | Orders |"))
        findings = check(self.proc)
        self.assertEqual(rules(findings), [("HE-2", "WARNING")])
        self.assertIn("'Orders' is not a control or entity participant of this model", findings[0]["message"])

    def test_model_without_participants_is_skipped(self):
        proc = Path(self.tmp.name) / "02"
        proc.mkdir()
        self.write(proc, "main.md", "# 02 - Pointer\n")
        self.write(proc, "collaboration.md", "# Collaboration\n\nSee process 01.\n")
        self.write(proc, "domain-model.md", "## Entities\n\n| Class | Owner |\n|---|---|\n| Invoice | |\n")
        findings = check(proc)
        self.assertEqual(rules(findings), [("HE-2", "INFO")])
        self.assertEqual(summary(findings)["HE-2"]["status"], "PASS")

    def test_class_defined_in_two_processes_is_an_error(self):
        proc = Path(self.tmp.name) / "02"
        proc.mkdir()
        self.write(proc, "main.md", "# 02 - Billing\n")
        self.write(proc, "collaboration.md", "# Collaboration\n\nSee process 01.\n")
        self.write(proc, "domain-model.md", "## Entities\n\n| Class | Owner |\n|---|---|\n| Order | |\n")
        found = [f for f in check(self.proc) if f["rule"] == "HE-3"]
        self.assertEqual([(f["severity"], f["location"]) for f in found], [("ERROR", "01/domain-model.md: Order")])
        self.assertIn("also defined in process 02", found[0]["message"])

    def only(self, rule, severity, location):
        """The single finding, with this rule, severity and location."""
        findings = check(self.proc)
        self.assertEqual([(f["rule"], f["severity"], f["location"]) for f in findings], [(rule, severity, location)])
        return findings[0]

    def edit(self, folder, text, *pairs):
        for old, new in pairs:
            self.assertIn(old, text)
            text = text.replace(old, new)
        self.write(folder, "domain-model.md", text)

    # HE-3
    def test_class_defined_in_two_models_is_an_error(self):
        self.edit(self.child, CHILD_DOMAIN, ("| Order | OrderRecord |\n", "| Order | OrderRecord |\n| Price | Pricing |\n"))
        findings = check(self.proc)
        he3 = [f for f in findings if f["rule"] == "HE-3"]
        self.assertEqual([(f["location"], f["model"]) for f in he3], [("01/01/domain-model.md: Price", "01/01")])
        self.assertIn("defined in 2 models (01, 01/01)", he3[0]["message"])

    def test_class_owned_by_a_decomposed_control_belongs_below(self):
        self.edit(self.proc, ROOT_DOMAIN, ("| Catalog | Products for sale | Catalog |\n",
                                          "| Catalog | Products for sale | Catalog |\n| Coupon | A discount | Orders |\n"))
        found = [f for f in check(self.proc) if f["rule"] == "HE-3"]
        self.assertEqual([(f["severity"], f["location"], f["model"]) for f in found],
                         [("ERROR", "domain-model.md: Coupon", "01")])

    def test_entity_used_only_by_a_decomposed_control_warns(self):
        self.write(self.proc, "collaboration.md", ROOT_DIAGRAM)
        self.assertEqual(self.only("HE-3", "WARNING", "domain-model.md: Catalog")["model"], "01")

    def test_reference_with_attributes_is_a_second_definition(self):
        self.edit(self.child, CHILD_DOMAIN, ("    class Catalog:::entity\n", "    class Catalog:::entity {\n        +Name: String\n    }\n"))
        self.assertIn("drawn with attributes", self.only("HE-3", "ERROR", "01/domain-model.md: Catalog")["message"])

    def test_undefined_class_is_reported_once_per_model_without_side_effects(self):
        self.edit(self.child, CHILD_DOMAIN, ("| Order | OrderRecord |\n", ""))
        findings = check(self.proc)
        self.assertEqual([(f["rule"], f["severity"], f["location"]) for f in findings],
                         [("HE-3", "WARNING", "01/domain-model.md: Order")])

    def test_class_owned_by_a_planned_control_is_pending(self):
        self.set_child("    %% Disposition: Payments → planned — Card payments next release\n")
        self.edit(self.child, CHILD_DOMAIN, ("| Order | OrderRecord |\n", "| Order | OrderRecord |\n| Charge | Payments |\n"))
        self.assertIn("pending allocation", self.only("HE-3", "INFO", "01/domain-model.md: Charge")["message"])
        self.assertEqual(summary(check(self.proc))["HE-3"]["status"], "PASS")

    # HE-4
    def test_internal_class_shown_in_a_parent_is_an_error(self):
        self.edit(self.child, CHILD_DOMAIN, ("    class Price:::entity\n", "    class Price:::entity\n    class RuleSet:::entity\n"))
        self.assertIn("internal to 01/01", self.only("HE-4", "ERROR", "01/domain-model.md: RuleSet")["message"])

    def test_justified_class_not_in_the_exposed_table_is_an_error(self):
        self.write(self.child, "domain-model.md", CHILD_DOMAIN[:CHILD_DOMAIN.index("## Exposed")])
        self.assertIn("relates to Order", self.only("HE-4", "ERROR", "01/domain-model.md: Price")["message"])

    def test_exposed_row_needs_the_right_home_and_a_reason(self):
        self.edit(self.child, CHILD_DOMAIN, ("(01/domain-model.md)", "(../domain-model.md)"), ("| Relates to Order |", "| — |"))
        self.assertEqual(rules(check(self.proc)), [("HE-4", "ERROR"), ("HE-4", "ERROR")])

    def test_class_of_this_model_cannot_be_listed_as_exposed(self):
        self.write(self.grandchild, "domain-model.md", GRANDCHILD_DOMAIN +
                   "\n## Exposed from Sub-Domains\n\n| Class | Home | Exposed because |\n|---|---|---|\n| Order | [x](../domain-model.md) | Price |\n")
        self.only("HE-4", "ERROR", "01/01/domain-model.md: Order")

    def test_context_class_from_above_needs_no_row(self):
        self.edit(self.grandchild, GRANDCHILD_DOMAIN, ("    class RuleSet:::entity\n", "    class RuleSet:::entity\n    class Order:::entity\n    Price --> Order : is charged for\n"))
        self.assertEqual(check(self.proc), [])

    # HE-5
    def test_relationship_to_a_root_class_is_stated_where_it_is_used(self):
        # Catalog is a class of the process root, shared with every sub-model: Price --> Catalog belongs in Price's home
        self.edit(self.grandchild, GRANDCHILD_DOMAIN, ("    RuleSet --> Price : sets\n", "    RuleSet --> Price : sets\n    class Catalog:::entity\n    Price --> Catalog : applies to\n"))
        self.assertEqual(check(self.proc), [])

    def test_crossing_relationship_must_be_stated_where_it_crosses(self):
        self.edit(self.grandchild, GRANDCHILD_DOMAIN, ("    RuleSet --> Price : sets\n", "    RuleSet --> Price : sets\n    class OrderRecord:::entity\n    Price --> OrderRecord : stored in\n"))
        self.assertEqual(self.only("HE-5", "ERROR", "01/domain-model.md: Price → OrderRecord")["model"], "01")

    def test_relationship_arrows_are_all_read(self):
        for arrow in ("-->", "..>", "--|>", "<|--", "*--", "o--", "--", '"1" *-- "0..1"', "--*"):
            with self.subTest(arrow=arrow):
                self.edit(self.child, CHILD_DOMAIN, ("Price --> Order", f"Price {arrow} Order"))
                self.assertEqual(check(self.proc), [])

    # organization master data
    def make_catalog_master_data(self):
        """Catalog moves to the organization's domain model; the process draws it by name only."""
        (Path(self.tmp.name) / "domain-model.md").write_text(ORG_DOMAIN, encoding="utf-8")
        self.edit(self.proc, ROOT_DOMAIN, ("    class Catalog:::entity {\n        +Name: String\n    }\n", "    class Catalog:::entity\n"),
                  ("| Catalog | Products for sale | Catalog |\n", ""))

    def test_master_data_is_owned_by_the_organization_and_referenced_where_used(self):
        self.make_catalog_master_data()
        self.assertEqual(check(self.proc), [])
        out = io.StringIO()
        with redirect_stdout(out):
            main(["--homes", str(self.proc)])
        self.assertIn("  organization (1): Catalog^\n", out.getvalue())

    def test_master_data_defined_in_a_process_is_an_error(self):
        (Path(self.tmp.name) / "domain-model.md").write_text(ORG_DOMAIN, encoding="utf-8")
        found = [f for f in check(self.proc) if f["rule"] == "HE-3"]
        self.assertEqual([(f["severity"], f["location"]) for f in found], [("ERROR", "domain-model.md: Catalog")])
        self.assertIn("organization master data", found[0]["message"])

    def test_master_data_relationship_is_stated_in_the_other_class_home(self):
        # Order --> Catalog moved up to the root, with Order drawn there: Order's home 01 must state it
        self.make_catalog_master_data()
        self.edit(self.child, CHILD_DOMAIN, ('    Order "*" --> "1..*" Catalog : reserves\n', ""))
        self.edit(self.proc, ROOT_DOMAIN.replace("    class Catalog:::entity {\n        +Name: String\n    }\n", "    class Catalog:::entity\n")
                  .replace("| Catalog | Products for sale | Catalog |\n", ""),
                  ("    class Catalog:::entity\n", '    class Catalog:::entity\n    class Order:::entity\n    Order "*" --> "1..*" Catalog : reserves\n'))
        findings = check(self.proc)
        self.assertEqual(rules(findings), [("HE-4", "ERROR"), ("HE-5", "ERROR")])
        self.assertIn("internal to 01", findings[0]["message"])  # master data does not justify showing Order at the root
        self.assertEqual((findings[1]["location"], findings[1]["model"]), ("01/domain-model.md: Order → Catalog", "01"))
        self.assertIn("Catalog is organization master data", findings[1]["message"])

    def test_organization_owner_in_a_process_is_not_recorded(self):
        self.edit(self.child, CHILD_DOMAIN, ("| Order | OrderRecord |", "| Order | Organization |"))
        found = [f for f in check(self.proc) if f["rule"] == "HE-2"]
        self.assertEqual([(f["severity"], f["location"]) for f in found], [("WARNING", "01/domain-model.md: Order")])
        self.assertIn("not in a process", found[0]["message"])

    # HT-1
    def test_references_name_their_project_when_a_process_cites_several(self):
        table = ("| Class | Owner |\n|---|---|\n| OrderRecord | OrderRecord |\n| Order | OrderRecord |",
                 "| Class | Owner | Requirements |\n|---|---|---|\n| OrderRecord | OrderRecord | R-004 |\n| Order | OrderRecord | PRJ-02 R-001, R-002 |")
        self.edit(self.child, "**Source Requirements**: PRJ-01 R-007, R-008 to R-010\n\n" + CHILD_DOMAIN, table)
        found = [(f["severity"], f["location"], f["message"]) for f in check(self.proc) if f["rule"] == "HT-1"]
        # R-008 to R-010 and R-002 follow a reference that names a project; R-004 names none
        self.assertEqual(found, [("WARNING", "01/domain-model.md: OrderRecord",
                                  "R-004 names no project, but this process cites PRJ-01, PRJ-02; write it as '<project> R-004'")])
        self.assertEqual(summary(check(self.proc))["HT-1"]["status"], "FAIL")

    def test_bracketed_references_name_their_project(self):
        # the form edps-diagram-generatecollaboration writes: the project before the first bracketed reference
        self.write(self.child, "collaboration.md", "**Source Requirements**: PRJ-01 [R-001], [R-003]\n\n" +
                   (self.child / "collaboration.md").read_text(encoding="utf-8"))
        self.write(self.proc, "collaboration.md", "**Source Requirements**: PRJ-02 [R-001]–[R-007]\n\n" +
                   (self.proc / "collaboration.md").read_text(encoding="utf-8"))
        self.assertEqual([f for f in check(self.proc) if f["rule"] == "HT-1"], [])
        self.write(self.grandchild, "collaboration.md", "**Source Requirements**: [R-002]\n\n" +
                   (self.grandchild / "collaboration.md").read_text(encoding="utf-8"))
        self.assertEqual([(f["location"], f["message"][:30]) for f in check(self.proc) if f["rule"] == "HT-1"],
                         [("01/01/collaboration.md: Source Requirements", "[R-002] names no project, but ")])

    def test_references_of_one_project_need_not_name_it(self):
        self.write(self.child, "collaboration.md", "**Source Requirements**: PRJ-01 R-007\n\n" +
                   (self.child / "collaboration.md").read_text(encoding="utf-8"))
        self.edit(self.child, CHILD_DOMAIN, ("| Class | Owner |\n|---|---|\n| OrderRecord | OrderRecord |",
                                             "| Class | Owner | Source |\n|---|---|---|\n| OrderRecord | OrderRecord | R-004 |"),
                  ("| Order | OrderRecord |", "| Order | OrderRecord | |"))
        self.assertEqual([f for f in check(self.proc) if f["rule"] == "HT-1"], [])

    def test_homes_lists_each_class_once(self):
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(main(["--homes", str(self.proc)]), 0)
        self.assertIn("  root (1): Catalog\n  01 (2): Order, OrderRecord\n  01/01 (2): Price, RuleSet\n", out.getvalue())

    def test_json_output(self):
        self.set_child("")
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(main(["--json", "--relaxed", str(self.proc)]), 0)
        report = json.loads(out.getvalue())
        self.assertEqual(report["mode"], "relaxed")
        result = report["processes"][str(self.proc)]
        self.assertEqual(result["rules"]["HC-1"], {"name": "Control Disposition Coverage", "status": "FAIL",
                                                   "errors": 0, "warnings": 1, "info": 0})


class RealOrgModelTest(unittest.TestCase):
    def test_repository_orgmodel_has_no_errors(self):
        """When the skills sit in a repository with an orgModel, every process in it passes HC and HE in strict mode.
        Skipped in a repository without one."""
        org = REPO_ROOT / "OrgDocument" / "orgModel"
        processes = sorted(p for p in org.glob("[0-9][0-9]") if (p / "collaboration.md").is_file())
        if not processes:
            self.skipTest("no orgModel in this repository")
        for proc in processes:
            with self.subTest(process=proc.name):
                self.assertEqual([(f["rule"], f["location"]) for f in check(proc) if f["severity"] == "ERROR"], [])


if __name__ == "__main__":
    unittest.main()
