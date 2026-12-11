# Pending OrgModel Updates

**Folder**: `OrgDocument/orgModel/01 - eService Express Operations/`
**Generated**: 2026-11-19T18:30:00Z
**Last Updated**: 2026-11-19T19:00:00Z
**Source Analysis**: `domain-concepts.json`, `domain-alignment.json`, `model-integration.json`, `orgmodel-update-plan.md` and the answered [integration decision questionnaire](../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Source%20Materials/integration-decision-questionnaire-answered.md) (PRJ-01)
**Guard Triggered By**: `hierarchy-metadata.json` found at `OrgDocument/orgModel/01 - eService Express Operations/hierarchy-metadata.json`

This folder is managed by an EDPS hierarchy, so `orgmodel-update` deferred `main.md`, `process.md`, and `domain-model.md` to `documentation-automation`. That skill has since applied the accepted additions, so the proposed content below is resolved. What remains are the cross-artifact discrepancies that need an owner decision.

## Proposed Additions — Status

| Item | Plan reference | Applied to | Status |
|------|----------------|------------|--------|
| Seven first-release entities (Job, RecipePackage, ProcedureStep, UnitAssignment, PressureProfile, WITSConfiguration, DeliveryVerification) | IP-001 to IP-007 | [domain-model.md](domain-model.md) | Applied |
| First-release relationships | IP-009 | [domain-model.md](domain-model.md) | Applied, cardinalities still need domain-owner validation |
| `ActualVolume` | IP-008 | None | Deferred to a later release |
| Canonical vocabulary | IP-010 | [vocabulary.md](vocabulary.md) | Applied |
| Outbound first-release workflow | IP-011 | [process.md](process.md) | Applied |
| `main.md` reconciliation | orgmodel-update-plan | [main.md](main.md) | Applied |
| Process-level test references | orgmodel-update-plan | [test-case-list.md](test-case-list.md) | Applied, all planned and not executed |

## Open Items Found While Applying

These cross-artifact discrepancies were not resolved silently. Route requirement changes through `change-management`:

1. **Reconnect assignment — resolved by [REQ-CHG-001](../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Changes/2026-11-19-REQ-CHG-001-unit-reconnect-assignment.md)**: the assignment is restored automatically and the supervisor reviews the unit's targets. The review mechanism is still unspecified, and Operations has not confirmed.
2. **PLC cache — resolved by [REQ-CHG-002](../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Changes/2026-11-19-REQ-CHG-002-recipe-cache-limit.md)**: R-038 now applies to the 40 KB SCMDC recipe receive cache. The I&C Developer must still confirm that the SCMDC-to-PLC leg does not constrain the recipe (task T08).
3. **High-test range**: Q3 confirms 8–15 MPa inclusive. R-060 still lists endpoint inclusion as open.
4. **Evidence gaps**: Q4 gives no authoritative mapping source or version. Q6 marks the WITS index collision resolved without citing the interface specification. Q7 gives no measured results.
5. **Release naming**: Q9 says "later release" for actuals and corrections. Earlier project documents say "second release".

## Human Action Required

- [ ] Get Operations and the Lead of Control to confirm REQ-CHG-001, and the I&C Developer to confirm the PLC leg for REQ-CHG-002
- [ ] Review the applied domain model cardinalities and attribute lists with the domain owner
- [ ] Review the applied process flow, vocabulary, and test list with the process owner, Controls, and Operations
- [ ] Delete this file once all items are resolved
