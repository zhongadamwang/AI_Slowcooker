<!-- Identifier: T-07 -->

# 07 - Compliance and Validation Boundary — Test Case List

At least one test case per process step ([process.md](process.md)). The tc-hv and tc-compliance cases were listed in model 01 before PRJ-10 and keep their ids and status; their files are new.

| Test Case ID | Title | Process step | Type | Status |
|---|---|---|---|---|
| [tc-hv-001](test-cases/tc-hv-001.md) | HV-group: detect control participant at Level N+1 parent that is entity type at Level N | 1. Validate the hierarchy | Functional | Planned |
| [tc-hv-002](test-cases/tc-hv-002.md) | HX-group: detect broken breadcrumb link and auto-fix with correct relative path | 1. Validate the hierarchy | Functional | Planned |
| [tc-hv-003](test-cases/tc-hv-003.md) | HN-group: detect missing required file (process.md) in sub-folder | 1. Validate the hierarchy | Functional | Planned |
| [tc-hv-004](test-cases/tc-hv-004.md) | Auto-fix for HN-4 metadata inconsistency applied; structural HV errors not auto-fixed | 1. Validate the hierarchy | Process | Planned |
| [tc-compliance-001](test-cases/tc-compliance-001.md) | Group A delegation invokes edps-diagram-generatecollaboration boundary-validation-only mode | 2. Score EDPS compliance | Integration | Planned |
| [tc-compliance-002](test-cases/tc-compliance-002.md) | Group B/C evaluation blocked and status BLOCKED when edps-hierarchy-validation returns INVALID | 2. Score EDPS compliance | Functional | Planned |
| [tc-compliance-003](test-cases/tc-compliance-003.md) | Group C EP-2 traceability check passes when all hierarchy nodes have source requirement references | 2. Score EDPS compliance | Functional | Planned |
| [tc-compliance-004](test-cases/tc-compliance-004.md) | Compliance score decreases proportionally per failed rule; classification matches score bands | 2. Score EDPS compliance | Data | Planned |
| [tc-compliance-005](test-cases/tc-compliance-005.md) | Strict mode blocks compliance report generation on critical rule failure | 2. Score EDPS compliance | Process | Planned |
| [tc-compliance-006](test-cases/tc-compliance-006.md) | Remediation guidance includes skill name and rule reference for each failed rule | 2. Score EDPS compliance | Data | Planned |
| [tc-suite-001](test-cases/tc-suite-001.md) | The suite runs every skill's checks and reports each failure with its skill | 3. Run the suite | Functional | Planned |
