"""run_fixtures.py keeps run output out of the skill folder (PRJ-09 SCOPE-CHG-002)."""

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import run_fixtures

SKILL_DIR = Path(__file__).resolve().parents[1]


def skill_files():
    return {p for p in SKILL_DIR.rglob("*") if p.is_file() and "__pycache__" not in p.parts}


class RunFixturesTest(unittest.TestCase):
    def run_main(self, *argv):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return run_fixtures.main(list(argv))

    def test_default_run_writes_nothing(self):
        before = skill_files()
        self.assertEqual(self.run_main(), 0)
        self.assertEqual(skill_files(), before)

    def test_out_writes_reports_to_the_named_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            before = skill_files()
            self.assertEqual(self.run_main("--out", tmp), 0)
            fixtures = sorted(p.name for p in run_fixtures.FIXTURES_DIR.iterdir() if (p / "expected-report.json").is_file())
            self.assertEqual(sorted(p.name for p in Path(tmp).iterdir()),
                             sorted(f"{n}-report.{ext}" for n in fixtures for ext in ("json", "md")))
            self.assertEqual(skill_files(), before)

    def test_out_inside_the_skill_folder_is_refused(self):
        with self.assertRaises(SystemExit):
            self.run_main("--out", str(run_fixtures.FIXTURES_DIR / "three-level-valid"))

    def test_no_run_output_is_kept_in_the_fixtures(self):
        self.assertEqual([p for p in run_fixtures.FIXTURES_DIR.rglob("generated-report.*")], [])


if __name__ == "__main__":
    unittest.main()
