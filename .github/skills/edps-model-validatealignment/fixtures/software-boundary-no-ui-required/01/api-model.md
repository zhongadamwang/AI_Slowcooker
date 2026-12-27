# API Model — BND-BATCH-RECON

**Model**: APIM-BATCH-RECON  
**Boundary**: BND-BATCH-RECON  
**Generated**: 2026-11-08T00:00:00Z  

> The only caller is a scheduled trigger; its one operation is the job it starts.

## Operations

### Start the reconciliation *(OP-001)*
**Called by**: Nightly Scheduler (A-001) · **Answers**: "Start the reconciliation"  
**Reads**: LedgerEntry (E-021) · **Changes**: Transaction (E-020)

| Request | From |
|---|---|
| businessDate | date: The day whose transactions are reconciled |

| Response | From |
|---|---|
| unmatched | Transaction (E-020) |

| Error | When |
|---|---|
| DAY_NOT_CLOSED | The day's Transactions are not closed yet |

*(Boundary: BND-BATCH-RECON; Ref: UC-001)*

## Changelog

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-11-08 | Initial generation from use-case-model.json (UCM-BATCH-RECON) |
