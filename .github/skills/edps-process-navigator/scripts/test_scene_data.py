"""Tests for build_scene_data.py and scene_format.py.

Each test builds a small orgModel in a temporary folder; nothing depends on this repository's orgModel.
"""
import copy
import json
import shutil
import tempfile
import textwrap
import unittest
from pathlib import Path

import build_scene_data
import scene_format

TOP = """\
# 01 - Order Handling

```mermaid
sequenceDiagram
    participant Clerk@{ "type": "actor", "label": "Clerk" }
    box Office
        participant Desk@{ "type": "boundary", "label": "Front Desk" }
        participant Intake@{ "type": "control", "label": "Intake" }
        %% Decomposition: Intake → 01/collaboration.md
        participant Billing@{ "type": "control", "label": "Billing" }
        participant OrderBook@{ "type": "entity", "label": "Order Book" }
    end
    Clerk->>Desk: Hand in the order
    Desk->>Intake: Take the order
    alt Order is complete
        Intake->>OrderBook: Write the order
        opt Rush order
            Intake->>Billing: Bill now
        end
    else Something is missing
        Intake-->>Desk: Ask for the missing part
    end
    loop Each line
        Billing->>OrderBook: Read the line
    end
    Desk-->>Clerk: Order taken
```
"""

SUB = """\
# 01 - Intake

```mermaid
sequenceDiagram
    participant Intake@{ "type": "actor", "label": "Intake" }
    box Intake
        participant Check@{ "type": "control", "label": "Check" }
    end
    Intake->>Check: Check the order
    Check-->>Intake: Checked
```
"""


class OrgModel:
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.orgmodel = self.tmp / "OrgDocument" / "orgModel"
        self.write("01/collaboration.md", TOP)
        self.write("01/01/collaboration.md", SUB)
        self.index([{"folder": "01", "name": "Order Handling", "models": [{"path": "01/01", "level": 2, "name": "Intake"}]}])

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write(self, rel, text):
        path = self.orgmodel / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def index(self, processes):
        self.write("hierarchy-index.json", json.dumps({"index_version": "1.1", "processes": processes, "skipped": []}))

    def build(self):
        return build_scene_data.build(self.orgmodel)

    def scene(self, doc, sid):
        return next(s for s in doc["scenes"] if s["id"] == sid)


class BuildTest(OrgModel, unittest.TestCase):
    def test_document_is_valid(self):
        doc = self.build()
        self.assertEqual(scene_format.validate(doc), [])
        self.assertEqual(doc["warnings"], [])

    def test_one_scene_per_model_from_the_index(self):
        doc = self.build()
        self.assertEqual([s["id"] for s in doc["scenes"]], ["01", "01/01"])
        self.assertEqual(doc["processes"], [{"id": "01", "name": "Order Handling", "scene": "01"}])
        self.assertEqual([(s["name"], s["level"]) for s in doc["scenes"]], [("Order Handling", 1), ("Intake", 2)])

    def test_new_process_appears_without_changes(self):
        self.write("02/collaboration.md", SUB)
        self.index([{"folder": "01", "name": "Order Handling", "models": []}, {"folder": "02", "name": "Returns", "models": []}])
        doc = self.build()
        self.assertEqual([p["id"] for p in doc["processes"]], ["01", "02"])
        self.assertEqual(self.scene(doc, "02")["steps"][0]["text"], "Check the order")

    def test_participants_keep_order_type_and_box(self):
        parts = self.scene(self.build(), "01")["participants"]
        self.assertEqual([(p["id"], p["type"], p["box"]) for p in parts],
                         [("Clerk", "actor", None), ("Desk", "boundary", "Office"), ("Intake", "control", "Office"),
                          ("Billing", "control", "Office"), ("OrderBook", "entity", "Office")])
        self.assertEqual(parts[1]["label"], "Front Desk")

    def test_steps_keep_written_order_caption_and_kind(self):
        steps = self.scene(self.build(), "01")["steps"]
        self.assertEqual([s["text"] for s in steps],
                         ["Hand in the order", "Take the order", "Write the order", "Bill now",
                          "Ask for the missing part", "Read the line", "Order taken"])
        self.assertEqual([s["n"] for s in steps], list(range(7)))
        self.assertEqual([s["kind"] for s in steps], ["request"] * 4 + ["reply", "request", "reply"])

    def test_steps_are_tagged_with_block_and_branch(self):
        sc = self.scene(self.build(), "01")
        tags = [(s["text"], s["block"], s["branch"]) for s in sc["steps"]]
        self.assertEqual(tags, [("Hand in the order", None, None), ("Take the order", None, None),
                                ("Write the order", "b1", 0), ("Bill now", "b2", 0),
                                ("Ask for the missing part", "b1", 1), ("Read the line", "b3", 0),
                                ("Order taken", None, None)])
        blocks = {b["id"]: b for b in sc["blocks"]}
        self.assertEqual(blocks["b1"]["kind"], "alt")
        self.assertEqual(blocks["b1"]["branches"], [{"label": "Order is complete", "first": 2, "last": 3},
                                                    {"label": "Something is missing", "first": 4, "last": 4}])
        self.assertEqual((blocks["b2"]["kind"], blocks["b2"]["parent"], blocks["b2"]["parent_branch"]), ("opt", "b1", 0))
        self.assertEqual((blocks["b3"]["kind"], blocks["b3"]["parent"]), ("loop", None))
        self.assertEqual(blocks["b3"]["branches"], [{"label": "Each line", "first": 5, "last": 5}])

    def test_decomposed_control_links_to_its_sub_scene_and_back(self):
        doc = self.build()
        intake = next(p for p in self.scene(doc, "01")["participants"] if p["id"] == "Intake")
        self.assertEqual(intake["sub_scene"], "01/01")
        self.assertEqual(self.scene(doc, "01/01")["parent"], {"scene": "01", "participant": "Intake"})
        self.assertIsNone(self.scene(doc, "01")["parent"])

    def test_organization_master_data(self):
        self.write("domain-model.md", textwrap.dedent("""\
            # Organization Domain Model

            ## Entities

            | Class | What it is | Owner |
            |---|---|---|
            | Customer | Who orders | Organization |
            | Draft | A working note | Intake |
            """))
        org = self.build()["organization"]
        self.assertEqual(org, {"domain_model": "OrgDocument/orgModel/domain-model.md", "classes": ["Customer"]})

    def test_scene_carries_its_models_documents(self):
        self.write("01/process.md", "# Flow\n")
        doc = self.build()
        self.assertEqual(self.scene(doc, "01")["documents"],
                         {"flow": {"path": "OrgDocument/orgModel/01/process.md", "text": "# Flow\n"}, "domain_model": None})
        self.assertIn({"kind": "process", "path": "OrgDocument/orgModel/01/process.md"}, doc["sources"])
        self.assertEqual(scene_format.validate(doc), [])

    def test_rebuild_is_stable(self):
        a, b = self.build(), self.build()
        self.assertTrue(build_scene_data.same_content(a, b))


