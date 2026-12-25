<!-- Identifier: P-05-03 -->

# 03 - UI Prototyping Boundary — Process Flow

**Hierarchy Level**: 2

```mermaid
flowchart TD
    A[UI model aligned] --> S1[1. Generate the screen inventory]
    S1 --> S2[2. Specify each screen's layout]
    S2 --> S3[3. Build each screen's mockup]
    S3 --> S4[4. Draw the interaction flows]
    S4 --> Q1{Flows match the mockup?}
    Q1 -->|No| S3
    Q1 -->|Yes| S5[5. Assemble the design document]
    S5 --> S6[6. Walk through and capture feedback]
    S6 --> Q2{Changes accepted?}
    Q2 -->|Yes| S2
    Q2 -->|No| Z[Prototype agreed]
```

## Process Description

### 1. Generate the screen inventory
List the screens, each traced to a UI model entry and its requirements.

**Skill**: edps-screen-generateinventory. **Test cases**: [tc-proto-001](test-cases/tc-proto-001.md)

### 2. Specify each screen's layout
Write a layout spec with literal HTML and CSS, shared design tokens and the rationale.

**Skill**: edps-screen-generatelayout. **Test cases**: [tc-proto-002](test-cases/tc-proto-002.md)

### 3. Build each screen's mockup
Write a standalone clickable page with working navigation and dialogs.

**Skill**: edps-screen-generatemockup. **Test cases**: [tc-proto-003](test-cases/tc-proto-003.md)

### 4. Draw the interaction flows
Draw the navigation and dialog transitions and check them against the mockup.

**Skill**: edps-screen-generateflow. **Test cases**: [tc-proto-004](test-cases/tc-proto-004.md)

### 5. Assemble the design document
Summarize the screens, flows and components, with a guide to the prototype.

**Skill**: edps-screen-assembledocument. **Test cases**: [tc-proto-005](test-cases/tc-proto-005.md)

### 6. Walk through and capture feedback
Review the mockup with the Project Owner and log each piece of feedback with its change record.

**Skill**: edps-screen-discussfeedback. **Test cases**: [tc-proto-006](test-cases/tc-proto-006.md)
