# Fixture: Rule Without a Source

> The files described below exist for real under [`01/`](01/); `scripts/run_fixtures.py` validates that folder from disk. The excerpts here explain the scenario and may be abbreviated.

**Scenario**: The valid-rules boundary with BR-002's `sources` emptied in [`01/rules.json`](01/rules.json).

## What differs

Every rule needs at least one source, even an `unknown` one with a note (RL-4). The round reads only `rules.json`; `rules.md` is left as it was.

**Expected**: `INVALID_INPUT`: F-001: RL-4 in boundary BND-STATUS-API: BR-002: sources must name at least one source (type unknown, with a note, counts) (01/rules.json)
