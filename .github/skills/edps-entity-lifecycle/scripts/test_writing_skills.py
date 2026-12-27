"""The skills that write domain models keep their Lifecycles sections and run the check (references/lifecycle-format.md).

edps-documentation-automation and edps-orgmodel-update are instructions only, so their SKILL.md wording is what keeps
lifecycles; edps-hierarchy-management's place_classes.py moves them, which its own tests cover."""
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[2]


def skill(name):
    return (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")


class WritingSkillsTest(unittest.TestCase):
    def test_documentation_automation_keeps_the_section_and_runs_the_check(self):
        text = skill("edps-documentation-automation")
        self.assertIn("## Lifecycles  <!-- keep an existing section exactly as it is", text)
        self.assertIn("carry it over unchanged", text)
        self.assertIn("edps-entity-lifecycle/scripts/check_lifecycles.py", text)

    def test_orgmodel_update_keeps_the_section_and_reports_the_check(self):
        text = skill("edps-orgmodel-update")
        self.assertIn("the `## Lifecycles` section (`edps-entity-lifecycle`) as they are", text)
        self.assertIn("edps-entity-lifecycle/scripts/check_lifecycles.py", text)
        self.assertIn("### Entity Lifecycles", text)

    def test_place_classes_moves_lifecycles(self):
        self.assertIn("lifecycle", skill("edps-hierarchy-management").split("## Place Classes Operation")[1].split("## References")[0])


if __name__ == "__main__":
    unittest.main()
