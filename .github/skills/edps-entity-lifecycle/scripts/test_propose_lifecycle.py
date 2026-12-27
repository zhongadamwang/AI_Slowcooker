"""Tests for propose_lifecycle.py: drafts from the messages, and adding them to the class's home without changing
anything else. Uses the small orgModel of test_check_lifecycles."""
import contextlib
import difflib
import io
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_lifecycles as cl  # noqa: E402
import lifecycle_format as lf  # noqa: E402
import propose_lifecycle as pl  # noqa: E402
from test_check_lifecycles import DESK_MESSAGES, TICKET, make  # noqa: E402

DESK = ("Desk->>Ticket: Write the ticket", "Desk->>Ticket: Update the priority", "Desk->>Ticket: Read the ticket",
        "Desk->>Ticket: Mark resolved", "Desk->>Ticket: Update the owner", "Desk->>Ticket: Write the ticket again",
        "Desk->>Reply: Write the reply", "Desk->>Customer: Update the address")


class StateNameTest(unittest.TestCase):
    def test_names(self):
        self.assertEqual([pl.state_name(t) for t in ("Update status", "Mark implemented", "Record it", "Log each item",
                                                      "Store the issue", "Save progress", "Add it")],
                         ["Updated", "Implemented", "Recorded", "Logged", "Stored", "Saved", "Added"])


