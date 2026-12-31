"""The completion gate passes a valid, rendered rules proposal and fails a broken one."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rules_model as rm  # noqa: E402
from test_rules_model import PROPOSAL  # noqa: E402

RUN_GATE = HERE.parents[1] / "edps-workflow-orchestrator" / "scripts" / "run_gate.py"


class GateTest(unittest.TestCase):
    def gate(self, proposal, render=True):
        with tempfile.TemporaryDirectory() as d:
            analysis = Path(d) / "artifacts" / "Analysis"
            analysis.mkdir(parents=True)
            (analysis / "rules-proposal.json").write_text(json.dumps(proposal))
            if render:
                (analysis / "rules-proposal.md").write_text(rm.render_proposal(proposal))
            out = subprocess.run([sys.executable, str(RUN_GATE), "edps-rules-extract", "--project", d, "--json"],
                                 capture_output=True, text=True).stdout
        data = json.loads(out)
        return data["status"], {c["id"]: c["status"] for c in data["checks"]}

    def test_valid_proposal_passes(self):
        status, checks = self.gate(PROPOSAL)
        self.assertEqual(status, "passed")
        self.assertEqual(set(checks.values()), {"passed"})

    def test_rule_without_sources_fails(self):
        proposal = copy.deepcopy(PROPOSAL)
        proposal["proposals"][0]["rule"]["sources"] = []
        status, checks = self.gate(proposal)
        self.assertEqual(status, "failed")
        self.assertEqual(checks["rules_complete_and_traced"], "failed")

    def test_unplaced_proposal_and_missing_markdown_fail(self):
        proposal = copy.deepcopy(PROPOSAL)
        del proposal["proposals"][0]["model_path"]
        status, checks = self.gate(proposal, render=False)
        self.assertEqual(status, "failed")
        self.assertEqual((checks["proposals_placed"], checks["proposal_files_exist"]), ("failed", "failed"))


if __name__ == "__main__":
    unittest.main()
