# Use-Case Model — RecipeWorkflow Boundary

**Boundary ID**: BND-01-RecipeWorkflow
**Boundary Type**: software
**Hierarchy Level**: 3
**Generated**: 2026-11-24T16:10:00Z; **Revised**: 2026-11-28

**Source analysis**: this boundary's [process](process.md), [domain model](domain-model.md) and [collaboration](collaboration.md), plus PRJ-01 requirements v2.0 (R-001 to R-094) and [exchange contract v1](../../../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Analysis/exchange-contract-v1.md). The nearest ancestor use-case model is the [eService Express Operations model](../../use-case-model.md). The parent eService Express boundary has no use-case model yet.

## Changelog
- v1.0 (2026-11-24): Initial generation
- v1.1 (2026-11-25): Applied REQ-CHG-003 and REQ-ADD-001. Publication is a save to the shared table that SCMDC reads, confirming sets the status Confirmed, and unlock is possible before the job starts.
- v1.2 (2026-11-26): Applied REQ-CHG-005. Unlock returns the job to Pending, and the SCMDC notice is a later phase.
- v2.0 (2026-11-28): Applied REQ-CHG-009 and REQ-CHG-011. Each confirm locks a new revision with no concurrency lock, Unlock after start is not prevented (known issue), values are encoded to 0.01 with NULL for missing, only the first three units are saved, index 22 is never written, and a failed delivery falls back to manual HMI operation. Script hierarchy levels corrected to 3.

### Recipe Package Workflow *(A-001)*
**Kind**: internal-role
**Interaction**: automated

### SCMDC Interface *(A-002)*
**Kind**: external-system
**Interaction**: automated

Actors are defined relative to this boundary. The Recipe Package Workflow is the parent's control participant and the only sender into the Recipe Workflow API (VR-1). The Job Supervisor is not an actor here, because the supervisor works through the parent's eService Express UI.

The internal components named in the scripts are refined in the [Package Coordinator child](01/main.md).

## Use Cases

### Load Reviewable Package *(UC-001)*
**Goal**: The Recipe Package Workflow obtains the job and its ordered procedure steps as a reviewable package
**Primary Actor**: Recipe Package Workflow (A-001)
**Script**: [use-case-scripts/UC-001-load-reviewable-package.md](use-case-scripts/UC-001-load-reviewable-package.md)
*(Ref: R-001, R-005, R-008, R-022, R-062)*

### Confirm and Lock Package Revision *(UC-002)*
**Goal**: The Recipe Package Workflow confirms the package, locks it as a new revision and sets the job status Confirmed
**Primary Actor**: Recipe Package Workflow (A-001)
**Script**: [use-case-scripts/UC-002-confirm-and-lock-package-revision.md](use-case-scripts/UC-002-confirm-and-lock-package-revision.md)
*(Ref: R-002, R-027, R-039, R-054, R-064, R-065, R-092)*

### Publish Locked Package to SCMDC *(UC-003)*
**Goal**: The Recipe Package Workflow saves the locked package and the selected WITS configuration in the JobProcedure table that SCMDC reads
**Primary Actor**: Recipe Package Workflow (A-001)
**Script**: [use-case-scripts/UC-003-publish-locked-package-to-scmdc.md](use-case-scripts/UC-003-publish-locked-package-to-scmdc.md)
*(Ref: R-003, R-006, R-007, R-029, R-031, R-052, R-053, R-068, R-093)*

## Open Items

- The SCMDC notice is a later phase and goes to the JobProgress table (R-068). The package table is JobProcedure.
- Release one receives no events, so post-start unlock is a known issue (R-092).
- Pressure, required-field and unit-share validation (parent UC-001 to UC-003) is not shown inside this boundary's collaboration, so it is not scripted here.

---
**Traceability**: Every use case traces to its boundary, a primary actor, and one or more requirements
**Generated**: 2026-11-24T16:10:00Z
