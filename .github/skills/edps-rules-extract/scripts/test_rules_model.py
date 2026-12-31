"""Tests for rules_model.py: the shape checks, the Markdown it writes and the next free rule ID. Builds its own files."""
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
import rules_model as rm  # noqa: E402

RULE = {
    "rule_id": "BR-001", "title": "No refund after shipping",
    "statement": "An order is not refunded once it has shipped; the customer returns it instead.",
    "kind": "business-rule", "strength": "must",
    "applies_to": [{"type": "participant", "ref": "Refunds"}, {"type": "entity", "ref": "Order"}],
    "sources": [{"type": "requirement", "project": "PRJ-90", "requirement": "R-004",
                 "document": "OrgDocument/projects/90 - Shop/artifacts/Analysis/requirements.md",
                 "quote": "Shipped orders are returned, not refunded."}],
    "status": "active",
}
MODEL = {"model_path": "01/02", "generated_at": "2026-01-01T00:00:00Z",
         "changelog": [{"version": "1.0", "date": "2026-01-01", "change": "First rules"}], "rules": [RULE]}
PROPOSAL = {"project_id": "PRJ-90", "generated_at": "2026-01-01T00:00:00Z",
            "proposals": [{"action": "add", "model_path": "01/02", "rule": RULE, "reason": "Stated in R-004"}],
            "not_rules": [{"text": "Launch before March", "reason": "A project deadline; stays in the goals",
                           "source": {"type": "requirement", "project": "PRJ-90", "requirement": "R-009",
                                      "document": "requirements.md"}}]}


def broken(change, base=MODEL):
    model = copy.deepcopy(base)
    change(model)
    return rm.check(model)


def rule0(change):
    return broken(lambda m: change(m["rules"][0]))


class CheckTest(unittest.TestCase):
    def test_valid_model_and_proposal(self):
        self.assertEqual(rm.check(MODEL), [])
        self.assertEqual(rm.check(PROPOSAL), [])

    def test_no_rules_is_valid(self):
        self.assertEqual(broken(lambda m: m.update(rules=[])), [])

    def test_missing_fields(self):
        self.assertEqual(broken(lambda m: m.pop("model_path")), ["RL-1 model: missing model_path"])
        self.assertEqual(rule0(lambda r: r.pop("strength")), ["RL-1 BR-001: missing strength"])

    def test_id_format_and_duplicates(self):
        self.assertIn("RL-1 BR-1: rule_id must look like BR-001", rule0(lambda r: r.update(rule_id="BR-1")))
        twice = broken(lambda m: m["rules"].append(copy.deepcopy(m["rules"][0])))
        self.assertEqual(twice, ["RL-2 BR-001: rule_id used more than once in this file"])

    def test_kind_strength_status(self):
        self.assertEqual(rule0(lambda r: r.update(kind="policy")),
                         ["RL-1 BR-001: kind must be one of business-rule, entity-constraint, external-constraint"])
        self.assertEqual(len(rule0(lambda r: r.update(strength="may", status="draft"))), 2)
        self.assertEqual(rule0(lambda r: r.update(status="retired", replaced_by="the new one")),
                         ["RL-1 BR-001: replaced_by must be a rule ID"])

    def test_targets(self):
        self.assertEqual(rule0(lambda r: r["applies_to"].append({"type": "screen", "ref": "S"})),
                         ["RL-1 BR-001.applies_to[2]: type must be one of process, participant, entity, transition, "
                          "use-case, operation"])
        self.assertEqual(rule0(lambda r: r["applies_to"].append({"type": "entity"})),
                         ["RL-1 BR-001.applies_to[2]: a target of type entity needs a ref"])
        self.assertEqual(rule0(lambda r: r.update(applies_to=[{"type": "process"}])), [])
        self.assertEqual(rule0(lambda r: r.update(applies_to=[])), [], "applies to nothing is a check_rules warning")

    def test_sources(self):
        self.assertEqual(rule0(lambda r: r.update(sources=[])),
                         ["RL-4 BR-001: sources must name at least one source (type unknown, with a note, counts)"])
        self.assertEqual(rule0(lambda r: r["sources"][0].pop("requirement")),
                         ["RL-4 BR-001.sources[0]: a requirement source needs requirement"])
        self.assertEqual(rule0(lambda r: r.update(sources=[{"type": "unknown", "note": "Searched R-001 to R-020"}])), [])
        self.assertEqual(rule0(lambda r: r["sources"][0].update(quote="x" * 301)),
                         ["RL-4 BR-001.sources[0]: quote must be 1 to 300 characters"])

    def test_statement_without_trace_references(self):
        for statement in ("Refunds follow R-004.", "As PRJ-91 decided, no refunds.", "See [the policy](policy.md).",
                          "See https://example.com"):
            problems = rule0(lambda r: r.update(statement=statement))
            self.assertEqual(len(problems), 1, statement)
            self.assertTrue(problems[0].startswith("RL-5 BR-001"))
        self.assertEqual(rule0(lambda r: r.update(statement="A CR-2 form is filed first.")), [])

    def test_proposal_shape(self):
        bad = copy.deepcopy(PROPOSAL)
        bad["proposals"][0]["action"] = "delete"
        bad["proposals"][0].pop("model_path")
        bad["not_rules"].append({"text": "x"})
        self.assertEqual(rm.check(bad), ["RL-1 proposals[0]: action must be one of add, revise, retire",
                                         "RL-1 proposals[0]: model_path must name the rule's home model",
                                         "RL-1 not_rules[1]: needs the text and the reason it is not a rule"])

    def test_not_an_object(self):
        self.assertEqual(rm.check([]), ["RL-1 model: not a JSON object"])


class RenderTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)
        (self.folder / "main.md").write_text("# 02 - Refunds\n\nText.\n")
        (self.folder / "collaboration.md").write_text(
            "```mermaid\nsequenceDiagram\n    participant Refunds@{ \"type\": \"control\", \"label\": \"Refund Handling\" }\n```\n")

    def test_rules_md(self):
        md = rm.render(MODEL, self.folder)
        self.assertTrue(md.startswith("# 02 - Refunds — Rules\n"))
        self.assertIn("## BR-001 No refund after shipping *(business rule, must)*\n"
                      "An order is not refunded once it has shipped; the customer returns it instead.\n", md)
        self.assertIn("**Applies to**: Refund Handling (participant) · Order (entity)", md)
        self.assertIn('**Source**: PRJ-90 R-004, `OrgDocument/projects/90 - Shop/artifacts/Analysis/requirements.md`: '
                      '"Shipped orders are returned, not refunded."', md)
        self.assertIn("## Changelog", md)

    def test_retired_and_several_sources(self):
        model = copy.deepcopy(MODEL)
        model["rules"][0]["sources"].append({"type": "unknown", "note": "Nothing found for the second half"})
        model["rules"].append(dict(RULE, rule_id="BR-002", title="Old rule", status="retired", replaced_by="BR-001"))
        md = rm.render(model)
        self.assertIn("**Sources**:\n- PRJ-90 R-004", md)
        self.assertIn("- Unknown: Nothing found for the second half", md)
        self.assertIn("| BR-002 | Old rule | BR-001 |", md)
        self.assertTrue(md.startswith("# 01/02 — Rules"), "without main.md the model path names it")

    def test_targets_text(self):
        rule = dict(RULE, applies_to=[{"type": "process"}, {"type": "entity", "ref": "A"}, {"type": "entity", "ref": "B"}])
        self.assertEqual(rm.applies_to(rule, {}), "the whole process · A, B (entities)")
        self.assertEqual(rm.applies_to(dict(RULE, applies_to=[]), {}), "nothing yet")

    def test_pointer(self):
        rules = [dict(RULE, rule_id=f"BR-00{n}") for n in (3, 4, 5)]
        self.assertEqual(rm.pointer({"rules": rules}), "This model's rules are in [rules.md](rules.md): BR-003 to BR-005.")
        rules[2]["rule_id"] = "BR-009"
        self.assertEqual(rm.pointer({"rules": rules}), "This model's rules are in [rules.md](rules.md): BR-003, BR-004, BR-009.")
        self.assertEqual(rm.pointer({"rules": [dict(RULE, status="retired")]}),
                         "This model has no rules of its own; see [rules.md](rules.md) for any it has retired.")

    def test_proposal_md(self):
        md = rm.render(PROPOSAL)
        self.assertIn("## Model 01/02\n\n### BR-001 No refund after shipping", md)
        self.assertIn("**Add**: Stated in R-004", md)
        self.assertIn("| Launch before March | A project deadline; stays in the goals | PRJ-90 R-009, `requirements.md` |", md)


class CommandTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.path = self.root / "01" / "02" / "rules.json"
        self.path.parent.mkdir(parents=True)

    def run_main(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = rm.main(list(args))
        return code, out.getvalue() + err.getvalue()

    def test_check(self):
        self.path.write_text(json.dumps(MODEL))
        self.assertEqual(self.run_main("--check", str(self.path)), (0, f"{self.path}: valid\n"))
        self.path.write_text("{")
        code, out = self.run_main("--check", str(self.path))
        self.assertEqual(code, 1)
        self.assertIn("RL-1", out)

    def test_render_writes_beside_and_refuses_invalid(self):
        self.path.write_text(json.dumps(MODEL))
        self.assertEqual(self.run_main("--render", str(self.path))[0], 0)
        self.assertTrue(self.path.with_name("rules.md").is_file())
        proposal = self.root / "rules-proposal.json"
        proposal.write_text(json.dumps(PROPOSAL))
        self.assertEqual(self.run_main("--render", str(proposal))[0], 0)
        self.assertTrue((self.root / "rules-proposal.md").is_file())
        second = self.root / "rules-proposal-review.json"
        second.write_text(json.dumps(PROPOSAL))
        before = (self.root / "rules-proposal.md").stat().st_mtime_ns
        self.assertEqual(self.run_main("--render", str(second))[0], 0)
        self.assertTrue((self.root / "rules-proposal-review.md").is_file(), "a second proposal gets its own Markdown")
        self.assertEqual((self.root / "rules-proposal.md").stat().st_mtime_ns, before)
        self.path.write_text(json.dumps(dict(MODEL, rules="x")))
        self.path.with_name("rules.md").unlink()
        self.assertEqual(self.run_main("--render", str(self.path))[0], 1)
        self.assertFalse(self.path.with_name("rules.md").exists())

    def test_next_id_counts_retired_and_proposed(self):
        self.assertEqual(self.run_main("--next-id", str(self.root)), (0, "BR-001\n"))
        model = copy.deepcopy(MODEL)
        model["rules"].append(dict(RULE, rule_id="BR-007", status="retired"))
        self.path.write_text(json.dumps(model))
        self.assertEqual(self.run_main("--next-id", str(self.root)), (0, "BR-008\n"))
        proposal = self.root / "p.json"
        proposal.write_text(json.dumps({"project_id": "P", "proposals": [{"rule": dict(RULE, rule_id="BR-012")}]}))
        self.assertEqual(self.run_main("--next-id", str(self.root), "--proposal", str(proposal)), (0, "BR-013\n"))


if __name__ == "__main__":
    unittest.main()
