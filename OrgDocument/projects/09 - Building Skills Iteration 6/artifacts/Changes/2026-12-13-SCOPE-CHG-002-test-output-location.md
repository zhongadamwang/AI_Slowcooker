# Test Output Kept Out of Skill Folders

**Change ID**: SCOPE-CHG-002  
**Date Created**: 2026-12-13  
**Requested By**: Project owner  
**Type**: Scope addition after completion  
**Decision**: [DD-012](../Analysis/design-decisions.md)  
**Status**: Implemented (2026-12-13)

## Request

The owner found test material saved in the skill folders and asked for artifacts to be kept in their proper location.

## Findings

A survey of `.github/skills` found test material in three skills, all added by PRJ-07:

| What | Where | Kind | Outcome |
|---|---|---|---|
| Five fixture trees with `scenario.md` and `expected-report.json` | `model-validatealignment/fixtures/` | Test inputs and expected results, read by the skill's unit tests and the integration suite | Kept: a skill carries its own tests |
| `generated-report.json` and `.md` in each fixture (10 files) | the same folders | Run output, rewritten by `run_fixtures.py` on every run and committed | **Removed** |
| Worked examples | `usecase-generatemodel/examples/`, `ui-generatemodel/examples/`, `model-validatealignment/examples/` | Documentation linked from each `SKILL.md` | Kept |
| Prompt and workflow guides | `.github/skills/examples/` | Documentation | Kept |

No other skill script writes into its own folder: each writes to a path its caller gives.

## Rule

A skill folder holds `SKILL.md`, `gate.json`, `references/`, `scripts/` (with the skill's own tests), `assets/`, `examples/` and `fixtures/` (test inputs and expected results). It never holds run output: test results, generated reports and test cases written while working on a project go to that project's `artifacts/Testing/`.

## Impact Analysis

### Changed

| Where | Change |
|---|---|
| `model-validatealignment/scripts/run_fixtures.py` | Compares only and writes nothing by default. `--out DIR` writes `<fixture>-report.json/.md` to a folder outside the skill; a folder inside the skill is refused |
| `model-validatealignment/fixtures/*/` | The 10 `generated-report.json/.md` files deleted |
| `model-validatealignment/scripts/test_run_fixtures.py` | New: 4 tests (no output by default, `--out` writes only to the named folder, `--out` inside the skill refused, no run output kept in the fixtures) |
| `model-validatealignment/SKILL.md` | Tests and fixtures section: the rule, `--out`, new test module |
| Skills `README.md` | File Structure Convention: what a skill folder may hold; `Testing/` described |
| PRJ-09 records | DD-012, release notes, validation report addendum, plan changelog, metadata 1.4.0 |

### Not Changed

- PRJ-07 records that describe `run_fixtures.py` writing reports next to each fixture (T04, the negative-examples README) are records of finished work (DD-007) and stay as written. No link pointed at the deleted files.
- The integration suite still runs `run_fixtures.py` and needs no change.

Verification: [validation report addendum](../Testing/validation-report.md#addendum-2026-12-13-test-output-location-scope-chg-002).
