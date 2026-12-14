<!-- Identifier: T-06 -->

# 06 - Process, Change and Model Integration Boundary — Test Case List

At least one test case per process step ([process.md](process.md)). The tc-impact cases were listed in model 01 before PRJ-10 and keep their ids and status; their files are new.

| Test Case ID | Title | Process step | Type | Status |
|---|---|---|---|---|
| [tc-change-001](test-cases/tc-change-001.md) | A described change becomes a numbered change record with its type, impact and status | 1. Record the change | Process | Planned |
| [tc-impact-001](test-cases/tc-impact-001.md) | CRITICAL risk level emits critical_flag=true and normalized_risk_level=HIGH | 2. Analyse the impact | Data | Planned |
| [tc-impact-002](test-cases/tc-impact-002.md) | What-if mode returns impact report without modifying any hierarchy artifacts | 2. Analyse the impact | Process | Planned |
| [tc-impact-003](test-cases/tc-impact-003.md) | Apply mode auto-repairs broken navigational link identified in CI-group analysis | 2. Analyse the impact | Functional | Planned |
| [tc-procmerge-001](test-cases/tc-procmerge-001.md) | New processes are placed where they overlap least with existing ones, without editing the org model | 3. Plan where new processes fit | Functional | Planned |
| [tc-topreq-001](test-cases/tc-topreq-001.md) | Top-level requirements are found and an org model update plan is proposed for them | 4. Find top requirements and plan updates | Functional | Planned |
| [tc-integration-001](test-cases/tc-integration-001.md) | The integration plan says, for each new or aligned concept, where it goes in the org model | 5. Plan concept integration | Functional | Planned |
| [tc-orgupdate-001](test-cases/tc-orgupdate-001.md) | Only accepted changes are applied, and every affected model document and its metadata are updated | 6. Apply to the org model | Process | Planned |
