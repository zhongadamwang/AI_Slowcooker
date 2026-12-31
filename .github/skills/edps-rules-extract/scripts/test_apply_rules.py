"""Tests for apply_rules.py: adding, revising and retiring rules in a small orgModel it builds, with the pointer."""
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
import apply_rules as ar  # noqa: E402
from test_rules_model import PROPOSAL, RULE  # noqa: E402

DOMAIN = """# 02 - Refunds — Domain Model

## Entities

| Class | What it is |
|---|---|
| Order | An order |

## Business Rules

1. An order is not refunded once it has shipped.
2. Refunds are paid to the original card.

## Relationships to Other Models

- Order comes from 01.
"""


def proposal(*items):
    return {"project_id": "PRJ-90", "proposals": [dict(action=a, model_path="01/02", reason="r", rule=r) for a, r in items]}


class ApplyTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.org = Path(self.tmp.name)
        self.folder = self.org / "01" / "02"
        self.folder.mkdir(parents=True)
        (self.folder / "domain-model.md").write_text(DOMAIN)

    def apply(self, prop, accepted=None):
        models, problems = ar.apply(prop, self.org, accepted, "2026-02-01", "Rules from PRJ-90")
        self.assertEqual(problems, [])
        ar.write(models)
        return json.loads((self.folder / "rules.json").read_text())

    def test_add_creates_files_and_pointer(self):
        model = self.apply(PROPOSAL)
        self.assertEqual([r["rule_id"] for r in model["rules"]], ["BR-001"])
        self.assertEqual(model["changelog"], [{"version": "1.0", "date": "2026-02-01", "change": "Rules from PRJ-90: add BR-001"}])
        self.assertIn("## BR-001 No refund after shipping", (self.folder / "rules.md").read_text())
        dm = (self.folder / "domain-model.md").read_text()
        self.assertIn("## Business Rules\n\nThis model's rules are in [rules.md](rules.md): BR-001.\n\n## Relationships", dm)
        self.assertNotIn("original card", dm)
        self.assertIn("| Order | An order |", dm, "the rest of the domain model is unchanged")

    def test_revise_and_retire_keep_ids_and_add_changelog(self):
        second = dict(RULE, rule_id="BR-002", title="Refund to the card")
        self.apply(proposal(("add", RULE), ("add", second)))
        revised = dict(RULE, statement="A shipped order is returned, not refunded.")
        model = self.apply(proposal(("revise", revised), ("retire", dict(second, replaced_by="BR-001"))))
        self.assertEqual(model["rules"][0]["statement"], "A shipped order is returned, not refunded.")
        self.assertEqual((model["rules"][1]["status"], model["rules"][1]["replaced_by"]), ("retired", "BR-001"))
        self.assertEqual(model["changelog"][-1], {"version": "1.1", "date": "2026-02-01",
                                                  "change": "Rules from PRJ-90: revise BR-001, retire BR-002"})
        self.assertIn("[rules.md](rules.md): BR-001.", (self.folder / "domain-model.md").read_text())
        self.assertIn("| BR-002 | Refund to the card | BR-001 |", (self.folder / "rules.md").read_text())

    def test_accept_only_listed(self):
        second = dict(RULE, rule_id="BR-002", title="Other")
        model = self.apply(proposal(("add", RULE), ("add", second)), accepted={"BR-002"})
        self.assertEqual([r["rule_id"] for r in model["rules"]], ["BR-002"])

    def test_problems_write_nothing(self):
        for prop, accepted, expected in [
            (proposal(("revise", RULE)), None, "BR-001: cannot revise, not in 01/02"),
            (dict(proposal(("add", RULE)), proposals=[dict(action="add", model_path="09", reason="r", rule=RULE)]), None,
             "BR-001: model 09 is not a folder of the orgModel"),
            (PROPOSAL, {"BR-005"}, "BR-005: accepted but not proposed"),
            (proposal(("add", dict(RULE, sources=[]))), None, "RL-4 BR-001: sources must name at least one source"),
        ]:
            models, problems = ar.apply(prop, self.org, accepted, "2026-02-01", "c")
            self.assertTrue(any(expected in p for p in problems), (expected, problems))
        self.assertFalse((self.folder / "rules.json").exists())

    def test_add_twice_is_refused(self):
        self.apply(PROPOSAL)
        self.assertEqual(ar.apply(PROPOSAL, self.org, None, "2026-02-01", "c")[1],
                         ["BR-001: already in 01/02; propose revise instead"])

    def test_pointer_placement(self):
        model = {"rules": [RULE]}
        pointer = "## Business Rules\n\nThis model's rules are in [rules.md](rules.md): BR-001.\n"
        ruled = "# M\n\n## Business Rules\n\n1. A rule.\n\n---\n**See also**: x\n"
        self.assertEqual(ar.with_pointer(ruled, model), "# M\n\n" + pointer + "\n---\n**See also**: x\n")
        self.assertEqual(ar.with_pointer("# M\n\n## Entities\n\nx\n", model), "# M\n\n## Entities\n\nx\n\n" + pointer)
        self.assertEqual(ar.with_pointer("# M\n\n## Business Rules\n\n1. A rule.\n", model), "# M\n\n" + pointer)

    def test_command_and_dry_run(self):
        path = self.org / "p.json"
        path.write_text(json.dumps(PROPOSAL))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = ar.main([str(path), "--orgmodel", str(self.org), "--accept-all", "--dry-run", "--date", "2026-02-01"])
        self.assertEqual(code, 0)
        self.assertIn("Dry run: nothing written.", out.getvalue())
        self.assertFalse((self.folder / "rules.json").exists())
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(ar.main([str(path), "--orgmodel", str(self.org), "--accept", "BR-001"]), 0)
        self.assertTrue((self.folder / "rules.json").exists())
        err = io.StringIO()
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(ar.main([str(path), "--orgmodel", str(self.org), "--accept-all"]), 1)
        self.assertIn("Nothing written.", err.getvalue())


class SectionMarkerTest(unittest.TestCase):
    """The heading stays, so tools that place sections before it still find it."""

    def test_heading_kept_for_place_classes_and_lifecycles(self):
        text = ar.with_pointer(DOMAIN, {"rules": [copy.deepcopy(RULE)]})
        self.assertEqual(text.count("## Business Rules"), 1)
        self.assertLess(text.index("## Entities"), text.index("## Business Rules"))


if __name__ == "__main__":
    unittest.main()
