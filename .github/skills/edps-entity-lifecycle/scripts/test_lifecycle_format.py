"""Tests for lifecycle_format.py: reading a Lifecycles section and the structural checks LC-1 to LC-4 and LC-7."""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lifecycle_format as lf  # noqa: E402

ENTITIES = """## Entities

| Class | What it is | Defined | Owner |
|---|---|---|---|
| Ticket | A support ticket | here | Desk |
| Reply | A reply | here | Desk |
| Customer | A customer | [01](../domain-model.md) | Desk |
"""


def model(lifecycles, entities=ENTITIES):
    return f"# 02 - Support — Domain Model\n\n## Domain Class Diagram\n\n```mermaid\nclassDiagram\n    class Ticket:::entity {{\n        +status: string\n    }}\n```\n\n{entities}\n## Lifecycles\n\n{lifecycles}\n## Business Rules\n\n1. Rule.\n"


def block(*lines):
    return "```mermaid\nstateDiagram-v2\n" + "".join(f"    {l}\n" for l in lines) + "```\n"


TICKET = "### Ticket\n\n" + block("[*] --> Open : Write the ticket", "Open --> Closed : Close the ticket / Resolve it",
                                   "Closed --> Open : (reopened by the customer)", "Closed --> [*]") + \
         "\n**Changes without a state change**: Add a note / Tag the ticket\n\n"


def codes(text):
    return [f["code"] for f in lf.read(text)["findings"]]


class ReadTest(unittest.TestCase):
    def test_a_well_formed_lifecycle_reads_without_findings(self):
        r = lf.read(model(TICKET))
        self.assertTrue(r["present"])
        self.assertEqual(r["findings"], [])
        life = r["lifecycles"][0]
        self.assertEqual(life["class"], "Ticket")
        self.assertEqual(set(life["states"]), {"Open", "Closed"})
        self.assertEqual([(t["from"], t["to"]) for t in life["transitions"]],
                         [("[*]", "Open"), ("Open", "Closed"), ("Closed", "Open"), ("Closed", "[*]")])
        self.assertEqual(life["unchanged"], ["Add a note", "Tag the ticket"])

    def test_no_section(self):
        r = lf.read("# Model\n\n## Entities\n")
        self.assertEqual((r["present"], r["lifecycles"], r["findings"]), (False, [], []))

    def test_section_ends_at_the_next_level_two_heading(self):
        text = model(TICKET) + "\n### Reply\n\nnot in the section\n"
        self.assertEqual([l["class"] for l in lf.read(text)["lifecycles"]], ["Ticket"])

    def test_without_a_lifecycle_table(self):
        text = model("### Without a lifecycle\n\n| Class | Reason |\n|---|---|\n| Reply | Written once, never changed |\n\n")
        r = lf.read(text)
        self.assertEqual(r["without"], [{"class": "Reply", "reason": "Written once, never changed", "line": r["without"][0]["line"]}])
        self.assertEqual(r["findings"], [])

    def test_supported_subset(self):
        text = model("### Ticket\n\n" + block("direction LR", "%% a comment", 'state "Waiting on customer" as Waiting',
                                               "Open : being worked on", "[*] --> Open : Write the ticket",
                                               "Open --> Waiting : Ask the customer", "Waiting --> Open : Record the answer",
                                               "note right of Waiting : the clock stops", "note left of Open",
                                               "  several lines", "end note"))
        r = lf.read(text)
        self.assertEqual(r["findings"], [])
        self.assertEqual(r["lifecycles"][0]["states"]["Waiting"], "Waiting on customer")


class TransitionRulesTest(unittest.TestCase):
    def test_citations_are_read(self):
        text = model(TICKET + "**Transition rules**: Open --> Closed: BR-001 · Closed --> Open: BR-002, BR-003\n\n")
        r = lf.read(text)
        self.assertEqual(r["findings"], [])
        self.assertEqual([(c["from"], c["to"], c["rules"]) for c in r["lifecycles"][0]["rules"]],
                         [("Open", "Closed", ["BR-001"]), ("Closed", "Open", ["BR-002", "BR-003"])])

    def test_lc9_badly_written_or_no_such_transition(self):
        self.assertEqual(codes(model(TICKET + "**Transition rules**: Open --> Closed: rule one\n\n")), ["LC-9"])
        self.assertEqual(codes(model(TICKET + "**Transition rules**: Open --> Open: BR-001\n\n")), ["LC-9"])


class LabelTest(unittest.TestCase):
    def test_kinds_of_label(self):
        self.assertEqual(lf.split_label("Update status / Close it"), ("messages", ["Update status", "Close it"]))
        self.assertEqual(lf.split_label("(decided by the owner)"), ("reason", "decided by the owner"))
        self.assertEqual(lf.split_label("  "), ("none", None))

    def test_normalise_ignores_case_and_spaces(self):
        self.assertEqual(lf.normalise("  Update   Status "), "update status")


