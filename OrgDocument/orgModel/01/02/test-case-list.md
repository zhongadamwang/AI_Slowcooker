<!-- Identifier: T-02 -->

# 02 - Requirements Processing Boundary — Test Case List

At least one test case per process step ([process.md](process.md)). The tc-merge cases were listed in model 01 before PRJ-10 and keep their ids and status; their files are new.

| Test Case ID | Title | Process step | Type | Status |
|---|---|---|---|---|
| [tc-req-001](test-cases/tc-req-001.md) | Infrastructure and implementation detail is removed or reclassified before ingestion | 1. Sanitize the source | Functional | Planned |
| [tc-req-002](test-cases/tc-req-002.md) | Each requirement is atomic, tagged and traced to its place in the source | 2. Ingest the requirements | Functional | Planned |
| [tc-req-003](test-cases/tc-req-003.md) | A re-ingest keeps existing requirement ids | 2. Ingest the requirements | Functional | Planned |
| [tc-merge-001](test-cases/tc-merge-001.md) | Merge two non-overlapping requirement sets | 3. Merge the sources | Functional | Planned |
| [tc-merge-002](test-cases/tc-merge-002.md) | Detect and resolve duplicate requirements across sources | 3. Merge the sources | Functional | Planned |
| [tc-merge-003](test-cases/tc-merge-003.md) | Preserve source traceability in merged output | 3. Merge the sources | Data | Planned |
| [tc-merge-004](test-cases/tc-merge-004.md) | Stakeholder review workflow triggered for merged spec | 3. Merge the sources | Process | Planned |
| [tc-req-004](test-cases/tc-req-004.md) | Goals, success criteria and KPIs cite requirements and invent no targets | 4. Extract the goals | Functional | Planned |
| [tc-req-005](test-cases/tc-req-005.md) | The W5H analysis covers all six dimensions and flags gaps | 5. Analyse W5H | Functional | Planned |
| [tc-req-006](test-cases/tc-req-006.md) | The minimum viable scope is chosen by value and dependencies | 6. Find the minimum viable scope | Functional | Planned |