class Case(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def org(self, **kw):
        return make(tempfile.mkdtemp(dir=self.tmp.name), **kw)

    def run_main(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            code = pl.main(list(args))
        return code, out.getvalue()


class DraftTest(Case):
    def draft(self, org, cls="Ticket"):
        return pl.draft(cls, cl.messages_to_entities(org), set(cl.load_verbs(org)[0]["deliverable"]))

    def test_draft_follows_the_messages(self):
        text, states = self.draft(self.org(lifecycles="", desk=DESK, child=()))
        self.assertEqual(states, ["Created", "Updated", "Resolved"])
        self.assertIn("[*] --> Created : Write the ticket", text)
        self.assertIn("Created --> Updated : Update the priority / Update the owner", text)
        self.assertIn("Updated --> Resolved : Mark resolved", text)
        self.assertIn("Resolved --> [*]", text)
        self.assertIn("**Changes without a state change**: Write the ticket again", text)
        self.assertIn(pl.PROPOSED, text)
        self.assertNotIn("Read the ticket", text)

    def test_without_a_creating_message(self):
        text, _ = self.draft(self.org(lifecycles="", desk=("Desk->>Ticket: Update the priority",), child=()))
        self.assertIn("[*] --> Created : (created elsewhere)", text)

    def test_messages_from_other_levels_are_included(self):
        org = self.org(lifecycles="", desk=("Desk->>Ticket: Write the ticket",), child=("Clerk->>Ticket: Store a copy",))
        self.assertIn("Created --> Stored : Store a copy", self.draft(org)[0])

    def test_draft_passes_the_checks_once_applied(self):
        org = self.org(lifecycles="", desk=DESK, child=())
        code, _ = self.run_main("--orgmodel", str(org), "--class", "Ticket", "--apply")
        self.assertEqual(code, 0)
        found = [f for f in cl.check(org)["findings"] if f["class"] == "Ticket"]
        self.assertEqual(found, [])


class ApplyTest(Case):
    def test_only_lines_are_added_into_an_existing_section(self):
        org = self.org(desk=DESK_MESSAGES + ("Desk->>Reply: Update the reply",))
        home = org / "01" / "domain-model.md"
        before = home.read_text()
        self.run_main("--orgmodel", str(org), "--class", "Reply", "--apply")
        after = home.read_text()
        ops = {op for op, *_ in difflib.SequenceMatcher(None, before.splitlines(), after.splitlines()).get_opcodes()}
        self.assertEqual(ops, {"equal", "insert"})
        section = lf.read(after)
        self.assertEqual([l["class"] for l in section["lifecycles"]], ["Ticket", "Reply"])
        self.assertLess(after.index("### Reply"), after.index("## Business Rules"))

    def test_lifecycles_go_before_the_without_table_with_one_blank_line(self):
        text = ("## Lifecycles\n\n### Ticket\n\n```mermaid\nstateDiagram-v2\n    [*] --> Open\n```\n\n"
                "### Without a lifecycle\n\n| Class | Reason |\n|---|---|\n| Reply | Never changed |\n\n## Business Rules\n")
        block = "### Note\n\n```mermaid\nstateDiagram-v2\n    [*] --> Kept\n```\n"
        after = pl.insert(pl.insert(text, block), block.replace("Note", "Memo"))
        self.assertLess(after.index("### Note"), after.index("### Memo"))
        self.assertLess(after.index("### Memo"), after.index("### Without a lifecycle"))
        self.assertNotIn("\n\n\n", after)
        at_end = pl.insert(text.split("\n\n## Business Rules")[0] + "\n", block)
        self.assertTrue(at_end.endswith("| Reply | Never changed |\n"))
        self.assertNotIn("\n\n\n", at_end)

    def test_section_created_after_entities(self):
        org = self.org()
        home = org / "domain-model.md"  # the organization's: no Lifecycles section, nothing after Entities
        self.run_main("--orgmodel", str(org), "--class", "Customer", "--apply")
        after = home.read_text()
        self.assertEqual([l["class"] for l in lf.read(after)["lifecycles"]], ["Customer"])
        self.assertLess(after.index("## Entities"), after.index("## Lifecycles"))
        self.assertTrue(after.startswith((Path(org / "domain-model.md").read_text()[:40])))

    def test_section_goes_before_the_next_section(self):
        org = self.org(lifecycles="")
        home = org / "01" / "domain-model.md"
        text = home.read_text().replace("## Lifecycles\n\n\n", "")
        home.write_text(text)
        self.run_main("--orgmodel", str(org), "--class", "Ticket", "--apply")
        after = home.read_text()
        self.assertLess(after.index("## Entities"), after.index("## Lifecycles"))
        self.assertLess(after.index("## Lifecycles"), after.index("## Business Rules"))
        ops = {op for op, *_ in difflib.SequenceMatcher(None, text.splitlines(), after.splitlines()).get_opcodes()}
        self.assertEqual(ops, {"equal", "insert"})

    def test_new_section_goes_after_the_exposed_table(self):
        org = self.org(lifecycles="")
        home = org / "01" / "domain-model.md"
        text = home.read_text().replace("## Lifecycles\n\n\n", "## Exposed from Sub-Domains\n\n| Class | Home | Exposed because |\n|---|---|---|\n| Note | [01](01/domain-model.md) | Relates to Ticket |\n\n")
        home.write_text(text)
        self.run_main("--orgmodel", str(org), "--class", "Ticket", "--apply")
        after = home.read_text()
        self.assertLess(after.index("## Exposed from Sub-Domains"), after.index("## Lifecycles"))
        self.assertLess(after.index("## Lifecycles"), after.index("## Business Rules"))

    def test_applying_twice_changes_nothing(self):
        org = self.org(lifecycles="", desk=DESK, child=())
        home = org / "01" / "domain-model.md"
        self.run_main("--orgmodel", str(org), "--class", "Ticket", "--apply")
        once = home.read_text()
        code, out = self.run_main("--orgmodel", str(org), "--class", "Ticket", "--apply")
        self.assertEqual((code, home.read_text()), (0, once))
        self.assertIn("left unchanged", out)

    def test_existing_lifecycle_is_left_alone(self):
        org = self.org()
        home = org / "01" / "domain-model.md"
        before = home.read_text()
        self.run_main("--orgmodel", str(org), "--class", "Ticket", "--apply")
        self.assertEqual(home.read_text(), before)
        self.assertIn(TICKET.splitlines()[0], before)


class CommandTest(Case):
    def test_preview_writes_nothing(self):
        org = self.org(lifecycles="")
        home = org / "01" / "domain-model.md"
        before = home.read_text()
        code, out = self.run_main("--orgmodel", str(org), "--class", "Ticket")
        self.assertEqual((code, home.read_text()), (0, before))
        self.assertIn("### Ticket", out)

    def test_undecided_picks_the_entities_without_a_decision(self):
        code, out = self.run_main("--orgmodel", str(self.org()), "--undecided")
        self.assertIn("### Customer", out)
        self.assertNotIn("### Ticket", out)

    def test_undecided_with_every_entity_decided(self):
        org = self.org(desk=DESK_MESSAGES, child=())
        home = org / "domain-model.md"
        home.write_text(home.read_text() + "\n## Lifecycles\n\n### Without a lifecycle\n\n| Class | Reason |\n|---|---|\n"
                        "| Customer | Reference data |\n")
        code, out = self.run_main("--orgmodel", str(org), "--undecided", "--apply")
        self.assertEqual((code, home.read_text().count("### Without")), (0, 1))
        self.assertIn("nothing to draft", out)

    def test_unknown_class(self):
        self.assertEqual(self.run_main("--orgmodel", str(self.org()), "--class", "Nobody")[0], 1)


if __name__ == "__main__":
    unittest.main()
