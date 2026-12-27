# 01 - Batch Reconciliation Boundary — Collaboration

## Interaction Diagram

```mermaid
sequenceDiagram
    %% Stereotypes: NightlyScheduler=actor | BatchAPI=boundary | Reconciler=control | Transaction=entity, LedgerEntry=entity
    participant NightlyScheduler@{ "type": "actor", "label": "Nightly Scheduler" }

    box Batch Reconciliation
        participant BatchAPI@{ "type": "boundary", "label": "Batch API" }
        participant Reconciler@{ "type": "control", "label": "Reconciler" }
        participant Transaction@{ "type": "entity", "label": "Transaction" }
        participant LedgerEntry@{ "type": "entity", "label": "Ledger Entry" }
    end

    NightlyScheduler->>BatchAPI: Start the reconciliation
    BatchAPI->>Reconciler: Reconcile the day's transactions
    Reconciler->>Transaction: Read the day's transactions
    Reconciler->>LedgerEntry: Read the ledger entries
    Reconciler->>Transaction: Mark matched or unmatched
    BatchAPI-->>NightlyScheduler: Reconciliation finished
```
