<!-- Identifier: P-04 -->

# 04 - Planning Boundary — Process Flow

**Hierarchy Level**: 1

```mermaid
flowchart TD
    A[Requirements and goals ready] --> S1[1. Derive the tasks]
    S1 --> S2[2. Estimate the effort]
    S2 --> S3[3. Build the schedule]
    S3 --> Q1{Meets the required date?}
    Q1 -->|No, scope or staffing changes| S1
    Q1 -->|Yes| Z[Plan ready for approval]
```

## Process Description

### 1. Derive the tasks
Break the requirements into tasks with testable acceptance criteria, dependencies and requirement ids.

**Skill**: edps-plan-derivetasks. **Test cases**: [tc-plan-001](test-cases/tc-plan-001.md)

### 2. Estimate the effort
Give each task a three-point estimate with its risks and confidence, and total them with an interval.

**Skill**: edps-plan-estimateeffort. **Test cases**: [tc-plan-002](test-cases/tc-plan-002.md)

### 3. Build the schedule
Compute starts, finishes, slack and the critical path, fit to the people available, and set buffer and milestones.

**Skill**: edps-plan-buildschedule. **Test cases**: [tc-plan-003](test-cases/tc-plan-003.md)
