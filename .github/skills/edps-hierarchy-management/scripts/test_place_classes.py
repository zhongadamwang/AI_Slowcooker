"""Tests for place_classes.py: placing a process's classes by the entity placement rule."""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

from place_classes import REF, main, merge_cell, plan, ref_projects
from test_build_metadata import CHILD_DIAGRAM, ROOT_DIAGRAM, make_process

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "edps-hierarchy-validation" / "scripts"))
from check_decomposition_coverage import check  # noqa: E402

# Copied the old way: Order is in the root and in 01, Price in 01 and 01/01, and Price --> Order twice.
ROOT_DOMAIN = """# Domain Model

```mermaid
classDiagram
    class Customer:::actor {
        +name: String
    }
    class Catalog:::entity {
        +Name: String
    }
    class Order:::entity {
        +Number: String
    }
    Order "*" --> "1..*" Catalog : reserves
```

## Entities

| Class | What it is | Owner |
|---|---|---|
| Catalog | Products for sale | Catalog |
| Order | A customer order | Orders |

## Business Rules

1. An order reserves stock.
"""

CHILD_DOMAIN = """# Domain Model

```mermaid
classDiagram
    %% the order and its price
    class Order:::entity {
        +Number: String
        +Date: Date
    }
    class OrderRecord:::entity
    class Price:::entity {
        +Amount: Decimal
    }
    Price --> Order : is charged for
```

## Entities

| Class | What it is | Owner |
|---|---|---|
| OrderRecord | The stored order | OrderRecord |
| Order | A customer order | OrderRecord |
| Price | An order's price | Pricing |

## Carry-Down Exclusions

| Class | Reason |
|---|---|
| Catalog | Read only |
"""

GRANDCHILD_DOMAIN = """# Domain Model

```mermaid
classDiagram
    class Price:::entity {
        +Amount: Decimal
        +Currency: String
    }
    class RuleSet:::entity
    RuleSet --> Price : sets
    Price --> Order : is charged for
```

## Entities

| Class | What it is | Owner |
|---|---|---|
| Price | An order's price | Calc |
| RuleSet | Pricing rules | RuleSet |
"""


def he(findings):
    return [(f["rule"], f["severity"], f["location"]) for f in findings
            if f["rule"].startswith("HE") and f["severity"] != "INFO"]


class PlaceTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.proc = make_process(self.tmp.name)
        self.child, self.grandchild = self.proc / "01", self.proc / "01" / "01"
        # Catalog has a second user at the root, OrderRecord one in 01, so both stay where they are
        (self.proc / "collaboration.md").write_text(
            ROOT_DIAGRAM.replace("    Web->>Orders: Place", "    Web->>Catalog: Search\n    Web->>Orders: Place"), encoding="utf-8")
        (self.child / "collaboration.md").write_text(
            CHILD_DIAGRAM.replace("    Web->>OrderApi: Submit", "    Web->>OrderApi: Submit\n    OrderApi->>OrderRecord: Read"),
            encoding="utf-8")
        (self.proc / "01" / "01" / "main.md").write_text("# 01 - Pricing Engine\n", encoding="utf-8")
        for folder, text in ((self.proc, ROOT_DOMAIN), (self.child, CHILD_DOMAIN), (self.grandchild, GRANDCHILD_DOMAIN)):
            (folder / "domain-model.md").write_text(text, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def run_main(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = main([*args, str(self.proc)])
        return code, out.getvalue()

    def read(self, folder):
        return (folder / "domain-model.md").read_text(encoding="utf-8")

    def test_suggested_homes_must_be_confirmed(self):
        code, out = self.run_main("--apply")
        self.assertEqual(code, 1)
        self.assertIn("NEEDS  Order: suggested home 01", out)
        self.assertIn("NEEDS  Price: suggested home 01/01", out)
        self.assertEqual(self.read(self.proc), ROOT_DOMAIN)  # nothing written

    def test_apply_places_every_class(self):
        code, out = self.run_main("--apply", "--home", "Order=01", "--home", "Price=01/01")
        self.assertEqual(code, 0, out)
        self.assertEqual(he(check(self.proc)), [])
        root, child, grandchild = self.read(self.proc), self.read(self.child), self.read(self.grandchild)
        # one definition, with the attributes of every copy
        self.assertIn("    class Order:::entity {\n        +Number: String\n        +Date: Date\n    }", child)
        self.assertIn("    class Price:::entity {\n        +Amount: Decimal\n        +Currency: String\n    }", grandchild)
        self.assertIn("    class Price:::entity\n", child)
        # Catalog is a class of the process root, shared with every sub-model, so Order --> Catalog moves to Order's
        # home and the root no longer shows Order; the actor is untouched
        self.assertNotIn("Order", root.replace("An order reserves", ""))
        self.assertIn('    Order "*" --> "1..*" Catalog : reserves', child)
        self.assertNotIn("Exposed from Sub-Domains", root)
        self.assertIn("    class Customer:::actor {\n        +name: String\n    }", root)
        # Price --> Order is stated once, in 01, and the grandchild says where
        self.assertEqual((child + grandchild).count("Price --> Order : is charged for\n"), 1)
        self.assertIn("- Price **is charged for** Order (stated in [01](../domain-model.md)).", grandchild)
        self.assertNotIn("| Price | An order's price |", child)
        self.assertNotIn("Carry-Down Exclusions", child)
        self.assertIn("    %% the order and its price\n", child)  # comments in a diagram are kept

    def test_running_again_changes_nothing(self):
        self.run_main("--apply", "--accept-suggested")
        out, problems, *_ = plan(self.proc)
        self.assertEqual((out, problems), ({}, []))

    def test_lifecycles_move_with_their_class(self):
        lifecycle = "### Order\n\n```mermaid\nstateDiagram-v2\n    [*] --> Placed : Place\n```\n"
        (self.proc / "domain-model.md").write_text(
            ROOT_DOMAIN.replace("## Business Rules", "## Lifecycles\n\n" + lifecycle + "\n## Business Rules"), encoding="utf-8")
        (self.child / "domain-model.md").write_text(
            CHILD_DOMAIN + "\n## Lifecycles\n\n### Without a lifecycle\n\n| Class | Reason |\n|---|---|\n| Price | Set once |\n",
            encoding="utf-8")
        code, out = self.run_main("--apply", "--home", "Order=01", "--home", "Price=01/01")
        self.assertEqual(code, 0, out)
        root, child, grandchild = self.read(self.proc), self.read(self.child), self.read(self.grandchild)
        self.assertNotIn("## Lifecycles", root)  # emptied, so removed
        self.assertIn("## Business Rules", root)
        self.assertIn("## Lifecycles\n\n" + lifecycle, child)
        self.assertNotIn("| Price | Set once |", child)
        self.assertIn("## Lifecycles\n\n### Without a lifecycle\n\n| Class | Reason |\n|---|---|\n| Price | Set once |\n", grandchild)
        self.assertEqual(plan(self.proc)[0], {})  # running again changes nothing

    def test_a_lifecycle_already_at_its_home_stays(self):
        lifecycle = "### Catalog\n\n```mermaid\nstateDiagram-v2\n    [*] --> Listed : Search\n```\n"
        text = ROOT_DOMAIN.replace("## Business Rules", "## Lifecycles\n\n" + lifecycle + "\n## Business Rules")
        (self.proc / "domain-model.md").write_text(text, encoding="utf-8")
        self.run_main("--apply", "--home", "Order=01", "--home", "Price=01/01")
        self.assertIn("## Lifecycles\n\n" + lifecycle + "\n## Business Rules", self.read(self.proc))

    def test_master_data_moves_to_the_organization(self):
        code, out = self.run_main("--apply", "--accept-suggested", "--master", "Catalog")
        self.assertEqual(code, 0, out)
        self.assertEqual(he(check(self.proc)), [])
        org, root, child = self.read(self.proc.parent), self.read(self.proc), self.read(self.child)
        # defined once, by the organization; the process draws it by name
        self.assertIn("    class Catalog:::entity {\n        +Name: String\n    }", org)
        self.assertIn("| Catalog | Products for sale |  | Organization |", org)
        self.assertIn("    class Catalog:::entity\n", root)
        self.assertNotIn("| Catalog |", root)
        self.assertIn('Order "*" --> "1..*" Catalog : reserves', child)
        self.assertNotIn("stated in", child)  # a shared class's relationships need no note
        self.assertEqual(plan(self.proc)[0], {})  # running again changes nothing

    def test_no_text_of_a_copy_is_dropped(self):
        # 01 and 01/01 both define Price, with a Requirements column; the home (01/01) has the shorter definition
        child = CHILD_DOMAIN.replace("| Class | What it is | Owner |\n|---|---|---|\n",
                                     "| Class | What it is | Owner | Requirements |\n|---|---|---|---|\n")
        child = child.replace("| OrderRecord | The stored order | OrderRecord |", "| OrderRecord | The stored order | OrderRecord | |")
        child = child.replace("| Order | A customer order | OrderRecord |", "| Order | A customer order | OrderRecord | R-001 |")
        child = child.replace("| Price | An order's price | Pricing |",
                              "| Price | An order's price, after discounts and tax | Pricing | R-002, R-004 |")
        child = child.replace("        +Amount: Decimal\n", "        +Amount: Decimal\n        %% rounded to cents\n")
        grandchild = GRANDCHILD_DOMAIN.replace("| Class | What it is | Owner |\n|---|---|---|\n",
                                               "| Class | What it is | Owner | Requirements |\n|---|---|---|---|\n")
        grandchild = grandchild.replace("| Price | An order's price | Calc |", "| Price | An order's price | Calc | R-002, R-007 |")
        grandchild = grandchild.replace("| RuleSet | Pricing rules | RuleSet |", "| RuleSet | Pricing rules | RuleSet | |")
        grandchild = grandchild.replace("        +Currency: String\n", "        +Currency: String\n        %% ISO 4217\n")
        # the root's Order has a different wording, which cannot be merged
        root = ROOT_DOMAIN.replace("| Order | A customer order | Orders |", "| Order | What a customer buys (R-003) | Orders |")
        for folder, text in ((self.proc, root), (self.child, child), (self.grandchild, grandchild)):
            (folder / "domain-model.md").write_text(text, encoding="utf-8")

        code, out = self.run_main("--apply", "--home", "Order=01", "--home", "Price=01/01")
        self.assertEqual(code, 0, out)
        child, grandchild = self.read(self.child), self.read(self.grandchild)
        # the fuller definition wins, the references of both copies are kept, the home's owner stays
        self.assertIn("| Price | An order's price, after discounts and tax | Calc | R-002, R-007, R-004 |", grandchild)
        self.assertIn("        %% rounded to cents\n", grandchild)
        self.assertIn("        %% ISO 4217\n", grandchild)
        # a different wording keeps the home's, adds the other copy's references in the same column and is reported
        self.assertIn("| Order | A customer order (R-003) | OrderRecord | R-001 |", child)
        self.assertIn("MANUAL 01: Order's What it is differs in the process root: 'What a customer buys (R-003)'", out)
        self.assertEqual(plan(self.proc)[0], {})  # running again changes nothing

    def test_equivalent_headings_and_a_missing_reference_column(self):
        # 01 says Definition and Source; the home of Price (01/01) says What it is, has no Price row and no
        # reference column, and 01 has a Notes column the home lacks
        child = CHILD_DOMAIN.replace(
            "| Class | What it is | Owner |\n|---|---|---|\n"
            "| OrderRecord | The stored order | OrderRecord |\n"
            "| Order | A customer order | OrderRecord |\n"
            "| Price | An order's price | Pricing |\n",
            "| Class | Definition | Owner | Source | Notes |\n|---|---|---|---|---|\n"
            "| OrderRecord | The stored order | OrderRecord | | |\n"
            "| Order | A customer order | OrderRecord | R-001 | |\n"
            "| Price | An order's price | Pricing | R-010 to R-016 | In cents |\n")
        grandchild = GRANDCHILD_DOMAIN.replace("| Price | An order's price | Calc |\n", "")
        for folder, text in ((self.child, child), (self.grandchild, grandchild)):
            (folder / "domain-model.md").write_text(text, encoding="utf-8")

        code, out = self.run_main("--apply", "--home", "Order=01", "--home", "Price=01/01")
        self.assertEqual(code, 0, out)
        grandchild = self.read(self.grandchild)
        # the reference column is added to the home's table; the definition lands under What it is
        self.assertIn("| Class | What it is | Owner | Source |\n|---|---|---|---|\n", grandchild)
        self.assertIn("| RuleSet | Pricing rules | RuleSet |  |\n", grandchild)
        self.assertIn("| Price | An order's price | Pricing | R-010 to R-016 |\n", grandchild)
        # text with no matching column is reported
        self.assertIn("MANUAL 01/01: Price's Notes in 01 has no column in its home's table: 'In cents'", out)
        self.assertEqual(plan(self.proc)[0], {})  # running again changes nothing


    def test_merged_references_name_their_projects(self):
        # 01 cites R-005 in its Source column; the home of Price (01/01) cites PRJ-02 R-005
        child = CHILD_DOMAIN.replace("| Class | What it is | Owner |\n|---|---|---|\n",
                                     "| Class | What it is | Owner | Source |\n|---|---|---|---|\n")
        child = child.replace("| OrderRecord | The stored order | OrderRecord |", "| OrderRecord | The stored order | OrderRecord | |")
        child = child.replace("| Order | A customer order | OrderRecord |", "| Order | A customer order | OrderRecord | |")
        child = child.replace("| Price | An order's price | Pricing |", "| Price | An order's price | Pricing | R-005 |")
        grandchild = GRANDCHILD_DOMAIN.replace("| Class | What it is | Owner |\n|---|---|---|\n",
                                               "| Class | What it is | Owner | Source |\n|---|---|---|---|\n")
        grandchild = grandchild.replace("| Price | An order's price | Calc |", "| Price | An order's price | Calc | PRJ-02 R-005 |")
        grandchild = grandchild.replace("| RuleSet | Pricing rules | RuleSet |", "| RuleSet | Pricing rules | RuleSet | |")
        (self.grandchild / "domain-model.md").write_text(grandchild, encoding="utf-8")
        (self.child / "domain-model.md").write_text(child, encoding="utf-8")
        _, out = self.run_main("--home", "Order=01", "--home", "Price=01/01")
        self.assertIn("MANUAL 01/01: Price's Source cites R-005 from 01, which names no project", out)

        # once 01 states its project, the reference is written with it
        (self.child / "domain-model.md").write_text("**Source Requirements**: PRJ-03 R-005\n\n" + child, encoding="utf-8")
        code, out = self.run_main("--apply", "--home", "Order=01", "--home", "Price=01/01")
        self.assertEqual(code, 0, out)
        self.assertNotIn("names no project", out)
        self.assertIn("| Price | An order's price | Calc | PRJ-02 R-005, PRJ-03 R-005 |", self.read(self.grandchild))
        self.assertEqual(plan(self.proc)[0], {})

    def test_moved_row_with_an_owner_from_elsewhere_is_flagged(self):
        (self.grandchild / "domain-model.md").write_text(GRANDCHILD_DOMAIN.replace("| Price | An order's price | Calc |\n", ""),
                                                         encoding="utf-8")
        _, out = self.run_main("--home", "Order=01", "--home", "Price=01/01")
        self.assertIn("MANUAL 01/01: Price moved here; its owner Pricing is not a participant", out)


class MergeCellTest(unittest.TestCase):
    def test_a_range_is_kept_whole_and_covers_its_numbers(self):
        self.assertEqual(merge_cell([("01", "R-010 to R-016"), ("", "R-012, R-020")]), ("R-010 to R-016, R-020", [], []))
        self.assertEqual(merge_cell([("01", "R-010–R-016"), ("", "R-010 to R-016")])[0], "R-010–R-016")

    def test_a_project_prefix_stays_with_its_reference(self):
        self.assertEqual(merge_cell([("01", "R-001"), ("", "PRJ-01 R-003")]), ("R-001, PRJ-01 R-003", [], []))
        # PRJ-01 R-003 is not R-003 of the home's own project
        self.assertEqual(merge_cell([("01", "R-003"), ("", "PRJ-01 R-003")])[0], "R-003, PRJ-01 R-003")

    def test_an_id_with_a_prefix_of_several_parts_is_kept_whole(self):
        self.assertEqual(REF.findall("see SCOPE-ABC-001 and PRJ-01 SCOPE-ABC-003"), ["SCOPE-ABC-001", "PRJ-01 SCOPE-ABC-003"])
        self.assertEqual(merge_cell([("01", "SCOPE-ABC-001"), ("", "SCOPE-ABC-001, SCOPE-ABC-002")]),
                         ("SCOPE-ABC-001, SCOPE-ABC-002", [], []))
        self.assertEqual(merge_cell([("01", "SCOPE-ABC-001 to SCOPE-ABC-005"), ("", "SCOPE-ABC-003, ABC-003")])[0],
                         "SCOPE-ABC-001 to SCOPE-ABC-005, ABC-003")

    def test_a_reference_belongs_to_its_models_project(self):
        cell = [("01", "PRJ-02 R-005"), ("", "R-005")]
        self.assertEqual(merge_cell(cell, {"01": None, "": "PRJ-02"}), ("PRJ-02 R-005", [], []))
        self.assertEqual(merge_cell(cell, {"01": None, "": "PRJ-03"}), ("PRJ-02 R-005, PRJ-03 R-005", [], []))
        # the model names no project: the reference is kept as written and reported
        self.assertEqual(merge_cell(cell, {"01": None, "": None}), ("PRJ-02 R-005, R-005", [], [("", "R-005")]))

    def test_projects_are_written_only_when_a_cell_mixes_them(self):
        self.assertEqual(merge_cell([("01", "R-001"), ("", "R-002")], {"01": "PRJ-02", "": "PRJ-02"}), ("R-001, R-002", [], []))
        # the home's list takes its project from its first reference
        self.assertEqual(merge_cell([("01", "R-001, R-002"), ("", "R-009")], {"01": "PRJ-02", "": "PRJ-03"}),
                         ("PRJ-02 R-001, R-002, PRJ-03 R-009", [], []))
        self.assertEqual(merge_cell([("01", "R-001"), ("", "PRJ-03 R-009")], {"01": None, "": None}),
                         ("R-001, PRJ-03 R-009", [], [("01", "R-001")]))

    def test_bracketed_references(self):
        self.assertEqual(REF.findall("**Source Requirements**: PRJ-01 [R-001], [R-003]; [R-010]–[R-016]"),
                         ["PRJ-01 [R-001]", "[R-003]", "[R-010]–[R-016]"])
        self.assertEqual(ref_projects("PRJ-01 [R-001], [R-003]"), [("PRJ-01 [R-001]", "PRJ-01", True), ("[R-003]", "PRJ-01", True)])
        # a bracketed range covers the ids inside it, whichever way they are written
        self.assertEqual(merge_cell([("01", "[R-001]–[R-007]"), ("", "R-004, [R-009]")]), ("[R-001]–[R-007], [R-009]", [], []))
        # the project goes before the bracket
        self.assertEqual(merge_cell([("01", "[R-001]"), ("", "R-009")], {"01": "PRJ-02", "": "PRJ-03"}),
                         ("PRJ-02 [R-001], PRJ-03 R-009", [], []))

    def test_a_project_alone_is_not_a_reference(self):
        text, differing, _ = merge_cell([("01", "Pricing rules"), ("", "Rules agreed in PRJ-02")])
        self.assertEqual(text, "Pricing rules")
        self.assertEqual(differing, [("", "Rules agreed in PRJ-02")])


if __name__ == "__main__":
    unittest.main()
