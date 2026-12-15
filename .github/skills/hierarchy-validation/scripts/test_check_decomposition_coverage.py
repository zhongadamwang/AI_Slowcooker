"""Tests for the HC and HE rules (check_decomposition_coverage.py)."""
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from check_decomposition_coverage import check, main, summary

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "hierarchy-management" / "scripts"))
from test_build_metadata import CHILD_DIAGRAM, GRANDCHILD_DIAGRAM, make_process  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[4]

# Fixture tree (from hierarchy-management's tests):
#   01        Orders (control, decomposed → 01), Catalog (entity)
#   01/01     Pricing (control, decomposed → 01/01), Payments (control), OrderRecord (entity)
#   01/01/01  Calc (control), RuleSet (entity)
ROOT_DOMAIN = """# Domain Model

```mermaid
classDiagram
    class Customer:::actor
    class Catalog:::entity
    class Order:::entity
```

## Entities

| Class | What it is | Owner |
|---|---|---|
| Catalog | Products for sale | Catalog |
| Order | A customer order | Orders |
"""

CHILD_DOMAIN = """# Domain Model

## Entities

| Class | Owner |
|---|---|
| OrderRecord | OrderRecord |
| Order | OrderRecord |
| Price | Pricing |
"""

GRANDCHILD_DOMAIN = """# Domain Model

## Entities

| Class | Owner |
|---|---|
| RuleSet | RuleSet |
| Price | Calc |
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
                   CHILD_DIAGRAM.replace("    Web->>OrderApi: Submit", comments + "    Web->>OrderApi: Submit"))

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
        self.write(self.child, "domain-model.md", CHILD_DOMAIN.replace("| OrderRecord | OrderRecord |\n", ""))
        findings = check(self.proc)
        self.assertEqual(rules(findings), [("HE-1", "ERROR")])
        self.assertIn("OrderRecord", findings[0]["location"])

    def test_domain_class_maps_an_entity_to_its_class(self):
        self.write(self.child, "domain-model.md", CHILD_DOMAIN.replace("| OrderRecord | OrderRecord |\n", ""))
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
        self.assertEqual(rules(check(self.proc), "ERROR"), [])  # Catalog is still in the class diagram

    # HE-2
    def test_table_without_owner_column_warns_per_class(self):
        self.write(self.proc, "domain-model.md", ROOT_DOMAIN.replace(" Owner |", "").replace("|---|---|---|", "|---|---|")
                   .replace(" Catalog |\n", "\n").replace(" Orders |\n", "\n"))
        findings = check(self.proc)
        self.assertEqual(rules(findings), [("HE-2", "WARNING"), ("HE-2", "WARNING")])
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
        self.write(proc, "domain-model.md", "## Entities\n\n| Class | Owner |\n|---|---|\n| Order | |\n")
        findings = check(proc)
        self.assertEqual(rules(findings), [("HE-2", "INFO")])
        self.assertEqual(summary(findings)["HE-2"]["status"], "PASS")

    # HE-3
    def test_class_not_carried_down_is_an_error(self):
        self.write(self.grandchild, "domain-model.md", GRANDCHILD_DOMAIN.replace("| Price | Calc |\n", ""))
        findings = check(self.proc)
        self.assertEqual([(f["rule"], f["severity"], f["location"]) for f in findings],
                         [("HE-3", "ERROR", "01/domain-model.md: Price")])
        self.assertIn("Carry-Down Exclusions", findings[0]["message"])

    def test_recorded_exclusion_satisfies_carry_down(self):
        self.write(self.grandchild, "domain-model.md", GRANDCHILD_DOMAIN.replace("| Price | Calc |\n", "") +
                   "\n## Carry-Down Exclusions\n\n| Class | Reason |\n|---|---|\n| Price | Stored by the order record |\n")
        self.assertEqual(check(self.proc), [])

    def test_class_owned_by_a_planned_control_is_pending(self):
        self.set_child("    %% Disposition: Payments → planned — Card payments next release\n")
        self.write(self.child, "domain-model.md", CHILD_DOMAIN + "| Charge | Payments |\n")
        findings = check(self.proc)
        self.assertEqual(rules(findings), [("HE-3", "INFO")])
        self.assertIn("pending allocation", findings[0]["message"])
        self.assertEqual(summary(findings)["HE-3"]["status"], "PASS")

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
    def test_orgmodel_baseline(self):
        """PRJ-11 baseline on this branch: 46 controls without a disposition, every entity resolves,
        and no ownership is recorded yet. Skipped once the remediation (T13) records dispositions."""
        org = REPO_ROOT / "OrgDocument" / "orgModel"
        if not (org / "01" / "collaboration.md").exists():
            self.skipTest("orgModel not present")
        findings = [f for p in ("01", "02", "03") for f in check(org / p)]
        hc1 = sum(f["rule"] == "HC-1" for f in findings)
        if hc1 != 46:
            self.skipTest("orgModel dispositions have been recorded since the baseline")
        self.assertEqual(sum(f["rule"] == "HE-1" for f in findings), 0)
        self.assertEqual(sum(f["rule"] == "HE-3" and f["severity"] == "ERROR" for f in findings), 0)


if __name__ == "__main__":
    unittest.main()