class RolesAndItemsTest(OrgModel, unittest.TestCase):
    def items(self, doc, sid):
        return [(s["text"], [(i["entity"], i["role"], i["written_at"]) for i in s["items"]]) for s in self.scene(doc, sid)["steps"]]

    def test_parent_process_actor_is_a_team_and_other_actors_are_people(self):
        doc = self.build()
        self.assertEqual({p["id"]: p["figure"] for p in self.scene(doc, "01")["participants"]},
                         {"Clerk": "person", "Desk": "boundary", "Intake": "control", "Billing": "control", "OrderBook": "entity"})
        self.assertEqual(self.scene(doc, "01/01")["participants"][0]["figure"], "team")

    def test_read_is_an_input_and_write_a_deliverable(self):
        got = dict(self.items(self.build(), "01"))
        self.assertEqual(got["Write the order"], [("OrderBook", "out", None)])
        self.assertEqual(got["Read the line"], [("OrderBook", "in", None)])
        self.assertEqual(got["Take the order"], [])

    def test_update_and_create_are_deliverables(self):
        self.write("01/collaboration.md", TOP.replace("Write the order", "Update the order").replace("Read the line", "Create the line"))
        got = dict(self.items(self.build(), "01"))
        self.assertEqual(got["Update the order"], [("OrderBook", "out", None)])
        self.assertEqual(got["Create the line"], [("OrderBook", "out", None)])

    def test_reply_carries_exactly_what_was_written_since_its_request(self):
        text = TOP.replace("    Clerk->>Desk: Hand in the order\n",
                           "    Intake->>OrderBook: Write a draft\n    Clerk->>Desk: Hand in the order\n")
        self.write("01/collaboration.md", text.replace("    Billing->>OrderBook: Read the line\n",
                                                       "    Billing->>OrderBook: Read the line\n    Billing->>OrderBook: Write the total\n"))
        got = dict(self.items(self.build(), "01"))
        # the draft (step 0) comes before the Clerk's request (step 1), so the final reply does not carry it
        self.assertEqual(got["Order taken"], [("OrderBook", "carry", 3)])
        self.assertEqual(got["Ask for the missing part"], [("OrderBook", "carry", 3)])

    def test_entity_message_with_another_verb_has_no_item_and_is_reported(self):
        self.write("01/collaboration.md", TOP.replace("Read the line", "Ponder the line"))
        doc = self.build()
        self.assertEqual(dict(self.items(doc, "01"))["Ponder the line"], [])
        self.assertTrue(any("'Ponder the line' goes to entity OrderBook but 'ponder' is neither an input nor a deliverable verb" in w
                            for w in doc["warnings"]))

    def test_default_verbs_cover_common_words(self):
        self.write("01/collaboration.md", TOP.replace("Read the line", "Check the line").replace("Write the order", "Record the order"))
        got = dict(self.items(self.build(), "01"))
        self.assertEqual(got["Check the line"], [("OrderBook", "in", None)])
        self.assertEqual(got["Record the order"], [("OrderBook", "out", None)])

    def settings(self, **fields):
        self.write("navigator-settings.json", json.dumps(dict({"format": "navigator-settings", "format_version": "1.0"}, **fields)))

    def test_organization_adds_verbs(self):
        self.write("01/collaboration.md", TOP.replace("Read the line", "Ponder the line").replace("Write the order", "Ship the order"))
        self.settings(input_verbs=["Ponder"], deliverable_verbs=["ship"])
        doc = self.build()
        got = dict(self.items(doc, "01"))
        self.assertEqual(got["Ponder the line"], [("OrderBook", "in", None)])
        self.assertEqual(got["Ship the order"], [("OrderBook", "out", None)])
        self.assertIn({"kind": "settings", "path": "OrgDocument/orgModel/navigator-settings.json"}, doc["sources"])
        self.assertIn("ship", doc["verbs"]["deliverable"])
        self.assertEqual(scene_format.validate(doc), [])

    def test_organization_moves_a_default_verb(self):
        self.write("01/collaboration.md", TOP.replace("Read the line", "Check the line"))
        self.settings(deliverable_verbs=["check"])
        got = dict(self.items(self.build(), "01"))
        self.assertEqual(got["Check the line"], [("OrderBook", "out", None)])

    def test_organization_replaces_the_defaults(self):
        self.settings(input_verbs=["read"], deliverable_verbs=["ship"], replace_default_verbs=True)
        doc = self.build()
        self.assertEqual(doc["verbs"], {"input": ["read"], "deliverable": ["ship"]})
        self.assertEqual(dict(self.items(doc, "01"))["Write the order"], [])

    def test_bad_settings_are_refused(self):
        for fields in ({"input_verbs": ["check"], "deliverable_verbs": ["check"]}, {"input_verbs": "read"},
                       {"verbs": []}, {"format": "other"}):
            with self.subTest(fields):
                self.settings(**fields)
                with self.assertRaises(build_scene_data.SettingsError):
                    self.build()

    def test_every_entity_message_yields_an_item_or_a_warning(self):
        self.write("01/collaboration.md", TOP.replace("Read the line", "Ponder the line"))
        doc = self.build()
        for sc in doc["scenes"]:
            types = {p["id"]: p["type"] for p in sc["participants"]}
            for st in sc["steps"]:
                if types[st["to"]] == "entity" and st["kind"] != "reply":
                    self.assertTrue(st["items"] or any(f"step {st['n']} '{st['text']}'" in w for w in doc["warnings"]), st)

    def test_reply_without_a_request_is_reported(self):
        self.write("01/01/collaboration.md", SUB.replace("    Intake->>Check: Check the order\n", ""))
        doc = self.build()
        self.assertTrue(any("reply 'Checked' has no request" in w for w in doc["warnings"]))

    def test_entity_class_comes_from_domain_class(self):
        self.write("01/hierarchy-metadata.json", json.dumps({"nodes": {
            "OrderBook": {"id": "OrderBook", "type": "entity", "source_diagram": "collaboration.md", "domain_class": "Ledger"}}}))
        doc = self.build()
        self.assertEqual(scene_format.validate(doc), [])
        book = next(p for p in self.scene(doc, "01")["participants"] if p["id"] == "OrderBook")
        self.assertEqual(book["class"], "Ledger")
        self.assertEqual(dict((s["text"], s["items"]) for s in self.scene(doc, "01")["steps"])["Write the order"][0]["class"], "Ledger")
        self.assertIsNone(next(p for p in self.scene(doc, "01")["participants"] if p["id"] == "Clerk")["class"])


