# Fixture: Valid Rules and Citations

> The files described below exist for real under [`01/`](01/); `scripts/run_fixtures.py` validates that folder from disk. The excerpts here explain the scenario and may be abbreviated.

**Scenario**: The API-only boundary with its rules: [`01/rules.json`](01/rules.json) holds BR-001 and BR-002, each with a kind, a strength, targets that are the boundary's own entities, use case and operation, and a source. UC-001's script cites both rules, and OP-001's errors name them in `rule_ref`; the domain model's Business Rules section is the pointer to `rules.md`.

## What differs

Nothing is wrong: the rules check (contract Section 3.5) has no error, so the round passes as it does without rules.

**Expected**: `PASS`: no findings.
