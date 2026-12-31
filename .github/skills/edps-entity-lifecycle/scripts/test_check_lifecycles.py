"""Tests for check_lifecycles.py: lifecycles against the collaboration diagrams (LC-5, LC-6), the entities that need a
lifecycle (LC-8), and the command. Builds its own small orgModel; only RealOrgModelTest reads this repository's, and it
skips when there is none."""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_lifecycles as cl  # noqa: E402

REAL = HERE.parents[3] / "OrgDocument" / "orgModel"  # this repository's orgModel, when it has one

ORG_DOMAIN = """# Organization — Domain Model

## Domain Class Diagram

```mermaid
classDiagram
    class Customer:::entity {
        +name: string
        +state: string
    }
```

## Entities

| Class | What it is | Where it lives | Owner |
|---|---|---|---|
| Customer | A customer | `customers/` | Organization |
"""

DESK_DOMAIN = """# 01 - Help Desk — Domain Model

## Domain Class Diagram

```mermaid
classDiagram
    class Customer:::entity
    class Ticket:::entity {{
        +status: string
    }}
    class Reply:::entity {{
        +text: string
    }}
```

## Entities

| Class | What it is | Defined | Owner |
|---|---|---|---|
| Ticket | A support ticket | here | Desk |
| Reply | A reply | here | Desk |

## Lifecycles

{lifecycles}
## Business Rules

1. Rule.
"""

TICKET = """### Ticket

```mermaid
stateDiagram-v2
    [*] --> Open : Write the ticket
    Open --> Closed : Close the ticket
    Closed --> [*]
```

**Changes without a state change**: Add a note
"""


def collaboration(*lines, participants=("Desk", "control"), entities=("Ticket", "Reply", "Customer")):
    decl = [f'    participant {participants[0]}@{{ "type": "{participants[1]}", "label": "{participants[0]}" }}']
    decl += [f'    participant {e}@{{ "type": "entity", "label": "{e}" }}' for e in entities]
    return "# Collaboration\n\n```mermaid\nsequenceDiagram\n" + "\n".join(decl) + "\n" + "".join(f"    {l}\n" for l in lines) + "```\n"


DESK_MESSAGES = ("Desk->>Ticket: Write the ticket", "Desk->>Ticket: Read the ticket", "Desk->>Ticket: Close the ticket",
                 "Desk->>Reply: Write the reply", "Desk->>Customer: Update the address")


def make(root, lifecycles=TICKET, desk=DESK_MESSAGES, child=("Clerk->>Ticket: Add a note",), settings=None, metadata=None):
    org = Path(root) / "orgModel"
    (org / "01" / "01").mkdir(parents=True)
    (org / "domain-model.md").write_text(ORG_DOMAIN, encoding="utf-8")
    (org / "01" / "domain-model.md").write_text(DESK_DOMAIN.format(lifecycles=lifecycles), encoding="utf-8")
    (org / "01" / "collaboration.md").write_text(collaboration(*desk), encoding="utf-8")
    (org / "01" / "01" / "collaboration.md").write_text(collaboration(*child, participants=("Clerk", "control"), entities=("Ticket",)), encoding="utf-8")
    if settings is not None:
        (org / "navigator-settings.json").write_text(json.dumps(settings), encoding="utf-8")
    if metadata is not None:
        (org / "01" / "hierarchy-metadata.json").write_text(json.dumps(metadata), encoding="utf-8")
    return org


class OrgModelCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def check(self, **kw):
        return cl.check(make(tempfile.mkdtemp(dir=self.tmp.name), **kw))

    def codes(self, **kw):
        return [(f["code"], f["class"]) for f in self.check(**kw)["findings"]]


