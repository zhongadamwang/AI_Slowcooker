<!-- Identifier: P-07 -->

# 07 - Compliance and Validation Boundary — Process Flow

**Hierarchy Level**: 1

```mermaid
flowchart TD
    A[Work ready for checking] --> S1[1. Validate the hierarchy]
    S1 --> Q1{Valid?}
    Q1 -->|No| F[Fix the models]
    F --> S1
    Q1 -->|Yes| S2[2. Score EDPS compliance]
    S2 --> S3[3. Run the suite]
    S3 --> Q2{All pass?}
    Q2 -->|No| G[Fix and re-run]
    G --> S3
    Q2 -->|Yes| Z[Ready for sign-off]
```

## Process Description

### 1. Validate the hierarchy
Check type consistency, cross-references and naming across levels; auto-fix only metadata and links.

**Skill**: edps-hierarchy-validation. **Test cases**: [tc-hv-001](test-cases/tc-hv-001.md), [tc-hv-002](test-cases/tc-hv-002.md), [tc-hv-003](test-cases/tc-hv-003.md), [tc-hv-004](test-cases/tc-hv-004.md)

### 2. Score EDPS compliance
Score groups A, B and C, block B and C on an invalid hierarchy, and give remediation for each failure.

**Skill**: edps-compliance. **Test cases**: [tc-compliance-001](test-cases/tc-compliance-001.md), [tc-compliance-002](test-cases/tc-compliance-002.md), [tc-compliance-003](test-cases/tc-compliance-003.md), [tc-compliance-004](test-cases/tc-compliance-004.md), [tc-compliance-005](test-cases/tc-compliance-005.md), [tc-compliance-006](test-cases/tc-compliance-006.md)

### 3. Run the suite
Run the frontmatter, gate, script and cross-reference checks of every skill.

**Skill**: edps-integration-testing. **Test cases**: [tc-suite-001](test-cases/tc-suite-001.md)
