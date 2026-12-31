# Fixture: Citation of a Missing Rule

> The files described below exist for real under [`01/`](01/); `scripts/run_fixtures.py` validates that folder from disk. The excerpts here explain the scenario and may be abbreviated.

**Scenario**: The valid-rules boundary with UC-001's precondition citing `*(Rule: BR-009)*` in [`01/use-case-scripts/UC-001.md`](01/use-case-scripts/UC-001.md); no model of the orgModel has BR-009.

## What differs

A citation must name an active rule of the citing model or one of its ancestors (RL-8).

**Expected**: `INVALID_INPUT`: F-001: RL-8 in boundary BND-STATUS-API: BR-009 is not a rule of the orgModel (01/use-case-scripts/UC-001.md:17)