class MessageCheckTest(OrgModelCase):
    def test_matched_messages_read_messages_and_other_levels_give_no_warning(self):
        # Write/Close match transitions, Read is an input, Add a note (a child level) is a change without a state change
        self.assertEqual(self.codes(), [("LC-8", "Customer")])

    def test_lc5_changing_message_with_no_transition(self):
        found = self.check(desk=DESK_MESSAGES + ("Desk->>Ticket: Update the priority",))["findings"]
        lc5 = [f for f in found if f["code"] == "LC-5"]
        self.assertEqual(len(lc5), 1)
        self.assertIn("Update the priority", lc5[0]["message"])
        self.assertTrue(lc5[0]["file"].endswith("01/collaboration.md"))
        self.assertEqual(lc5[0]["level"], "warning")

    def test_lc5_at_another_level_uses_the_home_lifecycle(self):
        found = self.codes(child=("Clerk->>Ticket: Mark it urgent",))
        self.assertIn(("LC-5", "Ticket"), found)

    def test_matching_ignores_case_and_spaces(self):
        self.assertNotIn("LC-5", [c for c, _ in self.codes(desk=DESK_MESSAGES + ("Desk->>Ticket: close   THE ticket",))])

    def test_lc6_transition_names_a_message_nobody_sends(self):
        life = TICKET.replace("Close the ticket", "Close the ticket / Resolve it")
        found = [f for f in self.check(lifecycles=life)["findings"] if f["code"] == "LC-6"]
        self.assertEqual([("Resolve it" in f["message"], f["class"]) for f in found], [(True, "Ticket")])

    def test_lc6_unchanged_entry_nobody_sends(self):
        life = TICKET.replace("Add a note", "Add a note / Tag it")
        self.assertIn(("LC-6", "Ticket"), self.codes(lifecycles=life))

    def test_reasons_in_parentheses_are_not_checked(self):
        life = TICKET.replace("Closed --> [*]", "Closed --> Open : (reopened by the customer)\n    Closed --> [*]")
        self.assertEqual(self.codes(lifecycles=life), [("LC-8", "Customer")])

    def test_settings_add_a_deliverable_verb(self):
        desk = DESK_MESSAGES + ("Desk->>Ticket: Escalate it",)
        self.assertNotIn("LC-5", [c for c, _ in self.codes(desk=desk)])
        settings = {"format": "navigator-settings", "format_version": "1.0", "deliverable_verbs": ["escalate"]}
        self.assertIn(("LC-5", "Ticket"), self.codes(desk=desk, settings=settings))

    def test_metadata_domain_class_maps_a_participant_to_its_class(self):
        desk = DESK_MESSAGES + ("Desk->>TicketStore: Update the priority",)
        meta = {"nodes": {"TicketStore": {"id": "TicketStore", "type": "entity", "domain_class": "Ticket",
                                          "source_diagram": "collaboration.md"}}}
        org = make(self.tmp.name, desk=desk, metadata=meta)
        text = (org / "01" / "collaboration.md").read_text()
        (org / "01" / "collaboration.md").write_text(text.replace(
            '    participant Reply@', '    participant TicketStore@{ "type": "entity", "label": "Ticket store" }\n    participant Reply@'))
        self.assertIn(("LC-5", "Ticket"), [(f["code"], f["class"]) for f in cl.check(org)["findings"]])

    def test_structural_findings_are_included(self):
        life = TICKET.replace("[*] --> Open : Write the ticket\n", "")
        self.assertIn(("LC-3", "Ticket"), self.codes(lifecycles=life))


class NeedsTest(OrgModelCase):
    def test_rule_and_reasons(self):
        needs = {e["class"]: e for e in self.check()["needs"]}
        self.assertEqual(set(needs), {"Ticket", "Customer"})  # Reply is only written
        # "Close" is not a deliverable verb, so only "Add a note" counts as a change
        self.assertEqual(needs["Ticket"]["reasons"], ["has a status or state property", "changed by 'Add a note'"])
        self.assertEqual(needs["Ticket"]["decision"], "lifecycle")
        self.assertTrue(needs["Customer"]["home"].endswith("orgModel/domain-model.md"))
        self.assertIsNone(needs["Customer"]["decision"])

    def test_lc8_points_to_the_home(self):
        lc8 = [f for f in self.check()["findings"] if f["code"] == "LC-8"]
        self.assertEqual(len(lc8), 1)
        self.assertTrue(lc8[0]["file"].endswith("orgModel/domain-model.md"))

    def test_lc8_for_an_entity_without_a_lifecycle(self):
        self.assertIn(("LC-8", "Ticket"), self.codes(lifecycles=""))

    def test_a_without_row_records_the_decision(self):
        org = make(self.tmp.name)
        text = (org / "domain-model.md").read_text()
        (org / "domain-model.md").write_text(text + "\n## Lifecycles\n\n### Without a lifecycle\n\n| Class | Reason |\n|---|---|\n| Customer | Kept by the CRM |\n")
        result = cl.check(org)
        self.assertEqual(result["findings"], [])
        customer = next(e for e in result["needs"] if e["class"] == "Customer")
        self.assertEqual((customer["decision"], customer["reason_without"]), ("without", "Kept by the CRM"))

    def test_creating_verbs_do_not_make_an_entity_need_one(self):
        needs = {e["class"] for e in self.check(desk=("Desk->>Reply: Write the reply", "Desk->>Reply: Draft a reply"))["needs"]}
        self.assertNotIn("Reply", needs)