class WarningTest(OrgModel, unittest.TestCase):
    def test_model_without_diagram_is_an_empty_scene_with_a_warning(self):
        self.write("01/01/collaboration.md", "# 01 - Intake\n\nNo diagram yet.\n")
        doc = self.build()
        self.assertEqual(scene_format.validate(doc), [])
        self.assertEqual(self.scene(doc, "01/01")["steps"], [])
        self.assertTrue(any("01/01/collaboration.md: no sequence diagram" in w for w in doc["warnings"]))

    def test_unreadable_and_unplayed_lines_are_warned(self):
        self.write("01/01/collaboration.md", SUB.replace("    Check-->>Intake: Checked\n",
                                                          "    Note over Check: thinking\n    Check ~~ Intake\n"
                                                          "    Check->>Ghost: Ask a ghost\n    Check-->>Intake\n"))
        doc = self.build()
        self.assertEqual(scene_format.validate(doc), [])
        w = "\n".join(doc["warnings"])
        self.assertIn("note is not played", w)
        self.assertIn("could not be read: 'Check ~~ Intake'", w)
        self.assertIn("names Ghost, not declared as a participant", w)
        self.assertIn("has no caption", w)
        self.assertEqual([s["text"] for s in self.scene(doc, "01/01")["steps"]], ["Check the order", ""])

    def test_dropped_message_keeps_branch_ranges_right(self):
        self.write("01/collaboration.md", TOP.replace("        Intake->>OrderBook: Write the order\n",
                                                      "        Intake->>Nobody: Lost\n        Intake->>OrderBook: Write the order\n"))
        doc = self.build()
        self.assertEqual(scene_format.validate(doc), [])
        b1 = self.scene(doc, "01")["blocks"][0]
        self.assertEqual(b1["branches"][0], {"label": "Order is complete", "first": 2, "last": 3})

    def test_decomposition_to_an_unlisted_folder_is_warned(self):
        self.index([{"folder": "01", "name": "Order Handling", "models": []}])
        doc = self.build()
        self.assertTrue(any("which the index does not list" in w for w in doc["warnings"]))
        self.assertEqual(scene_format.validate(doc), [])

    def test_unclosed_block_is_warned(self):
        self.write("01/01/collaboration.md", SUB.replace("    Check-->>Intake: Checked\n", "    loop Forever\n    Check-->>Intake: Checked\n"))
        doc = self.build()
        self.assertTrue(any("not closed with 'end'" in w for w in doc["warnings"]))


