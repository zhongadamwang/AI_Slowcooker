"""Run the validator end-to-end over each fixture's real boundary files.

For every folder under ../fixtures/, this loads the boundary tree from disk
(main.md, domain-model.md, use-case-model.json + scripts, ui-model.json),
validates it, and compares status, finding IDs, and severities against
expected-report.json.

Fixture folders hold test inputs and expected results only. The generated
reports are run output: they are written only with --out, to a folder you
name (usually a project's artifacts/Testing), never into the skill folder.

Usage: python3 run_fixtures.py [--out DIR]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from alignment_loader import discover_boundaries
from alignment_report import report_to_markdown
from validate_alignment import run_round

FIXTURES_DIR = Path(__file__).resolve().parents[1] / "fixtures"
GENERATED_AT = "2026-11-08T00:00:00Z"  # fixed, so generated reports are reproducible


def run_fixture(fixture_dir: Path) -> dict:
    """Validate every boundary found in a fixture folder; paths are recorded relative to it."""
    expected = json.loads((fixture_dir / "expected-report.json").read_text(encoding="utf-8"))
    folders = discover_boundaries(fixture_dir)
    return run_round(expected["round_id"], folders, fixture_dir, generated_at=GENERATED_AT)


def summarize(report: dict) -> tuple:
    return report["status"], [(f["finding_id"], f["severity"]) for f in report["findings"]]


def main(argv: list | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate each fixture from disk and compare with its expected report.")
    parser.add_argument("--out", type=Path, help="also write each fixture's generated report to DIR/<fixture>-report.json/.md "
                                                 "(for example a project's artifacts/Testing); nothing is written without it")
    args = parser.parse_args(argv)
    out = args.out.resolve() if args.out else None
    if out and (out == FIXTURES_DIR.parent or FIXTURES_DIR.parent in out.parents):
        parser.error("--out must be outside the skill folder; run output belongs in a project's artifacts/Testing")

    fixtures = sorted(p for p in FIXTURES_DIR.iterdir() if (p / "expected-report.json").is_file())
    all_matched = True
    for fixture_dir in fixtures:
        generated = run_fixture(fixture_dir)
        if out:
            out.mkdir(parents=True, exist_ok=True)
            (out / f"{fixture_dir.name}-report.json").write_text(json.dumps(generated, indent=2) + "\n", encoding="utf-8")
            (out / f"{fixture_dir.name}-report.md").write_text(report_to_markdown(generated), encoding="utf-8")

        expected = json.loads((fixture_dir / "expected-report.json").read_text(encoding="utf-8"))
        matched = summarize(generated) == summarize(expected)
        all_matched = all_matched and matched
        print(f"[{'OK' if matched else 'MISMATCH'}] {fixture_dir.name}: "
              f"generated {summarize(generated)}, expected {summarize(expected)}")

    if not all_matched:
        print("\nFAILURE: one or more fixtures did not match their expected status and findings.")
        return 1
    print(f"\nAll {len(fixtures)} fixtures: generated status and findings match expected-report.json.")
    if out:
        print(f"Generated reports written to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
