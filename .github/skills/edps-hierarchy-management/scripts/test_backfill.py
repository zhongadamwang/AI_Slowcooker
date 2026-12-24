"""Tests for the backfill preview and apply (backfill.py)."""
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from backfill import apply, insert_comment, main, match_class, preview, summary
from build_metadata import refresh
from test_build_metadata import make_process

REPO_ROOT = Path(__file__).resolve().parents[4]

ROOT_DOMAIN = """# Domain Model

## Entities

| Class | What it is |
|---|---|
| ProductCatalog | Products for sale |
"""

CHILD_DOMAIN = """# Domain Model

```mermaid
classDiagram
    class OrderRecord:::entity
```
"""


def snapshot(folder):
    return {p: p.read_bytes() for p in sorted(Path(folder).rglob("*")) if p.is_file()}


class BackfillTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.proc = make_process(self.tmp.name)
        (self.proc / "domain-model.md").write_text(ROOT_DOMAIN, encoding="utf-8")
        (self.proc / "01" / "domain-model.md").write_text(CHILD_DOMAIN, encoding="utf-8")
        refresh(self.proc, now="2026-12-15T00:00:00Z")
        self.plan_path = Path(self.tmp.name) / "plan.json"

    def tearDown(self):
        self.tmp.cleanup()

    def save(self, plan):
        self.plan_path.write_text(json.dumps(plan), encoding="utf-8")

    def test_preview_proposes_for_every_control_and_entity(self):
        plan = preview(self.proc)
        proposals = {d["control"]: d["proposed"] for d in plan["dispositions"]}
        self.assertEqual(proposals, {"Orders": "decomposed", "Pricing": "decomposed", "Payments": "planned", "Calc": "planned"})
        classes = {c["entity"]: (c["proposed"], c["match"]) for c in plan["domain_classes"]}
        self.assertEqual(classes, {"Catalog": ("ProductCatalog", "label"), "OrderRecord": ("OrderRecord", "name"),
                                   "RuleSet": (None, "none")})
        self.assertEqual(plan["status"], "UNCONFIRMED")
        self.assertFalse(any(d.get("confirmed") for d in plan["dispositions"]))
        s = summary(plan)
        self.assertEqual((s["controls"], s["decomposed"], s["planned"], s["matched"], s["unmatched"]), (4, 2, 2, 2, 1))

    def test_preview_writes_nothing(self):
        before = snapshot(self.proc)
        with redirect_stdout(io.StringIO()) as out:
            self.assertEqual(main([str(self.proc), "--plan", str(self.plan_path)]), 0)
        self.assertEqual(snapshot(self.proc), before)
        self.assertIn("UNCONFIRMED PROPOSALS", out.getvalue())
        self.assertTrue(self.plan_path.exists())  # the plan file is the only thing written

    def test_unconfirmed_plan_writes_nothing(self):
        self.save(preview(self.proc))
        before = snapshot(self.proc)
        self.assertEqual(apply(self.plan_path), ([], []))
        self.assertEqual(snapshot(self.proc), before)

    def test_apply_writes_confirmed_entries(self):
        plan = preview(self.proc)
        for d in plan["dispositions"]:
            if d["control"] == "Payments":
                d.update(disposition="leaf-by-decision", rationale="The bank charges the card", confirmed=True)
        for c in plan["domain_classes"]:
            if c["entity"] == "Catalog":
                c["confirmed"] = True
        self.save(plan)
        written, errors = apply(self.plan_path, now="2026-12-16T00:00:00Z")
        self.assertEqual(errors, [])
        text = (self.proc / "01" / "collaboration.md").read_text(encoding="utf-8")
        self.assertIn('participant Payments as "Payment Service"\n'
                      "        %% Disposition: Payments → leaf-by-decision — The bank charges the card\n", text)
        doc = json.loads((self.proc / "hierarchy-metadata.json").read_text(encoding="utf-8"))
        node = doc["nodes"]["Payments"]
        self.assertEqual((node["disposition"], node["status"]), ("leaf-by-decision", "leaf"))
        self.assertEqual(doc["nodes"]["Catalog"]["domain_class"], "ProductCatalog")
        self.assertNotIn("disposition", doc["nodes"]["Calc"])  # not confirmed: untouched
        self.assertIn("refresh: UPDATED", "\n".join(written))
        self.assertEqual(refresh(self.proc, check=True)[0], "unchanged")

    def test_invalid_confirmed_entry_writes_nothing(self):
        plan = preview(self.proc)
        for d in plan["dispositions"]:
            if d["control"] == "Payments":
                d.update(rationale="Bank", confirmed=True)
            if d["control"] == "Calc":
                d.update(disposition="someday", rationale="x", confirmed=True)
        self.save(plan)
        before = snapshot(self.proc)
        written, errors = apply(self.plan_path)
        self.assertEqual(written, [])
        self.assertTrue(any("Calc: disposition must be one of" in e for e in errors))
        self.assertEqual(snapshot(self.proc), before)
        with redirect_stdout(io.StringIO()) as out:
            self.assertEqual(main(["--apply", str(self.plan_path)]), 1)
        self.assertIn("Nothing written.", out.getvalue())

    def test_missing_rationale_is_rejected(self):
        plan = preview(self.proc)
        plan["dispositions"][-1].update(confirmed=True)
        self.save(plan)
        self.assertTrue(any("one-line rationale" in e for e in apply(self.plan_path)[1]))

    def test_reapplying_replaces_the_comment(self):
        text = '    participant Payments as "P"\n'
        once = insert_comment(text, "Payments", "planned", "Later")
        twice = insert_comment(once, "Payments", "out-of-scope", "Bank")
        self.assertEqual(twice, '    participant Payments as "P"\n    %% Disposition: Payments → out-of-scope — Bank\n')
        spaced = '    participant Payments as "P"\n\n    %% Disposition: Payments → planned — Later\n\n    A->>B: x\n'
        self.assertEqual(insert_comment(spaced, "Payments", "planned", "Soon"), spaced.replace("Later", "Soon"))

    def test_match_class(self):
        self.assertEqual(match_class("Order", "Order", ["Order"]), ("Order", "name"))
        self.assertEqual(match_class("Ord", "Customer Order", ["CustomerOrder"]), ("CustomerOrder", "label"))
        self.assertEqual(match_class("order", "x", ["Order"]), ("Order", "name"))
        self.assertEqual(match_class("X", "Y", ["Order"]), (None, "none"))


class RealOrgModelTest(unittest.TestCase):
    def test_orgmodel_baseline(self):
        """PRJ-11 T03 criterion: on 01 and 03, 11 decomposed, 46 planned, 73 entity participants matched."""
        org = REPO_ROOT / "OrgDocument" / "orgModel"
        if not (org / "01" / "collaboration.md").exists():
            self.skipTest("orgModel not present")
        before = snapshot(org / "01")
        totals = [summary(preview(org / p)) for p in ("01", "03")]
        if sum(t["already_recorded"] for t in totals):
            self.skipTest("orgModel dispositions have been recorded since the baseline")
        self.assertEqual((sum(t["decomposed"] for t in totals), sum(t["planned"] for t in totals)), (11, 46))
        self.assertEqual((sum(t["entities"] for t in totals), sum(t["matched"] for t in totals)), (73, 73))
        self.assertEqual(snapshot(org / "01"), before)


if __name__ == "__main__":
    unittest.main()
