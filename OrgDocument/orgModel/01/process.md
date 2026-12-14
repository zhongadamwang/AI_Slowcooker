<!-- Identifier: P-01 -->

# 01 - EDPS Skill Development Process — Process Flow

**Hierarchy Level**: 0

```mermaid
flowchart TD
    A[Owner requests an improvement] --> S1[1. Start the iteration project]
    S1 --> S2[2. Process requirements]
    S2 --> S3[3. Analyse domain concepts]
    S3 --> S4[4. Plan the work]
    S4 --> Q1{Plan approved?}
    Q1 -->|No| S2
    Q1 -->|Yes| S5[5. Build each task: design, build, check, record]
    S5 --> Q2{All tasks done and checks pass?}
    Q2 -->|No| S5
    Q2 -->|Yes| S6[6. Integrate accepted changes]
    S6 --> S7[7. Sign off and release]
    S7 --> Q3{Owner signs off?}
    Q3 -->|No, changes needed| S5
    Q3 -->|Yes| S8[8. Start the next iteration]
    S8 --> A
```

## Process Description

### 1. Start the iteration project
The Project Owner asks for an improvement. The Developer starts an iteration project; the AI Assistant recommends the skill sequence (08) and creates the project record (01).

**Stages**: 01, 08. **Test case**: [tc-iteration-001](test-cases/tc-iteration-001.md)

### 2. Process requirements
The source material is turned into numbered requirements and goals (02).

**Stages**: 02. **Test case**: [tc-iteration-002](test-cases/tc-iteration-002.md)

### 3. Analyse domain concepts
The concepts in the requirements are extracted and aligned with the org model (03).

**Stages**: 03. **Test case**: [tc-iteration-003](test-cases/tc-iteration-003.md)

### 4. Plan the work
Tasks are derived, estimated and scheduled (04); the Developer asks the Project Owner to approve the plan.

**Stages**: 04. **Test case**: [tc-iteration-004](test-cases/tc-iteration-004.md)

### 5. Build each task
For each task: model and design (05), build or change the skill (08), check it with gates, tests and model checks (07), and record progress (01).

**Stages**: 05, 08, 07, 01. **Test case**: [tc-iteration-005](test-cases/tc-iteration-005.md)

### 6. Integrate accepted changes
Accepted changes to processes and concepts are applied to the organization's models (06).

**Stages**: 06. **Test case**: [tc-iteration-006](test-cases/tc-iteration-006.md)

### 7. Sign off and release
The Developer asks the Project Owner for sign-off; the final checks pass (07) and the release is recorded in the project record (01).

**Stages**: 07, 01. **Test case**: [tc-iteration-007](test-cases/tc-iteration-007.md)

### 8. Start the next iteration
Feedback and change requests are recorded (06) and become the input to the next iteration project.

**Stages**: 06. **Test case**: [tc-iteration-008](test-cases/tc-iteration-008.md)
