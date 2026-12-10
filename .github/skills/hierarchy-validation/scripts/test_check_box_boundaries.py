"""Tests for HX-6 Box Boundary Consistency (check_box_boundaries.py)."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

from check_box_boundaries import check, main

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "hierarchy-management" / "scripts"))
from build_metadata import refresh  # noqa: E402
from test_build_metadata import CHILD_DIAGRAM, make_process  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[4]


class BoxBoundaryRuleTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.proc = make_process(self.tmp.name)
        refresh(self.proc, now="2026-12-10T00:00:00Z")
        self.meta = self.proc / "hierarchy-metadata.json"

    def tearDown(self):
        self.tmp.cleanup()

    def edit(self, change):
        doc = json.loads(self.meta.read_text(encoding="utf-8"))
        change(doc)
        self.meta.write_text(json.dumps(doc), encoding="utf-8")

    def test_matching_metadata_passes(self):
        self.assertEqual(check(self.proc), [])
        self.assertEqual(main(["x", str(self.proc)]), 0)

    def test_wrong_box_boundary_is_an_error(self):
        self.edit(lambda d: d["nodes"]["Catalog"].update(box_boundary="Storefront"))
        findings = check(self.proc)
        self.assertEqual([(f["rule"], f["severity"], f["location"]) for f in findings], [("HX-6", "ERROR", "nodes.Catalog")])
        self.assertEqual(main(["x", str(self.proc)]), 1)

    def test_null_for_boxed_participant_is_an_error(self):
        self.edit(lambda d: d["nodes"]["Pricing"].update(box_boundary=None))
        self.assertIn("box 'Order Intake'", check(self.proc)[0]["message"])

    def test_diagram_edited_without_refresh_is_an_error(self):
        child = self.proc / "01-OrderHandlingBoundary" / "collaboration.md"
        child.write_text(CHILD_DIAGRAM.replace('box Aqua Payment Services', 'box Aqua Billing'), encoding="utf-8")
        locations = {f["location"] for f in check(self.proc)}
        self.assertIn("nodes.Payments", locations)
        self.assertIn("box_boundaries[01-OrderHandlingBoundary/collaboration.md]", locations)
        refresh(self.proc, now="2026-12-11T00:00:00Z")
        self.assertEqual(check(self.proc), [])

    def test_version_1_2_file_passes(self):
        def strip(d):
            d["schema_version"] = "1.2"
            d.pop("box_boundaries")
            for n in d["nodes"].values():
                n.pop("box_boundary", None)
        self.edit(strip)
        self.assertEqual(check(self.proc), [])

    def test_real_orgmodel_passes(self):
        org = REPO_ROOT / "OrgDocument" / "orgModel"
        if not org.is_dir():
            self.skipTest("orgModel not present")
        for proc in sorted(p for p in org.iterdir() if (p / "hierarchy-metadata.json").exists()):
            self.assertEqual(check(proc), [], proc.name)


if __name__ == "__main__":
    unittest.main()
