"""Tests for check_rules.py: RL-1 to RL-10 on a small orgModel it builds, and the rules in the alignment round."""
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
import check_rules as cr  # noqa: E402
from test_rules_model import RULE  # noqa: E402

sys.path.insert(0, str(HERE.parents[1] / "edps-model-validatealignment" / "scripts"))
from alignment_loader import load_round  # noqa: E402
from alignment_validator import validate_round  # noqa: E402

ROOT_DOMAIN = """# 01 - Shop — Domain Model

```mermaid
classDiagram
    class Order:::entity {
        +status: string
    }
```

## Entities

| Class | What it is | Defined | Owner |
|---|---|---|---|
| Order | An order | here | Sales |

## Lifecycles

### Order

```mermaid
stateDiagram-v2
    [*] --> Placed : Place the order
    Placed --> Shipped : Ship the order
    Shipped --> [*]
```

## Business Rules

This model's rules are in [rules.md](rules.md): BR-001.
"""
CHILD_DOMAIN = "# 02 - Refunds — Domain Model\n\n```mermaid\nclassDiagram\n    class Refund:::entity\n```\n\n## Business Rules\n\nThis model's rules are in [rules.md](rules.md): BR-002.\n"
COLLAB = "```mermaid\nsequenceDiagram\n    participant {p}@{{ \"type\": \"control\", \"label\": \"{p}\" }}\n```\n"
CHILD_MAIN = """# 02 - Refunds

## System Boundary

- **Boundary ID**: `BND-REFUNDS`
- **Boundary Type**: `software`
- **Rationale**: Refunds are handled here.
- **Hierarchy Path**: `01/02`
"""


def rule(rid, **kw):
    return dict(copy.deepcopy(RULE), rule_id=rid, **kw)


def rules_file(path, rules):
    return {"model_path": path, "changelog": [{"version": "1.0", "date": "2026-01-01", "change": "c"}], "rules": rules}


class CheckRulesTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.top, self.child = self.root / "01", self.root / "01" / "02"
        self.child.mkdir(parents=True)
        (self.top / "domain-model.md").write_text(ROOT_DOMAIN)
        (self.top / "hierarchy-metadata.json").write_text("{}")  # marks the process root, whose classes are shared
        (self.top / "collaboration.md").write_text(COLLAB.format(p="Sales"))
        (self.child / "main.md").write_text(CHILD_MAIN)
        (self.child / "domain-model.md").write_text(CHILD_DOMAIN)
        (self.child / "collaboration.md").write_text(COLLAB.format(p="Refunds"))
        (self.child / "use-case-model.json").write_text(json.dumps({"use_cases": [{"use_case_id": "UC-001"}]}))
        (self.child / "api-model.json").write_text(json.dumps({"operations": [
            {"operation_id": "OP-001", "errors": [{"code": "SHIPPED", "condition": "The order has shipped", "rule_ref": "BR-001"}]}]}))
        (self.child / "use-case-scripts").mkdir()
        self.script = self.child / "use-case-scripts" / "UC-001.md"
        self.script.write_text("# UC-001\n\n## Preconditions\n- The order has not shipped *(Rule: BR-001, BR-002)*\n")
        self.top_rules = [rule("BR-001", applies_to=[{"type": "participant", "ref": "Sales"}, {"type": "entity", "ref": "Order"},
                                                     {"type": "transition", "ref": "Order: Placed --> Shipped"}])]
        self.child_rules = [rule("BR-002", title="Refund to the card", statement="Refunds are paid to the original card.",
                                 applies_to=[{"type": "participant", "ref": "Refunds"}, {"type": "entity", "ref": "Order"},
                                             {"type": "use-case", "ref": "UC-001"}, {"type": "operation", "ref": "OP-001"}])]
        self.write()

    def write(self):
        (self.top / "rules.json").write_text(json.dumps(rules_file("01", self.top_rules)))
        (self.child / "rules.json").write_text(json.dumps(rules_file("01/02", self.child_rules)))

    def codes(self, folders=None):
        return sorted((f["code"], f["level"]) for f in cr.check(self.root, folders))

    def messages(self, code):
        return [f["message"] for f in cr.check(self.root) if f["code"] == code]

    def test_clean_tree(self):
        self.assertEqual(cr.check(self.root), [])

    def test_shape_and_model_path(self):
        self.child_rules[0]["kind"] = "policy"
        self.write()
        (self.child / "rules.json").write_text(json.dumps(dict(rules_file("01/03", self.child_rules))))
        self.assertEqual(self.codes(), [("RL-1", "error"), ("RL-1", "error")])

    def test_rl2_id_in_two_models(self):
        self.child_rules[0]["rule_id"] = "BR-001"
        self.write()
        self.assertIn("BR-001 is also used in 01", self.messages("RL-2"))

    def test_rl3_targets(self):
        self.child_rules[0]["applies_to"] = [{"type": "participant", "ref": "Sales"}, {"type": "entity", "ref": "Invoice"},
                                             {"type": "transition", "ref": "Order: Shipped --> Placed"},
                                             {"type": "use-case", "ref": "UC-009"}, {"type": "operation", "ref": "OP-009"}]
        self.write()
        self.assertEqual(len(self.messages("RL-3")), 5)

    def test_rl3_qualified_and_unresolved(self):
        self.top_rules[0]["applies_to"] = [{"type": "entity", "ref": "02:Refund"},
                                           {"type": "entity", "ref": "Order [UNRESOLVED — see changelog]"}]
        self.write()
        self.assertEqual(self.codes(), [("RL-3", "clarification")])

    def test_rl6_and_rl7_warnings(self):
        self.top_rules[0]["applies_to"] = []
        self.child_rules[0]["statement"] = "  an ORDER is not refunded once it has shipped; the customer returns it instead. "
        self.write()
        self.assertEqual(self.codes(), [("RL-6", "warning"), ("RL-7", "warning")])

    def test_rl8_citations(self):
        self.script.write_text("- x *(Rule: BR-009)*\n- y *(Rule: BR-003 [UNRESOLVED])*\n")
        self.top_rules.append(rule("BR-003", title="Old", statement="Old rule.", status="retired", replaced_by="BR-001"))
        self.write()
        api = json.loads((self.child / "api-model.json").read_text())
        api["operations"][0]["errors"][0]["rule_ref"] = "BR-003"
        (self.child / "api-model.json").write_text(json.dumps(api))
        self.assertEqual(self.messages("RL-8"), ["BR-009 is not a rule of the orgModel", "an unresolved rule citation: BR-003 [UNRESOLVED]",
                                                 "BR-003 is retired; it was replaced by BR-001"])

    def test_rl8_only_own_model_or_ancestors(self):
        self.assertIsNone(cr.cite("BR-001", "01/02", {"BR-001": ("01", RULE)}))
        self.assertEqual(cr.cite("BR-002", "01", {"BR-002": ("01/02", RULE)}),
                         "BR-002 lives in 01/02, which is neither this model (01) nor one of its ancestors")
        self.assertIsNotNone(cr.cite("BR-002", "01/021", {"BR-002": ("01/02", RULE)}))

    def test_rl9_list_or_stray_pointer(self):
        (self.child / "domain-model.md").write_text(CHILD_DOMAIN.replace("This model's rules are in [rules.md](rules.md): BR-002.", "1. A rule."))
        self.assertEqual(self.codes(), [("RL-9", "warning")])
        (self.child / "domain-model.md").write_text(CHILD_DOMAIN.replace("BR-002.", "BR-002 to BR-004."))
        self.assertEqual(self.messages("RL-9"), ["the pointer names BR-003, BR-004, which rules.json does not have as active rules"])

    def test_rl10_links_outside_trace_places(self):
        link = "[analysis](../../projects/07 - X/artifacts/Analysis/a.md)"
        (self.child / "main.md").write_text(CHILD_MAIN + f"\n**Source Requirements**: {link}\n\n## Requirements Source\n\n{link}\n\n## Scope\n\nSee {link}.\n")
        self.assertEqual([f["path"].rsplit("/", 1)[-1] for f in cr.check(self.root) if f["code"] == "RL-10"], ["main.md:18"])

    def test_folder_limits_the_report(self):
        self.child_rules[0]["applies_to"] = [{"type": "entity", "ref": "Invoice"}]
        self.top_rules[0]["applies_to"] = []
        self.write()
        self.assertEqual(self.codes([self.child]), [("RL-3", "error")])
        self.assertEqual(self.codes([self.top]), [("RL-6", "warning")])

    def test_root_of_a_folder(self):
        self.assertEqual(cr.orgmodel_root(self.child), self.root.resolve())

    def test_command(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(cr.main([str(self.root)]), 0)
        self.assertEqual(out.getvalue(), "Rules: no findings.\n")
        self.child_rules[0]["sources"] = []
        self.write()
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(cr.main([str(self.root), "--folder", "01/02", "--json"]), 1)

    def test_alignment_round_counts_errors_not_warnings(self):
        def status():
            loaded = load_round([self.child], self.root)
            report = validate_round("R", loaded.boundaries, loaded.domain_models, loaded.use_case_models,
                                    loaded.ui_models, loaded.load_errors, loaded.api_models, loaded.collaborations,
                                    loaded.rule_findings)
            return report.status, [f.description for f in report.findings if "rules" in f.affected_models]
        self.assertEqual(status()[1], [], "the boundary's other models are minimal; only rule findings are compared")
        self.child_rules[0]["applies_to"] = []
        self.write()
        self.assertEqual(status()[1], [], "a warning does not enter the round")
        self.script.write_text("- x *(Rule: BR-009)*\n")
        st, rules = status()
        self.assertEqual(st, "INVALID_INPUT")
        self.assertEqual(len(rules), 1)
        self.assertTrue(rules[0].startswith("RL-8 in boundary BND-REFUNDS: BR-009 is not a rule of the orgModel"))
        self.assertTrue(rules[0].endswith("(01/02/use-case-scripts/UC-001.md:1)"), "paths are relative to the round's base folder")
        self.assertIsNotNone(load_round([self.child], self.root).versions["BND-REFUNDS"]["rules_model"])



class WorkedExampleTest(unittest.TestCase):
    """The API worked example's rules and the citations of them have no findings, and rules.md is what --render writes."""
    EXAMPLE = HERE.parents[1] / "edps-api-generatemodel" / "examples" / "api-only-boundary"

    def test_example(self):
        import rules_model as rm
        self.assertEqual(cr.check(self.EXAMPLE), [])
        model = json.loads((self.EXAMPLE / "01" / "rules.json").read_text())
        self.assertEqual(rm.render(model, self.EXAMPLE / "01"), (self.EXAMPLE / "01" / "rules.md").read_text())
        cited = (self.EXAMPLE / "01" / "use-case-scripts" / "UC-001.md").read_text().count("*(Rule: ")
        self.assertEqual(cited, 3)


if __name__ == "__main__":
    unittest.main()
