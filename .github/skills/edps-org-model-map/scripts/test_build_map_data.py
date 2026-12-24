"""Tests for build_map_data and map_format.

The fixture is a two-process orgModel. Its hierarchy-metadata.json and hierarchy-index.json
are produced by edps-hierarchy-management's build_metadata.py, so the test covers the real chain
orgModel -> metadata -> map data.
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
REPO_ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO_ROOT / ".github/skills/edps-hierarchy-management/scripts"))

from build_map_data import build, main, parse_class_diagrams  # noqa: E402
from map_format import validate  # noqa: E402
import build_metadata  # noqa: E402

ROOT_DIAGRAM = """```mermaid
sequenceDiagram
    %% Stereotypes: Customer=actor | Web=boundary, Orders=control, Catalog=entity | Invoice=entity, AuditLog=entity
    participant Customer as "Customer"
    %% Decomposition: Orders → 01/collaboration.md
    box rgb(235, 245, 255) "Online Store"
        participant Web as "Web Shop"
        participant Orders as "Order Handling"
        participant Catalog as "Product Catalog"
    end
    box "Back Office"
        participant Invoice as "Invoice"
    end
    participant AuditLog as "Audit Log"
    Customer->>Web: Browse
    Web->>Orders: Place order
    Orders->>Catalog: Reserve item
    Orders->>Invoice: Bill
    Invoice->>AuditLog: Record
```
"""

ROOT_CLASSES = """# Domain Model

```mermaid
classDiagram
    %% Entities
    class Catalog:::entity {
        +catalog_id: String
        -notes: String
        +list(): Item[]
    }
    class Invoice {
        +String invoice_id
        <<entity>>
    }
    Invoice : +amount: Decimal
    class Customer
    Catalog "1" --> "*" Invoice : lists
    Customer --> Catalog : browses
    Invoice ..> OrderRecord : bills
    Supplier -- Warehouse
    classDef entity fill:#f3e5f5
    this line is not mermaid
```
"""

CHILD_DIAGRAM = """```mermaid
sequenceDiagram
    %% Stereotypes: Web=actor | OrderApi=boundary, Pricing=control, OrderRecord=entity
    participant Web as "Web Shop"
    box "Order Intake"
        participant OrderApi as "Order API"
        participant Pricing as "Pricing Engine"
        participant OrderRecord as "Order Record"
    end
    Web->>OrderApi: Submit
    OrderApi->>Pricing: Price
    Pricing->>OrderRecord: Save
```
"""

CHILD_CLASSES = """```mermaid
classDiagram
    class OrderRecord {
        +order_id: String
        #total: Money
        +place()
        +cancel(): Boolean
    }
    class RuleSet {
        +rule_id: String
    }
    RuleSet --o OrderRecord : applies_to
    OrderRecord <|-- RushOrder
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

BILLING_DIAGRAM = """```mermaid
sequenceDiagram
    %% Stereotypes: Clerk=actor | Ledger=entity, Archive=entity, Account=entity
    participant Clerk as "Clerk"
    box "Books"
        participant Ledger as "Ledger"
        participant Archive as "Ledger Archive"
        participant Account as "Account"
    end
    Clerk->>Ledger: Post
    Ledger->>Account: Update
    Ledger->>Archive: Copy
```
"""

BILLING_CLASSES = """```mermaid
classDiagram
    class Ledger {
        +ledger_id: String
        +opened_on: Date
    }
    class Account {
        +account_no: String
        ~balance: Money
    }
    Ledger --> Account : posts_to
