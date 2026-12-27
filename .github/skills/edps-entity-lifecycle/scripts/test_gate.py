"""The completion gate reads check_lifecycles.py's report: it passes a clean report and fails one with an error."""
import contextlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_lifecycles as cl  # noqa: E402
from test_check_lifecycles import TICKET, make  # noqa: E402

RUN_GATE = HERE.parents[1] / "edps-workflow-orchestrator" / "scripts" / "run_gate.py"
REPORT_CHECKS = ("lifecycle_report_exists", "lifecycle_report_format", "no_lifecycle_errors", "every_entity_decided")


class GateTest(unittest.TestCase):
    def gate(self, lifecycles):
        with tempfile.TemporaryDirectory() as d:
            org = make(Path(d) / "model", lifecycles=lifecycles)
            project = Path(d) / "project"
            with contextlib.redirect_stdout(io.StringIO()):
                cl.main(["--orgmodel", str(org), "--report", str(project / "artifacts" / "Testing" / "lifecycle-check.json")])
            out = subprocess.run([sys.executable, str(RUN_GATE), "edps-entity-lifecycle", "--project", str(project), "--json"],
                                 capture_output=True, text=True).stdout
        return {c["id"]: c["status"] for c in json.loads(out)["checks"] if c["id"] in REPORT_CHECKS}

    def test_clean_report_passes_the_hard_checks(self):
        status = self.gate(TICKET)
        self.assertEqual([status[c] for c in REPORT_CHECKS[:3]], ["passed"] * 3)
        self.assertEqual(status["every_entity_decided"], "failed")  # Customer has no decision yet: soft

    def test_an_error_fails_the_gate(self):
        status = self.gate(TICKET.replace("Open --> Closed", "Lost --> Closed"))
        self.assertEqual(status["no_lifecycle_errors"], "failed")


if __name__ == "__main__":
    unittest.main()
