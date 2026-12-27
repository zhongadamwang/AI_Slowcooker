# Fixture: Software Boundary, No UI Required

> The files described below exist for real under [`01/`](01/); `scripts/run_fixtures.py` validates that folder from disk. The excerpts here explain the scenario and may be abbreviated.

**Scenario**: A `software`-typed boundary with real use cases and process activities, but deliberately **zero** UIModelEntries — demonstrating that R-011's "software boundaries do not automatically require a screen" is respected rather than silently flagged as incomplete.

## Boundary Main

```markdown
# Batch Reconciliation Boundary — Main

## System Boundary

- **Boundary ID**: `BND-BATCH-RECON`
- **Boundary Type**: `software`
- **Rationale**: A backend batch-processing system with no end-user-facing screens at all -- it runs on a schedule and its only "actors" are other internal systems and a scheduled trigger.
```

## Use-Case Model (exists, valid)

```json
{
  "model_id": "UCM-BATCH-RECON",
  "boundary_ref": { "boundary_id": "BND-BATCH-RECON", "boundary_type": "software" },
  "actors": [
    { "actor_id": "A-001", "actor_name": "Nightly Scheduler", "boundary_id": "BND-BATCH-RECON", "actor_kind": "internal-role" }
  ],
  "use_cases": [
    {
      "use_case_id": "UC-001",
      "name": "Reconcile Daily Transactions",
      "goal": "Nightly Scheduler triggers reconciliation of the day's transactions against the ledger",
      "primary_actor_ref": "A-001",
      "boundary_ref": { "boundary_id": "BND-BATCH-RECON" },
      "requirement_refs": ["R-700"],
      "script_ref": "use-case-scripts/UC-001.md"
    }
  ]
}
```

## UI Model (exists, deliberately empty of entries)

```json
{
  "model_id": "UIM-BATCH-RECON",
  "model_type": "base",
  "entries": [],
  "aggregations": []
}
```

An empty `entries` array is the correct, deliberate outcome here — not a sign that `edps-ui-generatemodel` failed or that `edps-screen-generateinventory` has nothing to work from because of an error. `edps-ui-generatemodel` examined this boundary's use cases and determined none warrant a screen (there is no human actor with anything to look at), consistent with `edps-screen-generateinventory`'s own existing convention that an orphaned/empty situation should be a deliberate, noted decision rather than silently treated as broken.

## API Model (exists: the scheduler is an automated caller)

The scheduler is an actor with `interaction: automated`, so the boundary needs an API model (contract Section 2.3), and its `collaboration.md` shows the one message the scheduler sends into the entry participant "Batch API":

```text
NightlyScheduler->>BatchAPI: Start the reconciliation
```

`api-model.json` has one operation answering it (OP-001, *Start the reconciliation*, use case UC-001, reads E-021, changes E-020). The boundary needs no screen but does offer an interface: an empty UI model and a one-operation API model, both correct.