```
"""


def make_orgmodel(tmp):
    org = Path(tmp) / "OrgDocument" / "orgModel"
    proc = org / "01"
    child = proc / "01"
    grandchild = child / "01"
    billing = org / "02"
    grandchild.mkdir(parents=True)
    billing.mkdir()
    for path, text in [(proc / "main.md", "# 01 - Order Process\n"), (billing / "main.md", "# 02 - Billing Process\n"),
                       (child / "main.md", "# 01 - Order Handling Boundary\n"),
                       (child / "folder-creation.log", "[2026-12-10T00:00:00Z] CREATED  01/\n  Decomposed: Pricing\n"),
                       (proc / "collaboration.md", ROOT_DIAGRAM), (proc / "domain-model.md", ROOT_CLASSES),
                       (child / "collaboration.md", CHILD_DIAGRAM), (child / "domain-model.md", CHILD_CLASSES),
                       (grandchild / "collaboration.md", GRANDCHILD_DIAGRAM),
                       (billing / "collaboration.md", BILLING_DIAGRAM), (billing / "domain-model.md", BILLING_CLASSES)]:
        path.write_text(text, encoding="utf-8")
    with contextlib.redirect_stdout(io.StringIO()):
        build_metadata.refresh(proc)
        build_metadata.refresh(billing)
        # Archive shares the Ledger class (domain_class is kept on refresh)
        meta_path = billing / "hierarchy-metadata.json"
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        meta["nodes"]["Archive"]["domain_class"] = "Ledger"
        meta_path.write_text(json.dumps(meta, indent=2), encoding="utf-8")
        build_metadata.write_index(org)
    return org


class FixtureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.org = make_orgmodel(cls.tmp.name)
        cls.doc, cls.warnings = build(cls.org, now="2026-12-10T00:00:00Z")
        cls.E = {e["id"]: e for e in cls.doc["entities"]}
        cls.M = {m["id"]: m for m in cls.doc["models"]}
        cls.R = {r["id"]: r for r in cls.doc["relationships"]}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_valid_against_format(self):
        self.assertEqual(validate(self.doc), [])

    def test_everything_in_the_metadata_appears(self):
        metas = [json.loads(p.read_text()) for p in sorted(self.org.glob("*/hierarchy-metadata.json"))]
        decomposed = sum(n["status"] == "decomposed" for m in metas for n in m["nodes"].values())
        self.assertEqual(len(self.doc["models"]), 1 + len(metas) + decomposed)
        boxes = sum(len(v) for m in metas for v in m["box_boundaries"].values())
        self.assertEqual(len(self.doc["boundaries"]), boxes)
        ents = sum(n["type"] == "entity" for m in metas for n in m["nodes"].values())
        self.assertEqual(len(self.doc["entities"]), ents)

    def test_models_and_levels(self):
        org = self.M["organisation"]
        self.assertEqual((org["name"], org["level"], org["parent"], org["process"], org["diagram"]),
                         ("Organisation", 0, None, None, None))
        self.assertEqual(org["children"], ["order-process", "billing-process"])
        proc = self.M["order-process"]
        self.assertEqual((proc["level"], proc["parent"]), (1, "organisation"))
        sub = self.M["order-process/Orders"]
        self.assertEqual((sub["level"], sub["parent"], sub["boundary"]),
                         (2, "order-process", "order-process#Online Store"))
        self.assertEqual(sub["children"], ["order-process/Pricing"])
        self.assertEqual(self.M["order-process/Pricing"]["level"], 3)
        self.assertEqual(self.M["order-process/Pricing"]["boundary"], "order-process/Orders#Order Intake")
        self.assertIsNone(self.M["order-process/Pricing"]["domain_model"])
        self.assertEqual([lv["level"] for lv in self.doc["levels"]], [0, 1, 2, 3])
        self.assertEqual(self.doc["levels"][0]["models"], ["organisation"])
        self.assertEqual(self.M["order-process"]["entities"],
                         ["order-process/Catalog", "order-process/Invoice", "order-process/AuditLog"])

    def test_model_names_come_from_the_index(self):
        # main.md heading, through hierarchy-index.json; Pricing has no main.md, so the index has its label
        self.assertEqual(self.M["order-process"]["name"], "Order Process")
        self.assertEqual(self.M["order-process/Orders"]["name"], "Order Handling Boundary")
        self.assertEqual(self.M["order-process/Pricing"]["name"], "Pricing Engine")
        self.assertFalse([w for w in self.warnings if "is not named in" in w])

    def test_model_missing_from_the_index_falls_back_with_a_warning(self):
        with tempfile.TemporaryDirectory() as tmp:
            org = make_orgmodel(tmp)
            index_path = org / "hierarchy-index.json"
            index = json.loads(index_path.read_text(encoding="utf-8"))
            index["processes"][0]["models"] = []
            index_path.write_text(json.dumps(index), encoding="utf-8")
            doc, warnings = build(org, now="2026-12-10T00:00:00Z")
            names = {m["id"]: m["name"] for m in doc["models"]}
            self.assertEqual(names["order-process/Orders"], "Order Handling")
            self.assertTrue(any("order-process/Orders: model 01/01 is not named in" in w for w in warnings))

    def test_properties_equal_class_attributes(self):
        # criterion 3: spot check across both processes
        cat = self.E["order-process/Catalog"]
        self.assertEqual([(p["name"], p["type"], p["visibility"]) for p in cat["properties"]],
                         [("catalog_id", "String", "public"), ("notes", "String", "private")])
        self.assertEqual(cat["operations"], ["list(): Item[]"])
        inv = self.E["order-process/Invoice"]
        self.assertEqual([(p["name"], p["type"]) for p in inv["properties"]],
                         [("invoice_id", "String"), ("amount", "Decimal")])
        rec = self.E["order-process/OrderRecord"]
        self.assertEqual([(p["name"], p["visibility"]) for p in rec["properties"]],
                         [("order_id", "public"), ("total", "protected")])
        self.assertEqual(rec["operations"], ["place()", "cancel(): Boolean"])
        acc = self.E["billing-process/Account"]
        self.assertEqual([(p["name"], p["visibility"]) for p in acc["properties"]],
                         [("account_no", "public"), ("balance", "package")])

    def test_class_resolution_uses_ancestors(self):
        rules = self.E["order-process/RuleSet"]
        self.assertEqual(rules["model"], "order-process/Pricing")
        self.assertEqual(rules["class"], "RuleSet")
        self.assertTrue(rules["class_source"].endswith("01/01/domain-model.md"))
        self.assertEqual(self.E["billing-process/Archive"]["class"], "Ledger")

    def test_relationships_equal_class_diagram(self):
        lists = self.R["order-process:Catalog->Invoice:1"]
        self.assertEqual((lists["kind"], lists["label"], lists["source_cardinality"], lists["target_cardinality"]),
                         ("association", "lists", "1", "*"))
        self.assertTrue(lists["cross_boundary"])
        self.assertFalse(lists["cross_model"])
        bills = self.R["order-process:Invoice->OrderRecord:1"]
        self.assertEqual(bills["kind"], "dependency")
        self.assertTrue(bills["cross_model"] and bills["cross_boundary"])
        # reversed aggregation is normalised so the whole is the source
        agg = self.R["order-process/Orders:OrderRecord->RuleSet:1"]
        self.assertEqual((agg["kind"], agg["source_entity"], agg["target_entity"]),
                         ("aggregation", "order-process/OrderRecord", "order-process/RuleSet"))
        # single-ended kept, no-entity dropped
        browses = self.R["order-process:Customer->Catalog:1"]
        self.assertIsNone(browses["source_entity"])
        self.assertFalse(browses["cross_boundary"])
        self.assertFalse(any("Supplier" in r for r in self.R))
        # RushOrder has no entity, but OrderRecord does: kept as a single-ended inheritance
        rush = self.R["order-process/Orders:RushOrder->OrderRecord:1"]
        self.assertEqual((rush["kind"], rush["source_entity"]), ("inheritance", None))
        self.assertEqual(self.M["order-process"]["linked_models"], ["order-process/Orders"])
        self.assertEqual(self.M["order-process/Orders"]["linked_models"],
                         ["order-process", "order-process/Pricing"])

    def test_shared_class_repeats_relationship(self):
        ids = sorted(r for r in self.R if r.startswith("billing-process:Ledger->Account"))
        self.assertEqual(ids, ["billing-process:Ledger->Account:1@1", "billing-process:Ledger->Account:1@2"])
        self.assertTrue(any("repeated 2 times" in w for w in self.warnings))

    def test_unmatched_and_unreadable_are_reported(self):
        # criterion 4: listed, not silent
        self.assertIsNone(self.E["order-process/AuditLog"]["class"])
        self.assertIn("order-process/AuditLog: no domain-model class named 'AuditLog' in its process",
                      self.warnings)
        self.assertTrue(any("this line is not mermaid" in w for w in self.warnings))
        err = io.StringIO()
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
            code = main(["--orgmodel", str(self.org)])
        self.assertEqual(code, 0)
        self.assertIn("WARNING order-process/AuditLog", err.getvalue())

    def test_write_is_idempotent_and_check_detects_changes(self):
        out = Path(self.tmp.name) / "map.json"
        args = ["--orgmodel", str(self.org), "--out", str(out)]
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main(args + ["--check"]), 1)  # missing
            self.assertEqual(main(args), 0)
            first = out.read_text()
            self.assertEqual(main(args), 0)
            self.assertEqual(out.read_text(), first)  # not rewritten
            self.assertEqual(main(args + ["--check"]), 0)
            doc = json.loads(first)
            doc["entities"][0]["name"] = "Changed"
            out.write_text(json.dumps(doc))
            self.assertEqual(main(args + ["--check"]), 1)  # stale


OWNED_ROOT = """
## Entities

| Class | What it is | Owner |
|-------|------------|-------|
| Catalog | Products on sale | Orders |
| Invoice | A bill | Invoice |
"""

GRANDCHILD_CLASSES = """```mermaid
classDiagram
    class RuleSet {
        +rule_id: String
    }
