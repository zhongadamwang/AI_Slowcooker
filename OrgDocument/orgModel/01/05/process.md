<!-- Identifier: P-05 -->

# 05 - Design and Visualization Boundary — Process Flow

**Hierarchy Level**: 1

```mermaid
flowchart TD
    A[Requirements and concepts ready] --> S1[1. Model the processes]
    S1 --> S2[2. Model use cases and UI per boundary]
    S2 --> Q1{Software boundary with a UI model?}
    Q1 -->|Yes| S3[3. Prototype and review the screens]
    S3 --> S4
    Q1 -->|No| S4[4. Build the org model map]
    S4 --> Z[Design ready]
```

## Process Description

### 1. Model the processes
Draw the diagrams, decompose and document the models ([05/01](01/main.md)).

**Skill**: child 05/01. **Test cases**: [tc-design-001](test-cases/tc-design-001.md)

### 2. Model use cases and UI per boundary
Write and align each boundary's use-case and UI models ([05/02](02/main.md)).

**Skill**: child 05/02. **Test cases**: [tc-design-002](test-cases/tc-design-002.md)

### 3. Prototype and review the screens
Build the clickable prototype and capture the owner's feedback ([05/03](03/main.md)).

**Skill**: child 05/03. **Test cases**: [tc-design-003](test-cases/tc-design-003.md)

### 4. Build the org model map
Refresh the metadata and rebuild the map to show the result ([05/01](01/main.md)).

**Skill**: child 05/01. **Test cases**: [tc-design-004](test-cases/tc-design-004.md)
