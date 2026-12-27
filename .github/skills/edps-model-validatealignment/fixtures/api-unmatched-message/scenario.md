# Fixture: Unmatched Message and Operation

> The files described below exist for real under [`01/`](01/); `scripts/run_fixtures.py` validates that folder from disk. The excerpts here explain the scenario and may be abbreviated.

**Scenario**: The API-only boundary with one message added to the diagram that no operation answers, and one operation added that answers no message.

## What differs

```text
CustomerCRM->>StatusAPI: Cancel a service request   (no operation)
OP-003 Close a service request                       (no such message)
```

**Expected**: `INVALID_INPUT`: F-001: The message 'Cancel a service request' that A-001 sends into boundary BND-STATUS-API matches no operation of its API model.; F-002: Operation OP-003 in boundary BND-STATUS-API answers the message 'Close a service request', which none of its callers sends into the boundary's entry participant in collaboration.md.
