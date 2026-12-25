<!-- Identifier: P-03 -->

# 03 - Domain Analysis Boundary — Process Flow

**Hierarchy Level**: 1

```mermaid
flowchart TD
    A[Requirements and goals ready] --> S1[1. Extract the concepts]
    S1 --> S2[2. Align with the org model]
    S2 --> Q1{Gaps or conflicts?}
    Q1 -->|Yes| S3[3. Propose new concepts]
    S3 --> Z
    Q1 -->|No| Z[Ready for design and integration]
```

## Process Description

### 1. Extract the concepts
Extract entities with attributes and operations, concepts, terms and relationships, grouped by domain area.

**Skill**: edps-domain-extractconcepts. **Test cases**: [tc-domain-001](test-cases/tc-domain-001.md)

### 2. Align with the org model
Match each concept to the existing models and vocabularies and record conflicts.

**Skill**: edps-domain-alignentities. **Test cases**: [tc-domain-002](test-cases/tc-domain-002.md)

### 3. Propose new concepts
Propose the concepts the models are missing, with the requirements each covers.

**Skill**: edps-domain-proposenewconcepts. **Test cases**: [tc-domain-003](test-cases/tc-domain-003.md)