```

## Entities

| Class | What it is | Owner |
|-------|------------|-------|
| RuleSet | Pricing rules | Calc |
"""


def make_owned_orgmodel(tmp):
    """The fixture with class owners (Owner columns) and a planned control (Calc)."""
    org = make_orgmodel(tmp)
    proc = org / "01"
    with open(proc / "domain-model.md", "a", encoding="utf-8") as f:
        f.write(OWNED_ROOT)
    (proc / "01" / "01" / "domain-model.md").write_text(GRANDCHILD_CLASSES, encoding="utf-8")
    gc = proc / "01" / "01" / "collaboration.md"
    gc.write_text(gc.read_text(encoding="utf-8").replace(
        "    OrderApi->>Calc", "    %% Disposition: Calc → planned — Pricing rules change next quarter\n    OrderApi->>Calc"),
        encoding="utf-8")
    with contextlib.redirect_stdout(io.StringIO()):
        build_metadata.refresh(proc)
    return org


class OwnershipTest(unittest.TestCase):
    """Format 2.1: planned controls as placeholders, entities placed under their owner (PRJ-11 T10)."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.doc, cls.warnings = build(make_owned_orgmodel(cls.tmp.name), now="x")
        cls.E = {e["id"]: e for e in cls.doc["entities"]}
        cls.M = {m["id"]: m for m in cls.doc["models"]}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_valid(self):
        self.assertEqual(self.doc["format_version"], "2.2")
        self.assertEqual(validate(self.doc), [])

    def test_planned_control_is_a_placeholder(self):
        [ph] = self.doc["placeholders"]
        self.assertEqual(ph["participant"], "Calc")
        self.assertEqual(ph["name"], "Calculator")
        self.assertEqual(ph["rationale"], "Pricing rules change next quarter")
        self.assertEqual(self.M[ph["model"]]["placeholders"], [ph["id"]])
        self.assertTrue(ph["boundary"].endswith("#Price Rules"))
        # a control with no disposition, or a decomposed one, is not a placeholder
        self.assertFalse(any(p["participant"] in ("Orders", "Pricing") for p in self.doc["placeholders"]))

    def test_entity_owned_by_a_decomposed_control_is_under_its_submodel(self):
        cat = self.E["order-process/Catalog"]
        self.assertEqual(cat["owner"], "Orders")
        self.assertEqual(cat["placed_under"], "order-process/Orders")

    def test_entity_owned_by_a_planned_control_is_under_its_placeholder(self):
        rules = next(e for e in self.doc["entities"] if e["participant"] == "RuleSet")
        self.assertEqual(rules["owner"], "Calc")
        self.assertEqual(rules["placed_under"], self.doc["placeholders"][0]["id"])

    def test_properties_come_from_the_definition_not_a_name_only_reference(self):
        with tempfile.TemporaryDirectory() as tmp:
            org = make_owned_orgmodel(tmp)
            (org / "01" / "01" / "01" / "domain-model.md").write_text("```mermaid\nclassDiagram\n    class RuleSet\n```\n",
                                                                     encoding="utf-8")
            with open(org / "01" / "domain-model.md", "a", encoding="utf-8") as f:
                f.write("\n```mermaid\nclassDiagram\n    class RuleSet {\n        +rule_id: String\n    }\n```\n")
            doc, _ = build(org, now="x")
        rules = next(e for e in doc["entities"] if e["participant"] == "RuleSet")
        self.assertEqual([p["name"] for p in rules["properties"]], ["rule_id"])
        self.assertTrue(rules["class_source"].endswith("01/domain-model.md"))

    def test_class_homes_name_the_defining_model(self):
        self.assertIn({"class": "RuleSet", "process": "order-process", "model": "order-process/Pricing"}, self.doc["class_homes"])
        bad = copy.deepcopy(self.doc)
        bad["class_homes"].reverse()
        self.assertTrue(any("class_homes" in p for p in validate(bad)))
        bad["class_homes"] = [{"class": "X", "process": "order-process", "model": "nowhere"}]
        self.assertTrue(any("not a model of that process" in p for p in validate(bad)))

    def test_master_data_is_owned_by_the_organization(self):
        # Invoice moves to the organization's domain model, with its relationship to Catalog
        with tempfile.TemporaryDirectory() as tmp:
            org = make_owned_orgmodel(tmp)
            (org / "domain-model.md").write_text(
                "```mermaid\nclassDiagram\n    class Invoice {\n        +total: Decimal\n    }\n    class Catalog\n"
                "    Invoice --> Catalog : prices from\n```\n\n## Entities\n\n| Class | Owner |\n|---|---|\n| Invoice | Organization |\n",
                encoding="utf-8")
            dm = org / "01" / "domain-model.md"
            dm.write_text(dm.read_text(encoding="utf-8").replace("| Invoice | A bill | Invoice |\n", ""), encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()):
                build_metadata.refresh(org / "01")
            doc, _ = build(org, now="x")
        inv = next(e for e in doc["entities"] if e["id"] == "order-process/Invoice")
        self.assertEqual((inv["owner"], inv["placed_under"]), ("Organization", None))
        self.assertIn({"class": "Invoice", "process": "order-process", "model": "organisation"}, doc["class_homes"])
        self.assertEqual(next(m for m in doc["models"] if m["id"] == "organisation")["domain_model"],
                         "OrgDocument/orgModel/domain-model.md")
        bills = [r for r in doc["relationships"] if r["label"] == "prices from"]
        self.assertEqual([(r["model"], r["source_entity"], r["target_entity"]) for r in bills],
                         [("organisation", "order-process/Invoice", "order-process/Catalog")])
        self.assertEqual(validate(doc), [])

    def test_entity_owning_itself_or_unowned_stays_in_its_model(self):
        inv = self.E["order-process/Invoice"]
        self.assertEqual((inv["owner"], inv["placed_under"]), ("Invoice", None))
        self.assertEqual((self.E["order-process/AuditLog"]["owner"], self.E["order-process/AuditLog"]["placed_under"]),
                         (None, None))

    def test_checker_catches_bad_placement(self):
        doc = copy.deepcopy(self.doc)
        next(e for e in doc["entities"] if e["id"] == "order-process/Invoice")["placed_under"] = "billing-process"
        doc["placeholders"][0]["boundary"] = "nope#x"
        problems = validate(doc)
        self.assertTrue(any("placed_under needs an owner" in p or "submodel or placeholder" in p for p in problems), problems)
        self.assertTrue(any("boundary must be a box of its model" in p for p in problems), problems)
        doc = copy.deepcopy(self.doc)
        doc.pop("placeholders")
        self.assertIn("missing top-level 'placeholders'", validate(doc))

    def test_format_2_0_is_still_read(self):
        doc = copy.deepcopy(self.doc)
        doc["format_version"] = "2.0"
        doc.pop("placeholders")
        for m in doc["models"]:
            m.pop("placeholders")
        for e in doc["entities"]:
            e.pop("owner"), e.pop("placed_under")
        self.assertEqual(validate(doc), [])


