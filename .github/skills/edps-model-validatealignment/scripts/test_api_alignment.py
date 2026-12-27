"""API model alignment (contract Sections 2.3 and 3.4, findings A1 to A9), through the loader from real folders.

Each test writes one small software boundary used by an automated "Order Client", changes one thing, and checks the
round's status and findings.
"""
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from alignment_loader import load_round  # noqa: E402
from alignment_validator import validate_round  # noqa: E402

MAIN = """# 01 - Order API

## System Boundary

- **Boundary ID**: `BND-ORDER-API`
- **Boundary Type**: `{type}`
- **Rationale**: Other systems place orders through it.
- **Hierarchy Path**: `01/`
"""
DOMAIN = "# Order API — Domain Model\n\n## Entities\n\n### Order *(E-001)*\nAn order.\n\n### Customer *(E-002)*\nA customer.\n"
ACTORS = [{"actor_id": "A-001", "actor_name": "Order Client", "boundary_id": "BND-ORDER-API",
           "actor_kind": "external-system", "interaction": "automated"}]
USE_CASES = [{"use_case_id": "UC-001", "name": "Place an order", "goal": "Place an order", "primary_actor_ref": "A-001",
              "boundary_ref": "BND-ORDER-API", "requirement_refs": ["R-1"]}]
MESSAGES = ["OrderClient->>OrderAPI: Place an order", "OrderAPI->>Orders: Record the order",
            "OrderAPI-->>OrderClient: Order placed"]
OPERATION = {"operation_id": "OP-001", "name": "Place an order", "caller_refs": ["A-001"], "message": "Place an order",
             "use_case_refs": ["UC-001"], "reads": ["E-002"], "changes": ["E-001"],
             "request": [{"name": "customerId", "entity_ref": "E-002"}],
             "response": [{"name": "orderId", "entity_ref": "Order", "property": "orderId"}],
             "errors": [{"code": "UNKNOWN_CUSTOMER", "condition": "No customer with that id"}]}


def collaboration(lines, people=()):
    decl = ['    participant OrderClient@{ "type": "actor", "label": "Order Client" }']
    decl += [f'    participant {p}@{{ "type": "actor", "label": "{p}" }}' for p in people]
    body = "\n".join(decl + ["", "    box Order API",
                             '        participant OrderAPI@{ "type": "boundary", "label": "Order API" }',
                             '        participant Orders@{ "type": "control", "label": "Orders" }', "    end", ""]
                     + [f"    {line}" for line in lines])
    return f"# Collaboration\n\n```mermaid\nsequenceDiagram\n{body}\n```\n"


class APIAlignmentTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def round(self, boundary_type="software", actors=None, operations=None, messages=None, people=(),
              api=True, collab=True, model_extra=None, api_text=None):
        folder = Path(tempfile.mkdtemp(dir=self.tmp.name)) / "01"
        folder.mkdir()
        (folder / "main.md").write_text(MAIN.format(type=boundary_type))
        (folder / "domain-model.md").write_text(DOMAIN)
        (folder / "use-case-model.json").write_text(json.dumps({
            "model_id": "UCM-ORDER-API", "boundary_ref": {"boundary_id": "BND-ORDER-API", "boundary_type": boundary_type},
            "actors": ACTORS if actors is None else actors, "use_cases": USE_CASES}))
        if api:
            model = {"model_id": "APIM-ORDER-API", "boundary_ref": "BND-ORDER-API",
                     "changelog": [{"version": "1.0", "date": "2026-01-01", "change": "Initial"}],
                     "operations": [copy.deepcopy(OPERATION)] if operations is None else operations}
            model.update(model_extra or {})
            (folder / "api-model.json").write_text(api_text if api_text is not None else json.dumps(model))
        if collab:
            (folder / "collaboration.md").write_text(collaboration(MESSAGES if messages is None else messages, people))
        loaded = load_round([folder], folder.parent)
        report = validate_round("R", loaded.boundaries, loaded.domain_models, loaded.use_case_models,
                                loaded.ui_models, loaded.load_errors, loaded.api_models, loaded.collaborations)
        return report.status, [f.description for f in report.findings]

    def assertOne(self, result, *words):
        status, findings = result
        self.assertEqual(status, "INVALID_INPUT", findings)
        self.assertEqual(len(findings), 1, findings)
        for word in words:
            self.assertIn(word, findings[0])

    def test_aligned_model_passes(self):
        self.assertEqual(self.round(), ("PASS", []))

    def test_people_and_systems_with_matching_operations_pass(self):
        people = ACTORS + [{"actor_id": "A-002", "actor_name": "Clerk", "interaction": "direct"}]
        self.assertEqual(self.round(actors=people, people=("Clerk",),
                                    messages=MESSAGES + ["Clerk->>OrderAPI: Look up an order"]), ("PASS", []))

    def test_a1_missing_api_model(self):
        self.assertOne(self.round(api=False), "api-model.json is required", "A-001")

    def test_a2_missing_collaboration(self):
        self.assertOne(self.round(collab=False), "collaboration.md is required")

    def test_a3_api_model_without_an_automated_actor(self):
        people = [dict(ACTORS[0], interaction="direct")]
        self.assertOne(self.round(actors=people), "no actor of its use-case model is automated")

    def test_a3_api_model_on_a_non_software_boundary(self):
        self.assertOne(self.round(boundary_type="non-software"), "non-software but has an API model")

    def test_people_only_boundary_needs_no_api_model(self):
        people = [dict(ACTORS[0], interaction="direct")]
        self.assertEqual(self.round(actors=people, api=False, collab=False), ("PASS", []))

    def test_a4_boundary_ref(self):
        self.assertOne(self.round(model_extra={"boundary_ref": "BND-OTHER"}), "declares boundary_ref BND-OTHER")

    def test_a5_caller_not_automated(self):
        self.assertOne(self.round(operations=[dict(OPERATION, caller_refs=["A-001", "A-009"])]), "caller A-009")

    def test_a6_unknown_or_no_use_case(self):
        self.assertOne(self.round(operations=[dict(OPERATION, use_case_refs=["UC-009"])]), "use case UC-009")
        self.assertOne(self.round(operations=[dict(OPERATION, use_case_refs=[])]), "names no use case")

    def test_a7_unresolved_entity(self):
        self.assertOne(self.round(operations=[dict(OPERATION, changes=["E-009"])]), "entity E-009")
        field = [{"name": "x", "entity_ref": "Invoice"}]
        self.assertOne(self.round(operations=[dict(OPERATION, response=field)]), "entity Invoice")

    def test_a8_message_with_no_operation(self):
        self.assertOne(self.round(messages=MESSAGES + ["OrderClient->>OrderAPI: Cancel an order"]),
                       "'Cancel an order'", "matches no operation")

    def test_a8_message_with_two_operations(self):
        twice = [OPERATION, dict(OPERATION, operation_id="OP-002")]
        self.assertOne(self.round(operations=twice), "matches more than one operation: OP-001, OP-002")

    def test_a9_operation_answering_no_message(self):
        extra = dict(OPERATION, operation_id="OP-002", name="Cancel", message="Cancel an order")
        self.assertOne(self.round(operations=[OPERATION, extra]), "Operation OP-002", "'Cancel an order'")

    def test_matching_ignores_case_and_spaces(self):
        self.assertEqual(self.round(operations=[dict(OPERATION, message="place  an ORDER")]), ("PASS", []))

    def test_replies_and_inner_messages_are_not_operations(self):
        self.assertEqual(self.round(messages=MESSAGES + ["Orders->>OrderAPI: Order stored"]), ("PASS", []))

    def test_unresolved_marker_needs_clarification(self):
        status, findings = self.round(operations=[dict(OPERATION, use_case_refs=["UC-001 [UNRESOLVED — see changelog]"])])
        self.assertEqual(status, "NEEDS_CLARIFICATION")
        self.assertIn("unresolved use-case reference", findings[0])

    def test_unreadable_api_model_is_one_error(self):
        self.assertOne(self.round(api_text="{"), "could not be read")

    def test_versions_include_the_api_model_and_collaboration(self):
        folder = Path(tempfile.mkdtemp(dir=self.tmp.name)) / "01"
        folder.mkdir()
        (folder / "main.md").write_text(MAIN.format(type="software"))
        (folder / "api-model.json").write_text("{}")
        loaded = load_round([folder], folder.parent)
        versions = loaded.versions["BND-ORDER-API"]
        self.assertIsNotNone(versions["api_model"])
        self.assertIsNone(versions["collaboration_model"])

if __name__ == "__main__":
    unittest.main()
