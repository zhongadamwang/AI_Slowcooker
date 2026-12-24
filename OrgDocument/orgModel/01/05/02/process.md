<!-- Identifier: P-05-02 -->

# 02 - Use-Case and UI Models Boundary — Process Flow

**Hierarchy Level**: 2

```mermaid
flowchart TD
    A[Boundary folder ready] --> S1[1. Check the boundary type]
    S1 --> Q1{Declared?}
    Q1 -->|unknown| X[Ask the Developer to declare it]
    X --> S1
    Q1 -->|Yes| S2[2. Generate the use-case model]
    S2 --> Q2{Software boundary?}
    Q2 -->|Yes| S3[3. Generate the UI model]
    S3 --> S4
    Q2 -->|No| S4[4. Validate alignment]
    S4 --> Q3{Aligned?}
    Q3 -->|No| S2
    Q3 -->|Yes| Z[Ready for prototyping]
```

## Process Description

### 1. Check the boundary type
Read the `## System Boundary` section; a boundary marked `unknown` is refused until the Developer declares it.

**Skill**: edps-usecase-generatemodel. **Test cases**: [tc-ucui-001](test-cases/tc-ucui-001.md)

### 2. Generate the use-case model
Write the boundary's actors, use cases traced to requirements, and one script per use case.

**Skill**: edps-usecase-generatemodel. **Test cases**: [tc-ucui-002](test-cases/tc-ucui-002.md)

### 3. Generate the UI model
For a software boundary only: aggregate domain entities into UI model entries.

**Skill**: edps-ui-generatemodel. **Test cases**: [tc-ucui-003](test-cases/tc-ucui-003.md), [tc-ucui-004](test-cases/tc-ucui-004.md)

### 4. Validate alignment
Check that the domain, use-case and UI models refer to the same entities and boundaries, and write the report.

**Skill**: edps-model-validatealignment. **Test cases**: [tc-ucui-005](test-cases/tc-ucui-005.md)
