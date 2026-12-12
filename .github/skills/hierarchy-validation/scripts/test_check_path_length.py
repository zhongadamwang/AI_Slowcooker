"""Tests for check_path_length.py (HN-5 Path Length)."""
import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_path_length import check, main  # noqa: E402

# The longest path inside a model folder the file rule allows (80 characters).
LONG_FILE = "use-case-scripts/UC-001-" + "x" * (80 - len("use-case-scripts/UC-001-") - 3) + ".md"


def make_tree(repo, levels, prefix="OrgDocument/orgModel", file_in_deepest=LONG_FILE):
    """A process 01 with `levels` sub-model levels (01/01/...), each with main.md."""
    (repo / ".git").mkdir(exist_ok=True)
    folder = repo / prefix / "01"
    for level in range(levels + 1):
        if level:
            folder = folder / "01"
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "main.md").write_text(f"# 01 - Level {level}\n", encoding="utf-8")
        (folder / "collaboration.md").write_text("sequenceDiagram\n", encoding="utf-8")
    target = folder / file_in_deepest
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("x\n", encoding="utf-8")
    return repo / prefix, folder


class PathLengthTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name)

    def test_ten_levels_pass_with_a_100_character_clone_folder(self):
        self.assertEqual(len(LONG_FILE), 80)
        org, deepest = make_tree(self.repo, 10)
        findings, summaries = check([org])
        self.assertEqual(findings, [])
        # 100 + 1 + "OrgDocument/orgModel/01" (23) + 10 x "/01" (30) + "/" + 80 = 235
        self.assertEqual(summaries[0]["longest_length"], 235)
        self.assertEqual(summaries[0]["deepest_model"], deepest.relative_to(self.repo).as_posix())
        self.assertEqual(summaries[0]["levels_left"], 8)

    def test_depth_alone_is_never_reported(self):
        org, _ = make_tree(self.repo, 12)
        findings, summaries = check([org])
        self.assertEqual(findings, [])
        self.assertEqual(summaries[0]["longest_length"], 241)
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(main([str(org)]), 0)
        self.assertNotIn("depth", out.getvalue().lower())

    def test_over_long_path_is_reported_with_length_and_folder(self):
        org, _ = make_tree(self.repo, 12, prefix="OrgDocument/projects/08 - Building Network diagram graph/"
                                                  "artifacts/Sample Data/test-orgModel")
        findings, _ = check([org])
        errors = [f for f in findings if f["severity"] == "ERROR"]
        self.assertEqual(len(errors), 1)
        self.assertTrue(errors[0]["location"].endswith(LONG_FILE))
        self.assertRegex(errors[0]["message"], r"full path would be \d{3} characters")
        self.assertIn("shorten the folders above the tree (OrgDocument/projects/08 - Building Network diagram graph/"
                      "artifacts/Sample Data/test-orgModel)", errors[0]["message"])
        with redirect_stdout(io.StringIO()):
            self.assertEqual(main([str(org)]), 1)

    def test_long_file_inside_a_model_folder_names_the_file_to_shorten(self):
        long_name = "use-case-scripts/UC-001-" + "y" * 120 + ".md"
        org, deepest = make_tree(self.repo, 10, file_in_deepest=long_name)
        errors = [f for f in check([org])[0] if f["severity"] == "ERROR"]
        self.assertEqual(len(errors), 1)
        self.assertIn(f"shorten '{long_name}' inside its model folder {deepest.relative_to(self.repo).as_posix()}",
                      errors[0]["message"])

    def test_file_rule_warns_before_the_limit_is_reached(self):
        name = "tc-" + "z" * 90 + ".md"
        org, _ = make_tree(self.repo, 1, file_in_deepest=name)
        findings, _ = check([org])
        self.assertEqual([f["severity"] for f in findings], ["WARN"])
        self.assertIn("is 96 characters (file rule: at most 80)", findings[0]["message"])

    def test_options_change_the_assumptions(self):
        org, _ = make_tree(self.repo, 10)
        self.assertEqual(check([org], clone_length=130)[0][0]["severity"], "ERROR")
        self.assertEqual(check([org], limit=1000)[1][0]["levels_left"], 255)

    def test_old_named_folders_are_measured_as_they_are(self):
        (self.repo / ".git").mkdir()
        sub = self.repo / "OrgDocument/orgModel/01 - Order Process/01-OrderHandlingBoundary"
        sub.mkdir(parents=True)
        for folder in (sub.parent, sub):
            (folder / "main.md").write_text("# x\n", encoding="utf-8")
        findings, summaries = check([self.repo / "OrgDocument/orgModel"])
        self.assertEqual(findings, [])
        self.assertEqual(summaries[0]["deepest_model"],
                         "OrgDocument/orgModel/01 - Order Process/01-OrderHandlingBoundary")

    def test_old_names_over_the_limit_point_to_conversion(self):
        (self.repo / ".git").mkdir()
        sub = self.repo / ("OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/"
                           "test-orgModel/01 - eService Express Operations/01-RecipeWorkflowBoundary")
        sub.mkdir(parents=True)
        for folder in (sub.parent, sub):
            (folder / "main.md").write_text("# x\n", encoding="utf-8")
        (sub / "boundary-validation-report.json").write_text("{}", encoding="utf-8")
        errors = {Path(f["location"]).name: f["message"] for f in check([sub.parents[1]])[0]
                  if f["severity"] == "ERROR"}
        self.assertEqual(sorted(errors), ["boundary-validation-report.json", "main.md"])  # 284 and 260
        message = errors["boundary-validation-report.json"]
        self.assertIn("full path would be 284 characters", message)
        # Only the two model folders shrink (53 characters); the project folder above the tree does not.
        self.assertIn("convert it with migration-tools (the path would then be 231 characters)", message)

    def test_real_orgdocument_trees_fit(self):
        repo = Path(__file__).resolve().parents[3]
        trees = [repo / "OrgDocument/orgModel"]
        findings, _ = check(trees, repo_root=repo)
        self.assertEqual([f for f in findings if f["severity"] == "ERROR"], [])


if __name__ == "__main__":
    unittest.main()
