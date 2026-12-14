<!-- Identifier: P-08 -->

# 08 - Orchestration and Meta Boundary — Process Flow

**Hierarchy Level**: 1

```mermaid
flowchart TD
    A[Request from the Developer] --> S1[1. Recommend skills]
    S1 --> S2[2. Run the workflow]
    S2 --> Q1{Gate passes?}
    Q1 -->|No| F[Stop and report the gate]
    Q1 -->|Yes| Q2{More skills?}
    Q2 -->|Yes| S2
    Q2 -->|No| Q3{Skill missing or wrong?}
    Q3 -->|Yes| S3[3. Create or change the skill]
    S3 --> S1
    Q3 -->|No| Z[Done]
```

## Process Description

### 1. Recommend skills
Match the request and the project's state to skills, and say what to run next and why.

**Skill**: edps-skill-navigator. **Test cases**: [tc-nav-001](test-cases/tc-nav-001.md)

### 2. Run the workflow
Run the chosen archetype's skills in order, check each gate, and save progress so the workflow can resume.

**Skill**: edps-workflow-orchestrator. **Test cases**: [tc-orch-001](test-cases/tc-orch-001.md), [tc-orch-002](test-cases/tc-orch-002.md)

### 3. Create or change a skill
Write a new skill's SKILL.md, scripts and gate, and add it to the catalogue.

**Skill**: skill-creator. **Test cases**: [tc-skill-001](test-cases/tc-skill-001.md)