class ClassDiagramParserTest(unittest.TestCase):
    def test_arrows_normalise(self):
        text = "```mermaid\nclassDiagram\n" + "\n".join([
            "A <|-- B", "A ..|> B", "A *-- B", "A --* B", "A o-- B", "A <-- B", "A <.. B", "A -- B", "A .. B",
            'A "1" <--> "0..*" B : both ways']) + "\n```\n"
        _, rels, problems = parse_class_diagrams(text)
        self.assertEqual(problems, [])
        got = [(r["kind"], r["source_class"]) for r in rels]
        self.assertEqual(got, [("inheritance", "B"), ("realization", "A"), ("composition", "A"), ("composition", "B"),
                               ("aggregation", "A"), ("association", "B"), ("dependency", "B"), ("link", "A"),
                               ("link", "A"), ("association", "A")])
        self.assertEqual((rels[-1]["source_cardinality"], rels[-1]["label"]), ("1", "both ways"))

    def test_other_diagrams_ignored(self):
        classes, rels, problems = parse_class_diagrams("```mermaid\nflowchart LR\n    A --> B\n```\n")
        self.assertEqual((classes, rels, problems), ({}, [], []))


class FormatCheckerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.doc, _ = build(make_orgmodel(tmp.name), now="x")

    def broken(self, change):
        doc = copy.deepcopy(self.doc)
        change(doc)
        return validate(doc)

    def test_detects_problems(self):
        rel = lambda d, rid: next(r for r in d["relationships"] if r["id"] == rid)  # noqa: E731
        cases = {
            "unknown boundary": lambda d: d["entities"][0].update(boundary="nope#x"),
            "cross_boundary does not match": lambda d: rel(d, "order-process:Catalog->Invoice:1").update(cross_boundary=False),
            "linked_models must be": lambda d: next(m for m in d["models"] if m["id"] == "order-process").update(linked_models=[]),
            "not sorted by id": lambda d: d["entities"].reverse(),
            "levels must group": lambda d: d["levels"].pop(),
            "missing 'kind'": lambda d: d["relationships"][0].pop("kind"),
            "format_version": lambda d: d.update(format_version="1.0"),
            "exactly one model (Organisation)": lambda d: next(m for m in d["models"] if m["id"] == "billing-process").update(parent=None),
            "a process model has level 1": lambda d: next(m for m in d["models"] if m["id"] == "billing-process").update(level=2),
            "needs at least one entity end": lambda d: d["relationships"][0].update(source_entity=None, target_entity=None),
            "does not list it as a child": lambda d: next(m for m in d["models"] if m["id"] == "order-process").update(children=[]),
        }
        for needle, change in cases.items():
            with self.subTest(needle):
                self.assertTrue(any(needle in p for p in self.broken(change)), self.broken(change))

    def test_spec_example_and_sample_data_valid(self):
        spec = HERE.parent / "references/map-data-format.md"
        sample = REPO_ROOT / "OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/sample-map-data.json"
        if not sample.is_file():
            self.skipTest("PRJ-08 sample data not present")
        import re
        example = re.search(r"```json\n(.*?)```", spec.read_text(encoding="utf-8"), re.S).group(1)
        self.assertEqual(validate(json.loads(example)), [])
        self.assertEqual(validate(json.loads(sample.read_text(encoding="utf-8"))), [])


class RealOrgModelTest(unittest.TestCase):
    def test_repository_orgmodel_builds_valid(self):
        org = REPO_ROOT / "OrgDocument/orgModel"
        if not (org / "hierarchy-index.json").is_file():
            self.skipTest("no orgModel index")
        doc, warnings = build(org)
        self.assertEqual(validate(doc), [])
        index = json.loads((org / "hierarchy-index.json").read_text())
        metas = [json.loads((org / p["metadata"]).read_text()) for p in index["processes"]]
        nodes = [n for m in metas for n in m["nodes"].values()]
        self.assertEqual(len(doc["models"]), 1 + len(metas) + sum(n["status"] == "decomposed" for n in nodes))
        self.assertEqual(len(doc["boundaries"]), sum(len(v) for m in metas for v in m.get("box_boundaries", {}).values()))
        self.assertEqual(len(doc["entities"]), sum(n["type"] == "entity" for n in nodes))
        self.assertEqual(sum(e["class"] is None for e in doc["entities"]),
                         sum("no domain-model" in w for w in warnings))
        self.assertFalse([w for w in warnings if "could not read" in w])


if __name__ == "__main__":
    unittest.main()