class CheckTest(unittest.TestCase):
    def test_lc1_unsupported_syntax(self):
        text = model("### Ticket\n\n" + block("[*] --> Open : Write the ticket", "state Open {", "  A --> B", "}"))
        self.assertIn("LC-1", codes(text))

    def test_lc1_not_a_state_diagram(self):
        text = model("### Ticket\n\n```mermaid\nflowchart LR\n    A --> B\n```\n")
        self.assertEqual(codes(text), ["LC-1"])

    def test_lc1_heading_without_or_with_two_blocks(self):
        self.assertEqual(codes(model("### Ticket\n\nNo diagram yet.\n\n")), ["LC-1"])
        self.assertEqual(codes(model("### Ticket\n\n" + block("[*] --> Open : Write it") + block("[*] --> Open : Write it"))), ["LC-1"])

    def test_lc1_unclosed_note(self):
        self.assertIn("LC-1", codes(model("### Ticket\n\n" + block("[*] --> Open : Write it", "note left of Open", "text"))))

    def test_lc2_class_not_defined_here(self):
        text = model("### Customer\n\n" + block("[*] --> Active : Register the customer"))
        self.assertEqual(codes(text), ["LC-2"])

    def test_lc2_class_given_twice(self):
        text = model(TICKET + "### Without a lifecycle\n\n| Class | Reason |\n|---|---|\n| Ticket | none |\n\n")
        self.assertEqual(codes(text), ["LC-2"])

    def test_lc3_needs_exactly_one_initial_transition(self):
        self.assertIn("LC-3", codes(model("### Ticket\n\n" + block("Open --> Closed : Close it"))))
        self.assertIn("LC-3", codes(model("### Ticket\n\n" + block("[*] --> Open : Write it", "[*] --> Closed : Import it"))))

    def test_lc4_unreachable_state(self):
        text = model("### Ticket\n\n" + block("[*] --> Open : Write it", "Closed --> Open : Reopen it"))
        found = lf.read(text)["findings"]
        self.assertEqual([(f["code"], "Closed" in f["message"]) for f in found], [("LC-4", True)])

    def test_lc7_unlabelled_transition_but_not_into_the_final_state(self):
        text = model("### Ticket\n\n" + block("[*] --> Open : Write it", "Open --> Closed", "Closed --> [*]"))
        found = lf.read(text)["findings"]
        self.assertEqual([f["code"] for f in found], ["LC-7"])
        self.assertEqual(found[0]["level"], "warning")

    def test_lc7_unlabelled_initial_transition(self):
        self.assertEqual(codes(model("### Ticket\n\n" + block("[*] --> Open"))), ["LC-7"])

    def test_findings_carry_file_lines(self):
        text = model("### Ticket\n\n" + block("[*] --> Open : Write it", "Open --> Closed"))
        f = lf.read(text)["findings"][0]
        self.assertEqual(text.splitlines()[f["line"] - 1].strip(), "Open --> Closed")


class DefinedClassesTest(unittest.TestCase):
    def test_defined_column(self):
        self.assertEqual(lf.defined_classes(model("")), {"Ticket", "Reply"})

    def test_table_without_a_defined_column_defines_every_row(self):
        entities = "## Entities\n\n| Class | What it is | Where it lives | Owner |\n|---|---|---|---|\n| Org | The organization | `/` | Organization |\n"
        self.assertEqual(lf.defined_classes(model("", entities)), {"Org"})

    def test_without_a_table_the_classes_with_a_body(self):
        text = "```mermaid\nclassDiagram\n    class Ticket:::entity {\n        +id: int\n    }\n    class Customer:::entity\n```\n"
        self.assertEqual(lf.defined_classes(text), {"Ticket"})


class CommandTest(unittest.TestCase):
    def run_main(self, text, *extra):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "domain-model.md"
            p.write_text(text, encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = lf.main([str(p), *extra])
            return code, out.getvalue()

    def test_exit_code_follows_errors_not_warnings(self):
        self.assertEqual(self.run_main(model(TICKET))[0], 0)
        self.assertEqual(self.run_main(model("### Ticket\n\n" + block("[*] --> Open", "Open --> Closed")))[0], 0)
        code, out = self.run_main(model("### Customer\n\n" + block("[*] --> Active : Register")))
        self.assertEqual(code, 1)
        self.assertIn("ERROR LC-2", out)

    def test_json(self):
        code, out = self.run_main(model("### Ticket\n\n" + block("[*] --> Open", "Open --> Closed")), "--json")
        self.assertEqual({f["code"] for f in json.loads(out)}, {"LC-7"})


if __name__ == "__main__":
    unittest.main()
