# Fixture: API-Only Boundary

> The files described below exist for real under [`01/`](01/); `scripts/run_fixtures.py` validates that folder from disk. The excerpts here explain the scenario and may be abbreviated.

**Scenario**: A `software` boundary whose only actor, Customer CRM, is another system (`interaction: automated`). It has an explained empty UI model and an API model with one operation for each message Customer CRM sends into the entry participant "Status API". A copy of `edps-api-generatemodel`'s worked example.

## What differs

```text
CustomerCRM->>StatusAPI: Report a service request   -> OP-001 (UC-001, reads E-031, changes E-030)
CustomerCRM->>StatusAPI: Get the request status      -> OP-002 (UC-002, reads E-030, E-032)
```

Replies (`-->>`) and the messages inside the box are not operations.

**Expected**: `PASS`, no findings
