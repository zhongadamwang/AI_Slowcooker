<!-- Identifier: P-02 -->

# 02 - Requirements Processing Boundary — Process Flow

**Hierarchy Level**: 1

```mermaid
flowchart TD
    A[Source material received] --> Q1{Mixed with implementation detail?}
    Q1 -->|Yes| S1[1. Sanitize the source]
    S1 --> S2
    Q1 -->|No| S2[2. Ingest the requirements]
    S2 --> Q2{Several overlapping sources?}
    Q2 -->|Yes| S3[3. Merge the sources]
    S3 --> S4
    Q2 -->|No| S4[4. Extract the goals]
    S4 --> S5[5. Analyse W5H]
    S5 --> S6[6. Find the minimum viable scope]
    S6 --> Z[Ready for domain analysis and planning]
```

## Process Description

### 1. Sanitize the source
Remove or reclassify infrastructure, implementation and operational detail, and report each change.

**Skill**: edps-requirements-sanitize. **Test cases**: [tc-req-001](test-cases/tc-req-001.md)

### 2. Ingest the requirements
Read each source in full and write one atomic, tagged, traced requirement per need.

**Skill**: edps-requirements-ingest. **Test cases**: [tc-req-002](test-cases/tc-req-002.md), [tc-req-003](test-cases/tc-req-003.md)

### 3. Merge the sources
Combine overlapping sources into one set, resolving duplicates and recording conflicts.

**Skill**: edps-requirements-merge. **Test cases**: [tc-merge-001](test-cases/tc-merge-001.md), [tc-merge-002](test-cases/tc-merge-002.md), [tc-merge-003](test-cases/tc-merge-003.md), [tc-merge-004](test-cases/tc-merge-004.md)

### 4. Extract the goals
Write the goal, success criteria, KPIs, constraints, assumptions and open questions, each citing requirements.

**Skill**: edps-goals-extract. **Test cases**: [tc-req-004](test-cases/tc-req-004.md)

### 5. Analyse W5H
Analyse the requirements along Who, What, When, Where, Why and How, and list the gaps.

**Skill**: edps-process-w5h. **Test cases**: [tc-req-005](test-cases/tc-req-005.md)

### 6. Find the minimum viable scope
Group requirements into features and choose the MVP set by value and dependencies.

**Skill**: edps-process-scopemin. **Test cases**: [tc-req-006](test-cases/tc-req-006.md)
