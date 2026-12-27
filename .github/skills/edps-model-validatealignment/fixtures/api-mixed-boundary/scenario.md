# Fixture: Boundary Used by People and Systems

> The files described below exist for real under [`01/`](01/); `scripts/run_fixtures.py` validates that folder from disk. The excerpts here explain the scenario and may be abbreviated.

**Scenario**: The API-only boundary with a person added: a Dispatcher (`interaction: direct`) with use case UC-003, a message into "Status API", and a UI model entry UME-001 for it. The boundary needs both models.

## What differs

```text
Dispatcher->>StatusAPI: Review open requests   -> UME-001 in the UI model, not an operation
```

**Expected**: `PASS`, no findings
