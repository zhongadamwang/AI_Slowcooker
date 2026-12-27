# Fixture: Unresolved Use Case and Entity

> The files described below exist for real under [`01/`](01/); `scripts/run_fixtures.py` validates that folder from disk. The excerpts here explain the scenario and may be abbreviated.

**Scenario**: The API-only boundary with OP-001 citing use case UC-009, which the use-case model does not define, and OP-002 reading entity E-099, which the domain model does not define.

## What differs

Both operations still answer their messages, so only the two references fail.

**Expected**: `INVALID_INPUT`: F-001: Operation OP-001 cites use case UC-009, which is not defined in boundary BND-STATUS-API's use-case model.; F-002: Operation OP-002 references entity E-099, which is not defined in boundary BND-STATUS-API's domain model, nor organization master data.
