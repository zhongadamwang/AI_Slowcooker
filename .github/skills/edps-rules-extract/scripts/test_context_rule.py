"""The context rule (contract Section 3.6) is quoted word for word where agents start: the workflow orchestrator and
the skill navigator, and, when this repository has one, the orgModel's README.md."""
import re
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[2]
CONTRACT = SKILLS / "edps-model-validatealignment" / "references" / "cross-model-alignment-contract.md"
README = SKILLS.parents[1] / "OrgDocument" / "orgModel" / "README.md"


def rule():
    section = CONTRACT.read_text(encoding="utf-8").split("### 3.6 ", 1)[1]
    return re.search(r"^> (Work from the orgModel.*)$", section, re.M).group(1)


class ContextRuleTest(unittest.TestCase):
    def test_quoted_where_agents_start(self):
        for path in (SKILLS / "edps-workflow-orchestrator" / "SKILL.md", SKILLS / "edps-skill-navigator" / "SKILL.md"):
            self.assertIn("> " + rule(), path.read_text(encoding="utf-8"), path)

    @unittest.skipUnless(README.is_file(), "no orgModel README in this repository")
    def test_quoted_in_the_orgmodel_readme(self):
        self.assertIn("> " + rule(), README.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
