# Fixture: Missing API Model

> The files described below exist for real under [`01/`](01/); `scripts/run_fixtures.py` validates that folder from disk. The excerpts here explain the scenario and may be abbreviated.

**Scenario**: The API-only boundary with `api-model.json` and `api-model.md` removed. Its actor is automated, so an API model is required.

## What differs

The use-case, UI, domain and collaboration models are unchanged.

**Expected**: `INVALID_INPUT`: F-001: api-model.json is required for boundary BND-STATUS-API, which other systems use (A-001), but does not exist. Reported as a missing applicable model.
