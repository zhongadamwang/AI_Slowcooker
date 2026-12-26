<!-- Identifier: P-06 -->

# 06 - Process, Change and Model Integration Boundary — Process Flow

**Hierarchy Level**: 1

```mermaid
flowchart TD
    A[Change described or project analysed] --> S1[1. Record the change]
    S1 --> S2[2. Analyse the impact]
    S2 --> Q1{Owner accepts?}
    Q1 -->|No| R[Change rejected and recorded]
    Q1 -->|Yes| S3[3. Plan where new processes fit]
    S3 --> S4[4. Find top requirements and plan updates]
    S4 --> S5[5. Plan concept integration]
    S5 --> S6[6. Apply to the org model]
    S6 --> Z[Models updated; metadata refreshed next]
```

## Process Description

### 1. Record the change
Classify the change, link the affected requirements and record it as Proposed.

**Skill**: edps-change-management. **Test cases**: [tc-change-001](test-cases/tc-change-001.md)

### 2. Analyse the impact
Trace the change up and down the hierarchy and give it a risk level; the Project Owner then accepts or rejects it, and the decision is recorded on the change.

**Skill**: edps-change-impact-analysis. **Test cases**: [tc-impact-001](test-cases/tc-impact-001.md), [tc-impact-002](test-cases/tc-impact-002.md), [tc-impact-003](test-cases/tc-impact-003.md)

### 3. Plan where new processes fit
Find the least-overlapping place for each new process in the existing models.

**Skill**: edps-process-merge. **Test cases**: [tc-procmerge-001](test-cases/tc-procmerge-001.md)

### 4. Find top requirements and plan updates
Find the top-level requirements and propose which model documents they change.

**Skill**: edps-process-findtopandupdate. **Test cases**: [tc-topreq-001](test-cases/tc-topreq-001.md)

### 5. Plan concept integration
Decide for each new or aligned concept where it goes in the models.

**Skill**: edps-model-integration. **Test cases**: [tc-integration-001](test-cases/tc-integration-001.md)

### 6. Apply to the org model
Apply the accepted plans to the model documents and mark the changes implemented.

**Skill**: edps-orgmodel-update. **Test cases**: [tc-orgupdate-001](test-cases/tc-orgupdate-001.md)