class RuleCitationTest(OrgModelCase):
    """LC-9: a transition's rule must exist, be active, and live in the lifecycle's model or one above it."""

    def cited(self, rules_at, status="active"):
        org = make(tempfile.mkdtemp(dir=self.tmp.name), lifecycles=TICKET + "\n**Transition rules**: Open --> Closed: BR-001\n")
        rule = {"rule_id": "BR-001", "title": "t", "statement": "Only a resolved ticket is closed.", "kind": "business-rule",
                "strength": "must", "applies_to": [{"type": "process"}], "sources": [{"type": "unknown", "note": "n"}],
                "status": status}
        if rules_at is not None:
            (org / rules_at / "rules.json").write_text(json.dumps(
                {"model_path": rules_at, "changelog": [{"version": "1.0", "date": "d", "change": "c"}], "rules": [rule]}))
        return [f["message"] for f in cl.check(org)["findings"] if f["code"] == "LC-9"]

    def test_rule_of_the_model_is_fine(self):
        self.assertEqual(self.cited("01"), [])

    def test_missing_retired_or_below(self):
        self.assertEqual(self.cited(None), ["Ticket: Open --> Closed cites BR-001 is not a rule of the orgModel"])
        self.assertEqual(self.cited("01", "retired"), ["Ticket: Open --> Closed cites BR-001 is retired"])
        self.assertEqual(self.cited("01/01"), ["Ticket: Open --> Closed cites BR-001 lives in 01/01, which is neither "
                                               "this model (01) nor one of its ancestors"])


class CommandTest(OrgModelCase):
    def run_main(self, *args, **kw):
        org = make(self.tmp.name, **kw)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = cl.main(["--orgmodel", str(org), *args])
        return code, out.getvalue(), org

    def test_warnings_do_not_fail(self):
        code, out, _ = self.run_main()
        self.assertEqual(code, 0)
        self.assertIn("1 lifecycles: 0 error(s), 1 warning(s)", out)

    def test_errors_fail(self):
        code, out, _ = self.run_main(lifecycles=TICKET.replace("Open --> Closed", "Lost --> Closed"))
        self.assertEqual(code, 1)
        self.assertIn("ERROR LC-4", out)

    def test_needs_listing(self):
        code, out, _ = self.run_main("--needs")
        self.assertIn("Customer", out)
        self.assertIn("2 entities need a lifecycle; 1 without a decision", out)

    def test_report_file(self):
        with tempfile.TemporaryDirectory() as d:
            report = Path(d) / "out" / "lifecycle-check.json"
            self.run_main("--report", str(report))
            rep = json.loads(report.read_text())
        self.assertEqual((rep["format"], rep["errors"], rep["warnings"], rep["counts"]["LC-8"], rep["undecided"]),
                         ("lifecycle-check", 0, 1, 1, 1))
        self.assertEqual(rep["lifecycles"], ["Ticket"])

    def test_missing_orgmodel(self):
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(cl.main(["--orgmodel", str(Path(self.tmp.name) / "none")]), 1)


@unittest.skipUnless(REAL.is_dir(), "no orgModel in this repository")
class RealOrgModelTest(unittest.TestCase):
    def test_no_errors(self):
        self.assertEqual([f for f in cl.check(REAL)["findings"] if f["level"] == "error"], [])


if __name__ == "__main__":
    unittest.main()
