# Fixture: Rule Target Not in Its Model

> The files described below exist for real under [`01/`](01/); `scripts/run_fixtures.py` validates that folder from disk. The excerpts here explain the scenario and may be abbreviated.

**Scenario**: The valid-rules boundary with BR-001 also applying to entity `Invoice` in [`01/rules.json`](01/rules.json); the boundary's domain model has no such class, and the boundary is a process root with no other models to share one.

## What differs

A rule's targets must be named as its home model names them (RL-3).

**Expected**: `INVALID_INPUT`: F-001: RL-3 in boundary BND-STATUS-API: BR-001's entity target 'Invoice' is not in model 01 (01/rules.json)
