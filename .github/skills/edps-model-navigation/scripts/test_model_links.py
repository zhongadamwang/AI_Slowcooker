"""Tests for model_links.py: the Browse line in each model folder's main.md, and the orgModel index's.

Uses the two-process orgModel of edps-org-model-map's level tests; nothing depends on this repository's orgModel.
"""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "edps-org-model-map" / "scripts"))  # the shared orgModel fixture
import model_links as ml  # noqa: E402
from test_level_data import build_metadata, make_level_orgmodel  # noqa: E402


class BrowseLineTest(unittest.TestCase):
    def test_path_follows_the_folder_depth(self):
        self.assertEqual(ml.browse_line("01"), "**Browse**: [Map](../../Model%20navigation/01/org-model-map.html) · "
                                               "[Navigator](../../Model%20navigation/01/process-navigator.html)")
        self.assertIn("(../../../../Model%20navigation/01/05/02/org-model-map.html)", ml.browse_line("01/05/02"))

    def test_line_goes_after_the_key_value_lines_as_its_own_paragraph(self):
        text = "# 05 - Design\n\n**Level**: 1\n**Status**: Draft\n\n## System Boundary\n\nBody\n"
        self.assertEqual(ml.with_link(text, "01/05"),
                         "# 05 - Design\n\n**Level**: 1\n**Status**: Draft\n\n" + ml.browse_line("01/05") + "\n\n## System Boundary\n\nBody\n")

    def test_heading_without_key_value_lines(self):
        self.assertEqual(ml.with_link("# 01 - Orders\n\nText\n", "01"), "# 01 - Orders\n\n" + ml.browse_line("01") + "\n\nText\n")


class LinksTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.org = make_level_orgmodel(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_missing_lists_every_model_folder_until_added_once(self):
        self.assertEqual(ml.missing(self.org), ["01", "01/01", "01/01/01", "02"])
        changed = ml.add_links(self.org)
        self.assertEqual(changed, ["01", "01/01", "02"])  # 01/01/01 has no main.md in this fixture
        self.assertEqual(ml.missing(self.org), ["01/01/01"])
        before = (self.org / "01" / "01" / "main.md").read_text(encoding="utf-8")
        self.assertEqual(ml.add_links(self.org), [])  # nothing added twice
        self.assertEqual((self.org / "01" / "01" / "main.md").read_text(encoding="utf-8"), before)
        self.assertIn(ml.browse_line("01/01"), before)

    def test_command_reports_and_fails_until_linked(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(ml.main(["--orgmodel", str(self.org)]), 1)
            self.assertEqual(ml.main(["--orgmodel", str(self.org), "--add"]), 0)
        self.assertIn("MISSING 01/01/main.md has no link to its pages", out.getvalue())
        self.assertIn("ADDED 01/01/main.md", out.getvalue())

    def test_orgmodel_index_links_to_the_organization_level(self):
        with contextlib.redirect_stdout(io.StringIO()):
            build_metadata.write_index(self.org)
        index = (self.org / "hierarchy-index.md").read_text(encoding="utf-8")
        self.assertIn("**Browse**: [Map](../Model%20navigation/org-model-map.html) · "
                      "[Navigator](../Model%20navigation/process-navigator.html)", index)


if __name__ == "__main__":
    unittest.main()