class FormatTest(OrgModel, unittest.TestCase):
    def setUp(self):
        super().setUp()
        self.doc = self.build()

    def broken(self, change):
        doc = copy.deepcopy(self.doc)
        change(doc)
        return scene_format.validate(doc)

    def test_rejects_wrong_format(self):
        self.assertTrue(self.broken(lambda d: d.update(format="org-model-map")))
        self.assertTrue(self.broken(lambda d: d.update(format_version="2.0")))
        self.assertTrue(self.broken(lambda d: d.pop("scenes")))

    def test_rejects_unknown_participant_in_a_step(self):
        self.assertTrue(any("is not a participant" in p for p in
                            self.broken(lambda d: d["scenes"][0]["steps"][0].update({"to": "Nobody"}))))

    def test_rejects_misnumbered_steps(self):
        self.assertTrue(any("numbered in written order" in p for p in
                            self.broken(lambda d: d["scenes"][0]["steps"][1].update(n=5))))

    def test_rejects_arrow_and_kind_that_disagree(self):
        self.assertTrue(any("must have kind" in p for p in
                            self.broken(lambda d: d["scenes"][0]["steps"][0].update(kind="reply"))))

    def test_rejects_step_outside_its_branch(self):
        self.assertTrue(any("outside branch" in p for p in
                            self.broken(lambda d: d["scenes"][0]["steps"][0].update(block="b1", branch=0))))

    def test_rejects_opt_with_two_branches(self):
        def two(d):
            d["scenes"][0]["blocks"][1]["branches"].append({"label": None, "first": None, "last": None})
        self.assertTrue(any("exactly one branch" in p for p in self.broken(two)))

    def test_rejects_one_sided_sub_scene_link(self):
        self.assertTrue(any("does not open this scene" in p or "parent is" in p for p in
                            self.broken(lambda d: d["scenes"][1].update(parent={"scene": "01", "participant": "Billing"}))))


    def test_rejects_parent_figure_on_another_actor(self):
        self.assertTrue(any("drawn as the parent process" in p for p in
                            self.broken(lambda d: d["scenes"][0]["participants"][0].update(figure="team"))))
        self.assertTrue(any("so its figure is 'team'" in p for p in
                            self.broken(lambda d: d["scenes"][1]["participants"][0].update(figure="person"))))

    def test_rejects_carried_item_with_no_deliverable_behind_it(self):
        def bad(d):
            last = d["scenes"][0]["steps"][-1]
            last["items"][0]["written_at"] = 0
        self.assertTrue(any("no earlier deliverable" in p for p in self.broken(bad)))

    def test_rejects_input_on_a_message_to_another_participant(self):
        def bad(d):
            d["scenes"][0]["steps"][0]["items"] = [{"entity": "OrderBook", "class": "OrderBook", "role": "in", "written_at": None}]
        self.assertTrue(any("one entity the message goes to" in p for p in self.broken(bad)))

if __name__ == "__main__":
    unittest.main()
