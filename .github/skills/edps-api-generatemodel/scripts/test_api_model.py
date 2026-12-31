"""Tests for api_model.py: the shape check and the Markdown it writes. Builds its own small boundary."""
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
import api_model as am  # noqa: E402

MODEL = {
    "model_id": "APIM-STATUS", "boundary_ref": "BND-STATUS", "generated_at": "2026-01-01T00:00:00Z",
    "changelog": [{"version": "1.0", "date": "2026-01-01", "change": "Initial generation"}],
    "operations": [{
        "operation_id": "OP-001", "name": "Report a request", "caller_refs": ["A-001"], "message": "Report a request",
        "use_case_refs": ["UC-001"], "reads": ["E-002"], "changes": ["E-001"],
        "request": [{"name": "customerId", "entity_ref": "E-002"},
                    {"name": "reference", "type": "string", "description": "The caller's own number"}],
        "response": [{"name": "requestId", "entity_ref": "E-001", "property": "requestId"}],
        "errors": [{"code": "UNKNOWN_CUSTOMER", "condition": "No customer with that id"}],
    }],
}


def broken(change):
    model = copy.deepcopy(MODEL)
    change(model)
    return am.check(model)


class CheckTest(unittest.TestCase):
    def test_valid_model(self):
        self.assertEqual(am.check(MODEL), [])

    def test_empty_operations_are_valid(self):
        self.assertEqual(broken(lambda m: m.update(operations=[])), [])

    def test_missing_model_fields(self):
        self.assertEqual(broken(lambda m: m.pop("boundary_ref")), ["model: missing boundary_ref"])
        self.assertIn("model: changelog must be a non-empty list", broken(lambda m: m.update(changelog=[])))

    def test_operation_id_format_and_uniqueness(self):
        self.assertIn("OP-1: operation_id must look like OP-001", broken(lambda m: m["operations"][0].update(operation_id="OP-1")))
        twice = broken(lambda m: m["operations"].append(copy.deepcopy(m["operations"][0])))
        self.assertIn("OP-001: operation_id used more than once", twice)

    def test_missing_operation_field(self):
        self.assertEqual(broken(lambda m: m["operations"][0].pop("message")), ["OP-001: missing message"])

    def test_callers_and_use_cases_must_name_one(self):
        self.assertIn("OP-001: caller_refs must name at least one", broken(lambda m: m["operations"][0].update(caller_refs=[])))
        self.assertIn("OP-001: use_case_refs must name at least one", broken(lambda m: m["operations"][0].update(use_case_refs=[])))

    def test_field_needs_entity_ref_or_type(self):
        both = broken(lambda m: m["operations"][0]["request"][0].update(type="string"))
        self.assertEqual(both, ["OP-001.request[0] (customerId): give either entity_ref or type, not both or neither"])
        neither = broken(lambda m: m["operations"][0]["response"][0].pop("entity_ref"))
        self.assertEqual(len(neither), 1)

    def test_error_codes(self):
        self.assertIn("OP-001.errors[1]: error code UNKNOWN_CUSTOMER used more than once",
                      broken(lambda m: m["operations"][0]["errors"].append(dict(m["operations"][0]["errors"][0]))))
        self.assertIn("OP-001.errors[0]: an error needs a code and a condition",
                      broken(lambda m: m["operations"][0]["errors"][0].pop("condition")))

    def test_rule_ref(self):
        self.assertEqual(broken(lambda m: m["operations"][0]["errors"][0].update(rule_ref="BR-012")), [])
        self.assertEqual(broken(lambda m: m["operations"][0]["errors"][0].update(rule_ref="rule 12")),
                         ["OP-001.errors[0]: rule_ref must be a rule ID like BR-001"])

    def test_not_an_object(self):
        self.assertEqual(am.check([]), ["model: not a JSON object"])


class RenderTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)
        (self.folder / "use-case-model.json").write_text(json.dumps(
            {"actors": [{"actor_id": "A-001", "actor_name": "Customer CRM", "interaction": "automated"}]}))
        (self.folder / "domain-model.md").write_text(
            "# Domain Model\n\n## Entities\n\n### ServiceRequest *(E-001)*\nA request.\n\n### Customer *(E-002)*\nA customer.\n")

    def test_names_from_the_boundary(self):
        md = am.render(MODEL, self.folder)
        self.assertIn("### Report a request *(OP-001)*", md)
        self.assertIn('**Called by**: Customer CRM (A-001) · **Answers**: "Report a request"', md)
        self.assertIn("**Reads**: Customer (E-002) · **Changes**: ServiceRequest (E-001)", md)
        self.assertIn("| requestId | ServiceRequest (E-001).requestId |", md)
        self.assertIn("| reference | string: The caller's own number |", md)
        self.assertIn("| UNKNOWN_CUSTOMER | No customer with that id |", md)
        self.assertIn("*(Boundary: BND-STATUS; Ref: UC-001)*", md)
        self.assertIn("## Changelog", md)

    def test_rule_column_only_when_an_error_cites_a_rule(self):
        cited = copy.deepcopy(MODEL)
        cited["operations"][0]["errors"][0]["rule_ref"] = "BR-012"
        self.assertIn("| UNKNOWN_CUSTOMER | No customer with that id | BR-012 |", am.render(cited))
        self.assertIn("| Error | When |\n|---|---|\n", am.render(MODEL))

    def test_ids_without_the_other_models(self):
        self.assertIn("**Called by**: A-001", am.render(MODEL))

    def test_empty_model_with_note(self):
        md = am.render(dict(MODEL, operations=[], generation_note="No other system uses this boundary."))
        self.assertIn("> No other system uses this boundary.", md)
        self.assertIn("No operations.", md)


class WorkedExampleTest(unittest.TestCase):
    """The worked example's api-model.json is valid, and its api-model.md is exactly what --render writes."""
    FOLDER = HERE.parent / "examples" / "api-only-boundary" / "01"

    def test_valid_and_rendered(self):
        model = json.loads((self.FOLDER / "api-model.json").read_text())
        self.assertEqual(am.check(model), [])
        self.assertEqual(am.render(model, self.FOLDER), (self.FOLDER / "api-model.md").read_text())

class CommandTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "api-model.json"

    def run_main(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = am.main(list(args))
        return code, out.getvalue() + err.getvalue()

    def test_check_valid_and_invalid(self):
        self.path.write_text(json.dumps(MODEL))
        self.assertEqual(self.run_main("--check", str(self.path))[0], 0)
        self.path.write_text(json.dumps(dict(MODEL, model_id="")))
        code, out = self.run_main("--check", str(self.path))
        self.assertEqual(code, 1)
        self.assertIn("model_id must be a non-empty string", out)

    def test_unreadable_file(self):
        self.path.write_text("{")
        self.assertEqual(self.run_main("--check", str(self.path))[0], 1)

    def test_render_writes_beside_and_is_stable(self):
        self.path.write_text(json.dumps(MODEL))
        self.assertEqual(self.run_main("--render", str(self.path))[0], 0)
        md = self.path.with_name("api-model.md")
        first = md.read_text()
        self.run_main("--render", str(self.path))
        self.assertEqual(md.read_text(), first)

    def test_render_refuses_an_invalid_model(self):
        self.path.write_text(json.dumps(dict(MODEL, operations="x")))
        self.assertEqual(self.run_main("--render", str(self.path))[0], 1)
        self.assertFalse(self.path.with_name("api-model.md").exists())


if __name__ == "__main__":
    unittest.main()
